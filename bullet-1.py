import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):
    """Oyunçu güllələri və Attacker-in qırmızı Zoltraak lazeri."""

    def __init__(self, ai_settings, screen, ship, is_ultimate=False):
        super().__init__()
        self.screen = screen
        self.owner_role = ship.role
        self.is_ultimate = is_ultimate
        self.speed_factor = ai_settings.bullet_speed_factor
        self.hit_ids = set()

        if is_ultimate and ship.role == "attacker":
            self.width, self.height = 460, 26
            self.color = (255, 45, 45)
            self.damage = 120
            self.speed_factor = 18.0
        elif ship.role == "tank":
            self.width, self.height = 24, 10
            self.color = (255, 190, 50)
            self.damage = 18
        else:
            self.width, self.height = 20, 7
            self.color = (0, 235, 255)
            self.damage = 14

        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.left = ship.rect.right - 6
        self.rect.centery = ship.rect.centery
        self.x = float(self.rect.x)

    def update(self):
        self.x += self.speed_factor
        self.rect.x = int(self.x)

    def draw_bullet(self):
        if self.is_ultimate:
            glow = self.rect.inflate(0, 18)
            glow_surf = pygame.Surface((glow.width, glow.height), pygame.SRCALPHA)
            pygame.draw.rect(glow_surf, (255, 20, 20, 110), glow_surf.get_rect(), border_radius=18)
            self.screen.blit(glow_surf, glow.topleft)

            pygame.draw.rect(self.screen, (255, 50, 50), self.rect, border_radius=10)
            core = self.rect.inflate(0, -14)
            pygame.draw.rect(self.screen, (255, 235, 235), core, border_radius=6)

            pygame.draw.ellipse(
                self.screen, (255, 120, 120),
                (self.rect.left - 8, self.rect.centery - 22, 16, 44), 3
            )
        else:
            pygame.draw.rect(self.screen, self.color, self.rect, border_radius=3)


class EnemyBullet(Sprite):
    """Minion və Boss-dan atılan güllə (yalnız gəmilərə zərər verir)."""

    def __init__(self, x, y, vx, vy, is_boss=False):
        super().__init__()
        self.is_boss = is_boss
        size = 14 if is_boss else 9
        self.rect = pygame.Rect(0, 0, size, size)
        self.rect.center = (int(x), int(y))
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        self.vx = vx
        self.vy = vy
        self.color = (255, 60, 220) if is_boss else (255, 130, 30)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

    def draw_bullet(self, screen):
        pygame.draw.circle(screen, self.color, self.rect.center, self.rect.width // 2)
        pygame.draw.circle(screen, (255, 255, 255), self.rect.center, max(2, self.rect.width // 4))