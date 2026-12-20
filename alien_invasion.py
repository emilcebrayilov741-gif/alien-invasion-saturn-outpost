import pygame
from pygame.sprite import Group

from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from button import Button
from ship import Ship
import game_functions as gf


def run_game():
    pygame.init()
    gf.init_audio()
    ai_settings = Settings()
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height)
    )
    pygame.display.set_caption("Alien Invasion: Saturn Outpost (2P Defense)")
    clock = pygame.time.Clock()

    play_button = Button(ai_settings, screen, "START MISSION")
    stats = GameStats(ai_settings)
    sb = Scoreboard(ai_settings, screen, stats)

    attacker = Ship(ai_settings, screen, role="attacker", start_y=240)
    tank = Ship(ai_settings, screen, role="tank", start_y=480)

    bullets = Group()
    enemy_bullets = Group()
    aliens = Group()

    gf.spawn_minion_wave(ai_settings, screen, aliens, count=7)

    while True:
        gf.check_events(
            ai_settings, screen, stats, sb, play_button,
            attacker, tank, aliens, bullets, enemy_bullets
        )

        if stats.game_active:
            attacker.update()
            tank.update()
            gf.update_bullets(
                ai_settings, screen, stats, sb,
                attacker, tank, aliens, bullets, enemy_bullets
            )
            gf.update_aliens(
                ai_settings, screen, stats, sb,
                attacker, tank, aliens, bullets, enemy_bullets
            )

        gf.update_screen(
            ai_settings, screen, stats, sb,
            attacker, tank, aliens, bullets, enemy_bullets, play_button
        )
        clock.tick(60)

if __name__ == "__main__":
    run_game()