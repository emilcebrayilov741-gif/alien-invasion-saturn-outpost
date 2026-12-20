import array
import math
import os
import random
import sys
import pygame
from bullet import Bullet, EnemyBullet
from alien import Alien

_bg_img = None
_tower_img = None
_is_fullscreen = False
_sounds = {}
_music_playing = False
_BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def _make_laser_sound(start_freq=980, end_freq=180, duration=0.14, volume=0.22):
    try:
        sr = 22050
        n = int(sr * duration)
        buf = array.array("h")
        amp = int(32767 * volume)
        phase = 0.0
        for i in range(n):
            t = i / n
            freq = start_freq * ((end_freq / start_freq) ** t)
            phase += 2.0 * math.pi * freq / sr
            fade = (1.0 - t) ** 1.6
            noise = random.uniform(-0.18, 0.18) * (1.0 - t)
            val = math.sin(phase) + 0.35 * math.sin(phase * 2.0) + noise
            buf.append(max(-32767, min(32767, int(amp * fade * val))))
        return pygame.mixer.Sound(buffer=buf)
    except Exception:
        return None


def _make_noise_sound(duration=0.22, volume=0.28, lowpass=0.25):
    try:
        sr = 22050
        n = int(sr * duration)
        buf = array.array("h")
        amp = int(32767 * volume)
        prev = 0.0
        for i in range(n):
            t = i / n
            fade = (1.0 - t) ** 1.8
            raw = random.uniform(-1.0, 1.0)
            prev = prev + lowpass * (raw - prev)
            buf.append(max(-32767, min(32767, int(amp * fade * prev))))
        return pygame.mixer.Sound(buffer=buf)
    except Exception:
        return None


def _load_sound_file(name):
    for ext in [".wav", ".ogg", ".mp3"]:
        path = os.path.join(_BASE_DIR, "sounds", f"{name}{ext}")
        if os.path.exists(path):
            try:
                return pygame.mixer.Sound(path)
            except Exception as e:
                print(f"[SƏS XƏTASI] {path}: {e}")
    return None


def init_audio():
    if not pygame.mixer.get_init():
        try:
            pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
        except Exception as e:
            print(f"[MİXER XƏTASI] {e}")
            return
    if not _sounds:
        _sounds["shoot"] = _load_sound_file("shoot") or _make_laser_sound(1050, 190, 0.12, 0.18)
        _sounds["ult"] = _load_sound_file("ult") or _make_laser_sound(420, 65, 0.48, 0.30)
        _sounds["hit"] = _load_sound_file("hit") or _make_noise_sound(0.08, 0.22, 0.35)
        _sounds["boom"] = _load_sound_file("boom") or _make_noise_sound(0.32, 0.35, 0.12)


def play_sound(name):
    s = _sounds.get(name)
    if s:
        try:
            s.play()
        except Exception:
            pass


def start_boss_music():
    global _music_playing
    if _music_playing:
        return
    init_audio()
    sounds_dir = os.path.join(_BASE_DIR, "sounds")
    for fname in ["boss_music.mp3", "boss_music.ogg", "boss_music.wav"]:
        path = os.path.join(sounds_dir, fname)
        if os.path.exists(path):
            try:
                pygame.mixer.music.load(path)
                pygame.mixer.music.set_volume(0.6)
                pygame.mixer.music.play(-1)
                _music_playing = True
                return
            except Exception as e:
                print(f"[MUSİQİ XƏTASI] {path}: {e}")


def stop_boss_music():
    global _music_playing
    try:
        pygame.mixer.music.stop()
    except Exception:
        pass
    _music_playing = False


def toggle_fullscreen(ai_settings):
    global _is_fullscreen
    _is_fullscreen = not _is_fullscreen
    if _is_fullscreen:
        return pygame.display.set_mode(
            (ai_settings.screen_width, ai_settings.screen_height),
            pygame.FULLSCREEN | pygame.SCALED,
        )
    return pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height)
    )


