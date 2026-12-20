import pygame.font


class Scoreboard:
    """Xal, rekord xal, səviyyə, Qüllə canı və Ultimate sayğacları."""

    def __init__(self, ai_settings, screen, stats):
        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.ai_settings = ai_settings
        self.stats = stats
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 32)
        self.prep_score()
        self.prep_high_score()
        self.prep_level()

    def prep_score(self):
        self.score_image = self.font.render(
            f"Score: {self.stats.score:,}", True, self.text_color
        )
        self.score_rect = self.score_image.get_rect(
            right=self.screen_rect.right - 20, top=15
        )

    def prep_high_score(self):
        self.high_score_image = self.font.render(
            f"High: {self.stats.high_score:,}", True, (255, 235, 130)
        )
        self.high_score_rect = self.high_score_image.get_rect(
            centerx=self.screen_rect.centerx, top=15
        )

    def prep_level(self):
        self.level_image = self.font.render(
            f"Lvl: {self.stats.level}", True, self.text_color
        )
        self.level_rect = self.level_image.get_rect(left=20, top=15)

    def show_score(self):
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)

        hud_txt = (
            f"Tower HP: {self.stats.tower_hp}  |  "
            f"ATK Ult: {self.stats.attacker_hits}/5 [E]  |  "
            f"TNK Ult: {self.stats.tank_hits}/5 [Enter]"
        )
        info_img = self.font.render(hud_txt, True, (255, 255, 255))
        self.screen.blit(info_img, (20, self.screen_rect.bottom - 50))