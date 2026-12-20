import pygame
import pygame.font


class Button:
    """Sci-fi üslubunda kölgəli və neon çərçivəli başlatma düyməsi."""

    def __init__(self, ai_settings, screen, msg="START MISSION"):
        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.width, self.height = 300, 74
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center

        self.font = pygame.font.SysFont("consolas", 30, bold=True)
        self.msg = msg
        self._render_text()

    def _render_text(self):
        self.msg_image = self.font.render(self.msg, True, (235, 255, 255))
        self.msg_rect = self.msg_image.get_rect(center=self.rect.center)

    def draw_button(self):
        mouse_pos = pygame.mouse.get_pos()
        is_hover = self.rect.collidepoint(mouse_pos)

        # Yarı-şəffaf kölgə
        shadow = self.rect.move(0, 6)
        shadow_surf = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        pygame.draw.rect(shadow_surf, (0, 0, 0, 140), shadow_surf.get_rect(), border_radius=14)
        self.screen.blit(shadow_surf, shadow.topleft)

        # Düymənin içi (hover olanda daha parlaq)
        fill_color = (20, 120, 150) if is_hover else (14, 72, 95)
        border_color = (120, 245, 255) if is_hover else (0, 210, 240)

        pygame.draw.rect(self.screen, fill_color, self.rect, border_radius=14)
        pygame.draw.rect(self.screen, border_color, self.rect, width=3, border_radius=14)

        # Kiçik daxili vurğu xətti
        inner = self.rect.inflate(-10, -10)
        pygame.draw.rect(self.screen, (0, 160, 190), inner, width=1, border_radius=10)

        self.screen.blit(self.msg_image, self.msg_rect)