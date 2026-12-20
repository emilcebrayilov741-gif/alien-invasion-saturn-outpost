import random
import math
import pygame
from pygame.sprite import Sprite

_minion_cache = None
_boss_cache = None


def _remove_solid_bg(img, tolerance=35):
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


def _get_minion_image():
    global _minion_cache
    if _minion_cache is None:
        size = 68
        for ext in [".png", ".jpg", ".jpeg"]:
            try:
                raw = pygame.image.load(f"image/minion{ext}").convert_alpha()
                _remove_solid_bg(raw, tolerance=35)
                _minion_cache = pygame.transform.smoothscale(raw, (size, int(size * 0.82)))
                break
            except Exception:
                continue
        if _minion_cache is None:
            _minion_cache = pygame.Surface((55, 55), pygame.SRCALPHA)
            pygame.draw.polygon(_minion_cache, (180, 30, 45), [(4, 27), (47, 8), (35, 27), (47, 47)])
    return _minion_cache


def _get_boss_image():
    global _boss_cache
    if _boss_cache is None:
        size = 250
        for ext in [".png", ".jpg", ".jpeg"]:
            try:
                raw = pygame.image.load(f"image/boss{ext}").convert_alpha()
                w, h = raw.get_size()
                crop_rect = pygame.Rect(
                    int(w * 0.08), int(h * 0.20), int(w * 0.84), int(h * 0.48)
                )
                cropped = raw.subsurface(crop_rect).copy()
                _remove_solid_bg(cropped, tolerance=25)
                _boss_cache = pygame.transform.smoothscale(cropped, (size, int(size * 0.72)))
                break
            except Exception:
                continue
        if _boss_cache is None:
            _boss_cache = pygame.Surface((220, 160), pygame.SRCALPHA)
            pygame.draw.polygon(_boss_cache, (150, 20, 50), [(4, 80), (210, 8), (180, 80), (210, 152)])
    return _boss_cache


class Alien(Sprite):
    """Sağdan sola gələn Minion və ya Böyük Boss."""

    def __init__(self, ai_settings, screen, is_boss=False, y_pos=None, level=1):
        super().__init__()
        self.screen = screen
        self.ai_settings = ai_settings
        self.is_boss = is_boss
        self.image = _get_boss_image() if is_boss else _get_minion_image()

        self.max_hp = (
            ai_settings.boss_max_hp + (level - 1) * 150
            if is_boss
            else 25 + (level - 1) * 15
        )
        self.speed_x = (
            ai_settings.alien_speed_factor * 0.40
            if is_boss
            else ai_settings.alien_speed_factor * random.uniform(0.85, 1.30)
        )

        self.hp = self.max_hp
        self.rect = self.image.get_rect()
        self.rect.x = ai_settings.screen_width + random.randint(20, 140)
        self.rect.y = (
            y_pos if y_pos is not None
            else random.randint(90, ai_settings.screen_height - 130)
        )
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        self.wave_offset = random.uniform(0, 6.28)
        self.shoot_cooldown = random.randint(25, 45) if is_boss else random.randint(70, 150)

    def update(self):
        if self.is_boss and self.rect.right <= self.ai_settings.screen_width - 80:
            self.wave_offset += 0.04
            self.y += math.sin(self.wave_offset) * 1.8
            self.rect.y = max(70, min(self.ai_settings.screen_height - self.rect.height - 90, int(self.y)))
        else:
            self.x -= self.speed_x
            self.wave_offset += 0.05
            self.y += math.sin(self.wave_offset) * (0.6 if not self.is_boss else 1.2)
            self.rect.x = int(self.x)
            self.rect.y = int(self.y)

        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1

    def blitme(self):
        self.screen.blit(self.image, self.rect)
        w = self.rect.width
        ratio = max(0, self.hp / self.max_hp)
        pygame.draw.rect(self.screen, (60, 0, 0), (self.rect.x, self.rect.y - 8, w, 6))
        pygame.draw.rect(self.screen, (50, 255, 100), (self.rect.x, self.rect.y - 8, int(w * ratio), 6))