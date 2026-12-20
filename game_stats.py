class GameStats:
    """Oyun statistikası və 2 oyunçulu Qüllə müdafiəsi vəziyyəti."""

    def __init__(self, ai_settings):
        self.ai_settings = ai_settings
        self.game_active = False
        self.high_score = 0
        self.reset_stats()

    def reset_stats(self):
        self.ships_left = self.ai_settings.ship_limit
        self.score = 0
        self.level = 1
        self.tower_hp = self.ai_settings.tower_max_hp
        self.attacker_hits = 0
        self.tank_hits = 0
        self.tower_shield_timer = 0
        self.boss_active = False
        self.next_boss_score = self.ai_settings.boss_spawn_score