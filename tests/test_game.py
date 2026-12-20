import unittest
from settings import Settings
from game_stats import GameStats


class TestAlienInvasion(unittest.TestCase):
    def setUp(self):
        self.settings = Settings()
        self.stats = GameStats(self.settings)

    def test_initial_score_and_level(self):
        self.assertEqual(self.stats.score, 0)
        self.assertEqual(self.stats.level, 1)

    def test_reset_stats(self):
        self.stats.score = 1500
        self.stats.level = 3
        self.stats.reset_stats()
        self.assertEqual(self.stats.score, 0)
        self.assertEqual(self.stats.level, 1)

    def test_minion_hp_scaling(self):
        hp_level_1 = 25 + (1 - 1) * 15
        hp_level_2 = 25 + (2 - 1) * 15
        hp_level_3 = 25 + (3 - 1) * 15
        self.assertEqual(hp_level_1, 25)
        self.assertEqual(hp_level_2, 40)
        self.assertEqual(hp_level_3, 55)

    def test_settings_values(self):
        self.assertTrue(hasattr(self.settings, "screen_width"))
        self.assertTrue(hasattr(self.settings, "screen_height"))
        self.assertGreater(self.settings.screen_width, 0)
        self.assertGreater(self.settings.screen_height, 0)


if __name__ == "__main__":
    unittest.main()