def get_background():
    global _bg_img
    if _bg_img is None:
        for ext in [".jpg", ".jpeg", ".png"]:
            try:
                raw = pygame.image.load(f"image/background{ext}").convert()
                _bg_img = pygame.transform.smoothscale(raw, (1280, 720))
                break
            except Exception:
                continue
        if _bg_img is None:
            _bg_img = pygame.Surface((1280, 720))
            _bg_img.fill((205, 115, 55))
    return _bg_img


def get_tower_image():
    global _tower_img
    if _tower_img is None:
        for ext in [".png", ".jpg", ".jpeg"]:
            try:
                raw = pygame.image.load(f"image/tower{ext}").convert_alpha()
                bg_color = raw.get_at((0, 0))
                w, h = raw.get_size()
                for x in range(w):
                    for y in range(h):
                        r, g, b, a = raw.get_at((x, y))
                        if (
                            abs(r - bg_color[0]) < 30
                            and abs(g - bg_color[1]) < 30
                            and abs(b - bg_color[2]) < 30
                        ):
                            raw.set_at((x, y), (0, 0, 0, 0))
                _tower_img = pygame.transform.smoothscale(raw, (210, 210))
                break
            except Exception:
                continue
    return _tower_img


def check_events(ai_settings, screen, stats, sb, play_button,
                 attacker, tank, aliens, bullets, enemy_bullets):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            if play_button.rect.collidepoint(mx, my) and not stats.game_active:
                start_game(
                    ai_settings, screen, stats, sb,
                    attacker, tank, aliens, bullets, enemy_bullets
                )
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                sys.exit()
            elif event.key == pygame.K_F11:
                toggle_fullscreen(ai_settings)
            elif event.key == pygame.K_w:
                attacker.moving_up = True
            elif event.key == pygame.K_s:
                attacker.moving_down = True
            elif event.key == pygame.K_a:
                attacker.moving_left = True
            elif event.key == pygame.K_d:
                attacker.moving_right = True
            elif event.key == pygame.K_SPACE and stats.game_active and attacker.alive:
                fire_bullet(ai_settings, screen, attacker, bullets)
            elif event.key == pygame.K_e and stats.game_active and attacker.alive:
                fire_ultimate(ai_settings, screen, attacker, tank, stats, bullets)
            elif event.key == pygame.K_UP:
                tank.moving_up = True
            elif event.key == pygame.K_DOWN:
                tank.moving_down = True
            elif event.key == pygame.K_LEFT:
                tank.moving_left = True
            elif event.key == pygame.K_RIGHT:
                tank.moving_right = True
            elif event.key in (pygame.K_LSHIFT, pygame.K_RSHIFT) and stats.game_active and tank.alive:
                fire_bullet(ai_settings, screen, tank, bullets)
            elif event.key == pygame.K_RETURN and stats.game_active and tank.alive:
                fire_ultimate(ai_settings, screen, tank, attacker, stats, bullets)
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_w:
                attacker.moving_up = False
            elif event.key == pygame.K_s:
                attacker.moving_down = False
            elif event.key == pygame.K_a:
                attacker.moving_left = False
            elif event.key == pygame.K_d:
                attacker.moving_right = False
            elif event.key == pygame.K_UP:
                tank.moving_up = False
            elif event.key == pygame.K_DOWN:
                tank.moving_down = False
            elif event.key == pygame.K_LEFT:
                tank.moving_left = False
            elif event.key == pygame.K_RIGHT:
                tank.moving_right = False


def start_game(ai_settings, screen, stats, sb, attacker, tank,
               aliens, bullets, enemy_bullets):
    init_audio()
    stop_boss_music()
    ai_settings.initialize_dynamic_settings()
    stats.reset_stats()
    stats.game_active = True
    sb.prep_score()
    sb.prep_high_score()
    sb.prep_level()
    aliens.empty()
    bullets.empty()
    enemy_bullets.empty()
    attacker.reset_position(240)
    tank.reset_position(480)
    spawn_minion_wave(ai_settings, screen, aliens, count=7, level=stats.level)


def fire_bullet(ai_settings, screen, ship, bullets):
    if len(bullets) < ai_settings.bullets_allowed:
        bullets.add(Bullet(ai_settings, screen, ship, is_ultimate=False))
        play_sound("shoot")


