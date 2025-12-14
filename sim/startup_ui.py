import pygame
from sim_engine import config


def run_startup_menu(screen):
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("arial", 26, bold=True)
    small = pygame.font.SysFont("arial", 22)

    WIDTH, HEIGHT = screen.get_size()

    # values
    plants = config.starting_plants
    animals = config.starting_animals

    # layout
    center_x = WIDTH // 2

    start_button = pygame.Rect(center_x - 150, 420, 300, 60)

    # +/- buttons
    def btn(x, y): return pygame.Rect(x, y, 45, 45)

    plants_minus = btn(center_x - 100, 180)
    plants_plus = btn(center_x + 55, 180)

    animals_minus = btn(center_x - 100, 260)
    animals_plus = btn(center_x + 55, 260)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx, my = event.pos

                if plants_minus.collidepoint(mx, my):
                    plants = max(1, plants - 1)
                if plants_plus.collidepoint(mx, my):
                    plants += 1

                if animals_minus.collidepoint(mx, my):
                    animals = max(1, animals - 1)
                if animals_plus.collidepoint(mx, my):
                    animals += 1

                if start_button.collidepoint(mx, my):
                    return {
                        "starting_plants": plants,
                        "starting_animals": animals,
                    }

        # DRAW
        screen.fill((30, 30, 40))

        # title
        title = font.render("World Setup", True, (240, 240, 255))
        screen.blit(title, (center_x - title.get_width() // 2, 80))

        # region---- Plants ----
        plants_label = small.render("Starting Plants", True, (200, 200, 220))
        screen.blit(plants_label, (center_x -
                    plants_label.get_width() // 2, 140))

        pygame.draw.rect(screen, (70, 70, 90), plants_minus, border_radius=8)
        pygame.draw.rect(screen, (70, 70, 90), plants_plus, border_radius=8)
        screen.blit(font.render("-", True, (255, 255, 255)),
                    (plants_minus.x + 14, plants_minus.y + 6))
        screen.blit(font.render("+", True, (255, 255, 255)),
                    (plants_plus.x + 14, plants_plus.y + 6))

        pv = font.render(str(plants), True, (255, 255, 255))
        screen.blit(pv, (center_x - pv.get_width() // 2, 185))
        # endregion

        # region---- Animals ----
        animals_label = small.render("Starting Animals", True, (200, 200, 220))
        screen.blit(animals_label, (center_x -
                    animals_label.get_width() // 2, 220))

        pygame.draw.rect(screen, (70, 70, 90), animals_minus, border_radius=8)
        pygame.draw.rect(screen, (70, 70, 90), animals_plus, border_radius=8)
        screen.blit(font.render("-", True, (255, 255, 255)),
                    (animals_minus.x + 14, animals_minus.y + 6))
        screen.blit(font.render("+", True, (255, 255, 255)),
                    (animals_plus.x + 14, animals_plus.y + 6))

        av = font.render(str(animals), True, (255, 255, 255))
        screen.blit(av, (center_x - av.get_width() // 2, 265))
        # endregion

        # region---- Start button ----
        pygame.draw.rect(screen, (80, 150, 80), start_button, border_radius=12)
        st = font.render("Start Simulation", True, (255, 255, 255))
        screen.blit(st, (center_x - st.get_width() // 2, 435))
        # endregion

        pygame.display.flip()
        clock.tick(60)
