import math
import random
import pygame


class Ship:
    """Attacker və ya Tank rolunda gəmi (can, ulti barı, dirilmə, Frieren qalxanı)."""

    def __init__(self, ai_settings, screen, role="attacker", start_y=300):
        self.screen = screen
        self.ai_settings = ai_settings
        self.role = role
        self.speed = (
            ai_settings.attacker_speed
            if role == "attacker"
            else ai_settings.tank_speed
        )

        self.max_hp = ai_settings.ship_max_hp
        self.hp = self.max_hp
        self.alive = True
        self.respawn_timer = 0
        self.shield_timer = 0
        self.start_y = start_y

        self.font = pygame.font.SysFont("consolas", 14, bold=True)

        loaded = False
        if role == "tank":
            for ext in [".png", ".jpg", ".jpeg"]:
                try:
                    raw_image = pygame.image.load(f"image/tank{ext}").convert_alpha()
                    self._remove_solid_bg(raw_image, tolerance=35)
                    self.image = pygame.transform.smoothscale(raw_image, (115, 80))
                    loaded = True
                    break
                except Exception:
                    continue
        else:
            for ext in [".png", ".jpg", ".jpeg"]:
                try:
                    raw_image = pygame.image.load(f"image/ship{ext}").convert_alpha()
                    raw_image = pygame.transform.smoothscale(raw_image, (68, 68))
                    self._remove_checkerboard_bg(raw_image)
                    self.image = pygame.transform.rotate(raw_image, -90)
                    loaded = True
                    break
                except Exception:
                    continue

        if not loaded:
            self.image = pygame.Surface((70, 50), pygame.SRCALPHA)
            color = (0, 230, 255) if role == "attacker" else (255, 170, 40)
            pygame.draw.polygon(self.image, color, [(70, 25), (10, 5), (20, 25), (10, 45)])

        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        self.moving_up = False
        self.moving_down = False
        self.moving_left = False
        self.moving_right = False
        self.reset_position(start_y)

    def _remove_solid_bg(self, img, tolerance=35):
        bg_color = img.get_at((0, 0))
        w, h = img.get_size()
        for x in range(w):
            for y in range(h):
                r, g, b, a = img.get_at((x, y))
                if (
                    abs(r - bg_color[0]) < tolerance
                    and abs(g - bg_color[1]) < tolerance
                    and abs(b - bg_color[2]) < tolerance
                ):
                    img.set_at((x, y), (0, 0, 0, 0))

    def _remove_checkerboard_bg(self, img):
        w, h = img.get_size()
        for x in range(w):
            for y in range(h):
                r, g, b, a = img.get_at((x, y))
                if r > 180 and g > 180 and b > 180 and abs(r - g) < 15 and abs(g - b) < 15:
                    img.set_at((x, y), (0, 0, 0, 0))

    def reset_position(self, y_pos):
        self.rect.left = self.ai_settings.tower_width + (
            90 if self.role == "attacker" else 20
        )
        self.rect.centery = y_pos
        self.center_x = float(self.rect.centerx)
        self.center_y = float(self.rect.centery)
        self.hp = self.max_hp
        self.alive = True
        self.respawn_timer = 0
        self.shield_timer = 0

    def take_damage(self, amount=1):
        if not self.alive or self.shield_timer > 0:
            return False
        self.hp -= amount
        if self.hp <= 0:
            self.hp = 0
            self.alive = False
            self.respawn_timer = self.ai_settings.respawn_time_frames
            return True
        return False

    def heal_and_shield(self, duration):
        self.hp = self.max_hp
        self.alive = True
        self.respawn_timer = 0
        self.shield_timer = duration

    def update(self):
        if self.shield_timer > 0:
            self.shield_timer -= 1

        if not self.alive:
            if self.respawn_timer > 0:
                self.respawn_timer -= 1
            if self.respawn_timer <= 0:
                self.reset_position(self.start_y)
            return

        if self.moving_up and self.rect.top > 60:
            self.center_y -= self.speed
        if self.moving_down and self.rect.bottom < self.screen_rect.bottom - 95:
            self.center_y += self.speed
        if self.moving_left and self.rect.left > self.ai_settings.tower_width + 5:
            self.center_x -= self.speed
        if self.moving_right and self.rect.right < self.screen_rect.centerx:
            self.center_x += self.speed

        self.rect.centerx = int(self.center_x)
        self.rect.centery = int(self.center_y)

    def _draw_frieren_shield(self):
        """Frieren animesindəki altıbucaqlı (hexagonal) parıldayan sehrli qalxan."""
        r = max(self.rect.width, self.rect.height) // 2 + 18
        cx, cy = self.rect.center
        surf = pygame.Surface((r * 2 + 16, r * 2 + 16), pygame.SRCALPHA)
        scx, scy = r + 8, r + 8

        # Altıbucaqlı kontur
        pts = []
        for i in range(6):
            ang = math.radians(60 * i + 30)
            pts.append((scx + r * math.cos(ang), scy + r * math.sin(ang)))
        pygame.draw.polygon(surf, (90, 210, 255, 65), pts)
        pygame.draw.polygon(surf, (170, 245, 255, 220), pts, 3)

        # Daxili altıbucaqlı naxış
        inner_pts = []
        for i in range(6):
            ang = math.radians(60 * i + 30)
            inner_pts.append((scx + r * 0.6 * math.cos(ang), scy + r * 0.6 * math.sin(ang)))
        pygame.draw.polygon(surf, (180, 245, 255, 130), inner_pts, 1)

        self.screen.blit(surf, (cx - scx, cy - scy))

    def blitme(self, ult_hits=0, ult_required=5):
        if not self.alive:
            secs = max(1, math.ceil(self.respawn_timer / 60))
            txt = self.font.render(f"Respawn: {secs}s", True, (255, 220, 120))
            self.screen.blit(txt, (self.rect.centerx - txt.get_width() // 2, self.rect.centery))
            return

        flame_len = random.randint(12, 24)
        cy = self.rect.centery
        left = self.rect.left + 4
        pygame.draw.polygon(
            self.screen, (255, 120, 20),
            [(left, cy - 8), (left, cy + 8), (left - flame_len, cy)],
        )
        pygame.draw.polygon(
            self.screen, (255, 240, 100),
            [(left, cy - 4), (left, cy + 4), (left - int(flame_len * 0.6), cy)],
        )
        self.screen.blit(self.image, self.rect)

        if self.shield_timer > 0:
            self._draw_frieren_shield()

        # Üstündə Yaşıl Can Barı + Rəqəm
        bar_w = max(70, self.rect.width - 10)
        bar_x = self.rect.centerx - bar_w // 2
        hp_y = self.rect.top - 22

        pygame.draw.rect(self.screen, (30, 30, 35), (bar_x, hp_y, bar_w, 8), border_radius=3)
        hp_ratio = max(0, self.hp / self.max_hp)
        pygame.draw.rect(
            self.screen, (50, 235, 95),
            (bar_x, hp_y, int(bar_w * hp_ratio), 8), border_radius=3
        )
        hp_txt = self.font.render(f"{self.hp}/{self.max_hp}", True, (220, 255, 220))
        self.screen.blit(hp_txt, (bar_x + bar_w + 5, hp_y - 3))

        # Can barının altında Mavi Ulti Dolma Barı
        ult_y = hp_y + 10
        pygame.draw.rect(self.screen, (20, 25, 45), (bar_x, ult_y, bar_w, 6), border_radius=3)
        ult_ratio = min(1.0, ult_hits / max(1, ult_required))
        ult_color = (80, 220, 255) if ult_ratio >= 1.0 else (40, 130, 255)
        pygame.draw.rect(
            self.screen, ult_color,
            (bar_x, ult_y, int(bar_w * ult_ratio), 6), border_radius=3
        )