def fire_ultimate(ai_settings, screen, ship, ally, stats, bullets):
    if ship.role == "attacker" and stats.attacker_hits >= ai_settings.ultimate_hits_required:
        stats.attacker_hits = 0
        bullets.add(Bullet(ai_settings, screen, ship, is_ultimate=True))
        play_sound("ult")
    elif ship.role == "tank" and stats.tank_hits >= ai_settings.ultimate_hits_required:
        stats.tank_hits = 0
        stats.tower_shield_timer = ai_settings.tank_shield_duration
        ship.heal_and_shield(ai_settings.tank_shield_duration)
        ally.heal_and_shield(ai_settings.tank_shield_duration)
        play_sound("ult")


def spawn_minion_wave(ai_settings, screen, aliens, count=7, level=1):
    for _ in range(count):
        aliens.add(Alien(ai_settings, screen, is_boss=False, level=level))


def _spawn_boss_4dir_targeted(ai_settings, attacker, tank, enemy_bullets):
    targets = [s for s in (attacker, tank) if s.alive]
    if not targets:
        return
    target = random.choice(targets)
    tx, ty = target.rect.center
    w, h = ai_settings.screen_width, ai_settings.screen_height
    spawns = [
        (tx, 10),
        (tx, h - 10),
        (10, ty),
        (w - 10, ty),
    ]
    spd = ai_settings.enemy_bullet_speed * 1.35
    for sx, sy in spawns:
        dx, dy = tx - sx, ty - sy
        dist = max(1.0, math.hypot(dx, dy))
        vx, vy = (dx / dist) * spd, (dy / dist) * spd
        enemy_bullets.add(EnemyBullet(sx, sy, vx, vy, is_boss=True))


def update_bullets(ai_settings, screen, stats, sb, attacker, tank,
                   aliens, bullets, enemy_bullets):
    bullets.update()
    for bullet in bullets.copy():
        if bullet.rect.left > ai_settings.screen_width:
            bullets.remove(bullet)

    collisions = pygame.sprite.groupcollide(bullets, aliens, False, False)
    for bullet, hit_aliens in collisions.items():
        if not bullet.is_ultimate and bullet in bullets:
            bullets.remove(bullet)
        for alien in hit_aliens:
            if bullet.is_ultimate:
                if id(alien) in bullet.hit_ids:
                    continue
                bullet.hit_ids.add(id(alien))
                dmg = 180 if alien.is_boss else bullet.damage
            else:
                dmg = bullet.damage

            alien.hp -= dmg
            play_sound("hit")
            if bullet.owner_role == "attacker":
                stats.attacker_hits = min(ai_settings.ultimate_hits_required, stats.attacker_hits + 1)
            else:
                stats.tank_hits = min(ai_settings.ultimate_hits_required, stats.tank_hits + 1)

            if alien.hp <= 0:
                aliens.remove(alien)
                play_sound("boom")
                pts = ai_settings.alien_points * (10 if alien.is_boss else 1)
                stats.score += pts
                sb.prep_score()
                if stats.score > stats.high_score:
                    stats.high_score = stats.score
                    sb.prep_high_score()
                if alien.is_boss:
                    stats.boss_active = False
                    stop_boss_music()
                    stats.level += 1
                    ai_settings.increase_speed()
                    sb.prep_level()

    enemy_bullets.update()
    for eb in enemy_bullets.copy():
        if (
            eb.rect.right < 0
            or eb.rect.left > ai_settings.screen_width
            or eb.rect.bottom < 0
            or eb.rect.top > ai_settings.screen_height
        ):
            enemy_bullets.remove(eb)
            continue

        if attacker.alive and eb.rect.colliderect(attacker.rect):
            enemy_bullets.remove(eb)
            attacker.take_damage(1)
            play_sound("hit")
        elif tank.alive and eb.rect.colliderect(tank.rect):
            enemy_bullets.remove(eb)
            tank.take_damage(1)
            play_sound("hit")

    if stats.score >= stats.next_boss_score and not stats.boss_active:
        stats.boss_active = True
        stats.next_boss_score += ai_settings.boss_spawn_score
        aliens.add(
            Alien(
                ai_settings, screen, is_boss=True,
                y_pos=ai_settings.screen_height // 2 - 90,
                level=stats.level
            )
        )
        start_boss_music()

    if len(aliens) < 6 and not stats.boss_active:
        spawn_minion_wave(ai_settings, screen, aliens, count=5, level=stats.level)


