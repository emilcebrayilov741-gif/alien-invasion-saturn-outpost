class Settings:
    """Bütün oyun tənzimləmələri."""

    def __init__(self):
        self.screen_width = 1280
        self.screen_height = 720
        self.bg_color = (205, 115, 55)
        self.horizon_color = (140, 65, 35)
        self.ground_color = (110, 50, 25)

        # Qüllə və gəmilər
        self.tower_width = 180
        self.tower_max_hp = 200
        self.ship_limit = 3
        self.ship_max_hp = 8  # 8 rəqib gülləsi gəmini öldürür
        self.respawn_time_frames = 180  # 60 FPS * 3 saniyə

        # Güllə və Ultimate
        self.bullets_allowed = 18
        self.ultimate_hits_required = 5
        self.tank_shield_duration = 300  # 5 saniyə qalxan

        # Boss
        self.boss_spawn_score = 10000
        self.boss_max_hp = 600
        self.alien_points = 250

        self.speedup_scale = 1.12
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        self.attacker_speed = 6.2
        self.tank_speed = 4.6
        self.bullet_speed_factor = 11.0
        self.enemy_bullet_speed = 5.5
        self.alien_speed_factor = 2.0

    def increase_speed(self):
        self.attacker_speed *= self.speedup_scale
        self.tank_speed *= self.speedup_scale
        self.bullet_speed_factor *= self.speedup_scale
        self.alien_speed_factor *= self.speedup_scale