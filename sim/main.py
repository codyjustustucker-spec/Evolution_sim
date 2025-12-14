import pygame
import sys
import ui
import stat_logging
import startup
import startup_ui
from sim_engine import world
from sim_engine import config

# pygame setup ===
pygame.init()

# create window BEFORE startup UI so it can draw on it
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("My Evolution Sim")

# --- STARTUP MENU ---
menu_settings = startup_ui.run_startup_menu(screen)
startup.apply_settings(menu_settings)
# --- END STARTUP MENU ---

clock = pygame.time.Clock()
running = True


# Set up Variables
w = world.World()
main_ui = ui.UI()

stats = stat_logging.StatCollector(sample_rate=10, print_rate=500)


config.SIM_LEFT_WALL = main_ui.LEFT_PANEL_WIDTH
config.SIM_RIGHT_WALL = main_ui.WIDTH
config.SIM_TOP_WALL = main_ui.TOP_BAR_HEIGHT
config.SIM_BOTTOM_WALL = main_ui.HEIGHT


# Slider-controlled settings
settings = {
    "sun_intensity": config.sun_intensity,
    "max_plants":    config.max_plants,
    "max_animals":   config.max_animals
}


# Run  start up function
w.init_spawn_plants()
w.init_spawn_animals()


# Main Loop ===
while running:

    # Framerate and Framerate Cap
    dt = clock.tick(config.SIM_SPEED * 30) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Pygame_gui
        main_ui.handle_event(event, settings)

    # push slider vaules back into config
    config.sun_intensity = int(settings["sun_intensity"])
    config.max_plants = int(settings["max_plants"])
    config.max_animals = int(settings["max_animals"])

    # world update (Skip to pause)
    w.update(dt)

    stats.collect(w)

    # Draw ===
    main_ui.draw_layout()

    # Draw sim content
    main_ui.draw_plants(w)
    main_ui.draw_animals(w)

    # stats bar
    main_ui.draw_stats(
        sun_intensity=settings["sun_intensity"],
        num_plants=len(w.plants),
        num_animals=len(w.animals),
        max_plants=settings["max_plants"],
        max_animals=settings["max_animals"],
    )

    # Finish UI layer + flip
    main_ui.update_ui(dt)

# Exports stats and close
stats.export_stats("stats.txt")
stats.export_babies("babies.txt")
pygame.quit()
sys.exit()