def update_aliens(ai_settings, screen, stats, sb, attacker, tank,
                  aliens, bullets, enemy_bullets):
    if stats.tower_shield_timer > 0:
        stats.tower_shield_timer -= 1

    aliens.update()
    tower_edge = 175
    for alien in aliens.copy():
        if alien.shoot_cooldown <= 0 and alien.rect.right <= ai_settings.screen_width + 20:
            if alien.is_boss:
                _spawn_boss_4dir_targeted(ai_settings, attacker, tank, enemy_bullets)
                alien.shoot_cooldown = 40
                play_sound("shoot")
            else:
                spd = ai_settings.enemy_bullet_speed
                enemy_bullets.add(EnemyBullet(alien.rect.left, alien.rect.centery, -spd, 0, is_boss=False))
                alien.shoot_cooldown = 95

        if alien.rect.left <= tower_edge and not alien.is_boss:
            aliens.remove(alien)
            if stats.tower_shield_timer == 0:
                stats.tower_hp -= 15
            if stats.tower_hp <= 0:
                stats.game_active = False
                stop_boss_music()
                pygame.mouse.set_visible(True)


def _draw_tower_hex_shield(screen, cx, cy, radius=120):
    surf = pygame.Surface((radius * 2 + 12, radius * 2 + 12), pygame.SRCALPHA)
    scx, scy = radius + 6, radius + 6
    pts = [
        (scx + radius * math.cos(math.radians(60 * i)), scy + radius * math.sin(math.radians(60 * i)))
        for i in range(6)
    ]
    pygame.draw.polygon(surf, (80, 210, 255, 65), pts)
    pygame.draw.polygon(surf, (180, 245, 255, 220), pts, 4)
    screen.blit(surf, (cx - scx, cy - scy))


def update_screen(ai_settings, screen, stats, sb, attacker, tank,
                  aliens, bullets, enemy_bullets, play_button):
    screen.blit(get_background(), (0, 0))

    tower_cx, tower_cy = 95, ai_settings.screen_height // 2
    tower_img = get_tower_image()
    if tower_img:
        t_rect = tower_img.get_rect(center=(tower_cx, tower_cy))
        screen.blit(tower_img, t_rect)
    else:
        pygame.draw.circle(screen, (50, 120, 200), (tower_cx, tower_cy), 95)

    bar_w = 150
    bx, by = tower_cx - bar_w // 2, tower_cy - 130
    pygame.draw.rect(screen, (25, 30, 35), (bx, by, bar_w, 12), border_radius=4)
    ratio = max(0, stats.tower_hp / ai_settings.tower_max_hp)
    pygame.draw.rect(screen, (45, 235, 95), (bx, by, int(bar_w * ratio), 12), border_radius=4)
    font = pygame.font.SysFont("consolas", 16, bold=True)
    hp_txt = font.render(f"{stats.tower_hp}/{ai_settings.tower_max_hp}", True, (220, 255, 220))
    screen.blit(hp_txt, (tower_cx - hp_txt.get_width() // 2, by - 18))

    if stats.tower_shield_timer > 0:
        _draw_tower_hex_shield(screen, tower_cx, tower_cy, radius=120)

    for bullet in bullets.sprites():
        bullet.draw_bullet()
    for eb in enemy_bullets.sprites():
        eb.draw_bullet(screen)

    attacker.blitme(stats.attacker_hits, ai_settings.ultimate_hits_required)
    tank.blitme(stats.tank_hits, ai_settings.ultimate_hits_required)
    for alien in aliens.sprites():
        alien.blitme()

    sb.show_score()

    if not stats.game_active:
        play_button.draw_button()

    pygame.display.flip()