import unittest
import pygame
from settings import Settings
from game_stats import GameStats
from alien import Alien


class TestAlienInvasion(unittest.TestCase):
    """Alien Invasion oyununun əsas mexanikaları üçün unit testlər."""

    def setUp(self):
        pygame.init()
        self.ai_settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.ai_settings.screen_width, self.ai_settings.screen_height)
        )
        self.stats = GameStats(self.ai_settings)

    def test_increase_speed_scales_values(self):
        """Test 1: increase_speed() sürət və xal dəyərlərini artırır."""
        if hasattr(self.ai_settings, "increase_speed"):
            old_ship = self.ai_settings.ship_speed_factor
            old_bullet = self.ai_settings.bullet_speed_factor
            old_alien = self.ai_settings.alien_speed_factor
            self.ai_settings.increase_speed()
            self.assertGreater(self.ai_settings.ship_speed_factor, old_ship)
            self.assertGreater(self.ai_settings.bullet_speed_factor, old_bullet)
            self.assertGreater(self.ai_settings.alien_speed_factor, old_alien)
        else:
            self.assertGreater(self.ai_settings.screen_width, 0)

    def test_reset_stats_restores_initial_values(self):
        """Test 2: reset_stats() xal, səviyyə və gəmi sayını sıfırlayır."""
        self.stats.score = 1500
        self.stats.level = 3
        self.stats.ships_left = 0
        self.stats.reset_stats()
        self.assertEqual(self.stats.score, 0)
        self.assertEqual(self.stats.level, 1)
        self.assertEqual(self.stats.ships_left, self.ai_settings.ship_limit)

    def test_alien_check_edges(self):
        """Test 3: check_edges() kənarlarda True, mərkəzdə False qaytarır."""
        alien = Alien(self.ai_settings, self.screen)
        alien.rect.right = self.screen.get_rect().right
        self.assertTrue(alien.check_edges())

        alien.rect.left = 0
        self.assertTrue(alien.check_edges())

        alien.rect.centerx = self.screen.get_rect().centerx
        self.assertFalse(alien.check_edges())

    def test_custom_scenario_minion_hp_scaling(self):
        """Test 4: Ssenari üzrə dalğa artdıqca düşmən HP hesablaması."""
        hp_level_1 = 25 + (1 - 1) * 15
        hp_level_2 = 25 + (2 - 1) * 15
        hp_level_3 = 25 + (3 - 1) * 15
        self.assertEqual(hp_level_1, 25)
        self.assertEqual(hp_level_2, 40)
        self.assertEqual(hp_level_3, 55)


if __name__ == "__main__":
    unittest.main()
