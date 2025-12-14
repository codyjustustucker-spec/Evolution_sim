import pygame
import pygame_gui


class UI:

    def __init__(
        self,
        width=1280,
        height=720,
        slider_specs=None,
        left_panel_width=260,
        top_bar_height=60,
        theme_path=None,
    ):
        pygame.init()

        # --- core surfaces / timing ---
        self.WIDTH = width
        self.HEIGHT = height
        self.LEFT_PANEL_WIDTH = left_panel_width
        self.TOP_BAR_HEIGHT = top_bar_height

        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("My Evolution Sim")
        self.clock = pygame.time.Clock()

        self.manager = pygame_gui.UIManager(
            (self.WIDTH, self.HEIGHT), theme_path
        )

        # --- world view rect & bounds (for your sim to use) ---
        self.SIM_VIEW_RECT = pygame.Rect(
            self.LEFT_PANEL_WIDTH,
            self.TOP_BAR_HEIGHT,
            self.WIDTH - self.LEFT_PANEL_WIDTH,
            self.HEIGHT - self.TOP_BAR_HEIGHT,
        )

        self.SIM_MIN_X = self.SIM_VIEW_RECT.left
        self.SIM_MAX_X = self.SIM_VIEW_RECT.right
        self.SIM_MIN_Y = self.SIM_VIEW_RECT.top
        self.SIM_MAX_Y = self.SIM_VIEW_RECT.bottom

        # --- palette / style ---
        # overall background
        self.BG_COLOR = (10, 10, 20)
        # sim area background
        self.SIM_BG_COLOR = (5, 5, 12)
        # panels
        self.PANEL_COLOR = (24, 24, 40)
        self.PANEL_BORDER = (90, 90, 130)
        # top bar
        self.TOP_BAR_COLOR = (30, 20, 50)
        self.TOP_BAR_ACCENT = (170, 120, 255)
        # text
        self.TEXT_COLOR = (230, 230, 240)
        self.MUTED_TEXT = (160, 160, 190)

        self.font = pygame.font.SysFont("segoe ui", 18)
        self.title_font = pygame.font.SysFont("segoe ui semibold", 22)

        # --- sliders ---
        if slider_specs is None:
            slider_specs = {
                "Sun Intensity": (0, 10),
                "Max Plants": (0, 1200),
                "Max Animals": (0, 200),
            }
        self.slider_specs = slider_specs
        self.slider_panel = None
        self.sliders = {}  # name -> slider element

        self._build_slider_panel()

    # internal helpers ===

    def _build_slider_panel(self):
        # left-side panel for controls
        panel_rect = pygame.Rect(
            10,
            self.TOP_BAR_HEIGHT + 10,
            self.LEFT_PANEL_WIDTH - 20,
            self.HEIGHT - self.TOP_BAR_HEIGHT - 20,
        )

        self.slider_panel = pygame_gui.elements.UIPanel(
            relative_rect=panel_rect,
            manager=self.manager,
        )

        self.sliders = {}
        row_height = 60
        top_padding = 40

        # panel header
        pygame_gui.elements.UILabel(
            relative_rect=pygame.Rect(10, 10, panel_rect.width - 20, 25),
            text="Controls",
            manager=self.manager,
            container=self.slider_panel,
        )

        for i, (name, value_range) in enumerate(self.slider_specs.items()):
            y_base = top_padding + i * row_height

            # label
            pygame_gui.elements.UILabel(
                relative_rect=pygame.Rect(
                    10, y_base - 5, panel_rect.width - 20, 20),
                text=name,
                manager=self.manager,
                container=self.slider_panel,
            )

            # slider
            slider = pygame_gui.elements.UIHorizontalSlider(
                relative_rect=pygame.Rect(
                    10, y_base + 18, panel_rect.width - 40, 20),
                start_value=value_range[0],
                value_range=value_range,
                manager=self.manager,
                container=self.slider_panel,
            )
            self.sliders[name.replace(" ", "_").lower()] = slider

    # event handling ===

    def handle_event(self, event, settings_dict):

        self.manager.process_events(event)

        if event.type == pygame.USEREVENT:
            if event.user_type == pygame_gui.UI_HORIZONTAL_SLIDER_MOVED:
                for name_key, slider in self.sliders.items():
                    if event.ui_element == slider and name_key in settings_dict:
                        settings_dict[name_key] = slider.get_current_value()

    # drawing ===

    def _draw_top_bar(self):
        top_bar_rect = pygame.Rect(0, 0, self.WIDTH, self.TOP_BAR_HEIGHT)

        # base bar
        pygame.draw.rect(
            self.screen,
            self.TOP_BAR_COLOR,
            top_bar_rect,
            border_radius=0,
        )

        # bottom accent line
        pygame.draw.line(
            self.screen,
            self.TOP_BAR_ACCENT,
            (0, self.TOP_BAR_HEIGHT - 2),
            (self.WIDTH, self.TOP_BAR_HEIGHT - 2),
            2,
        )

        # title
        title_surf = self.title_font.render(
            "My Evolution Sim", True, self.TEXT_COLOR)
        self.screen.blit(title_surf, (15, self.TOP_BAR_HEIGHT - 90 //
                         2 - title_surf.get_height() // 2))

        # subtle subtitle
        subtitle = "Environment • Population • Dynamics"
        sub_surf = self.font.render(subtitle, True, self.MUTED_TEXT)
        self.screen.blit(sub_surf, (15, self.TOP_BAR_HEIGHT - 90 //
                         2 + title_surf.get_height() // 2 - 2))

    def _draw_left_panel_shell(self):
        left_panel_rect = pygame.Rect(
            0,
            self.TOP_BAR_HEIGHT,
            self.LEFT_PANEL_WIDTH,
            self.HEIGHT - self.TOP_BAR_HEIGHT,
        )

        # panel shell behind the pygame_gui panel
        pygame.draw.rect(
            self.screen,
            self.PANEL_COLOR,
            left_panel_rect,
            border_radius=0,
        )

        pygame.draw.rect(
            self.screen,
            self.PANEL_BORDER,
            left_panel_rect,
            2,
            border_radius=0,
        )

    def _draw_sim_background(self):
        # sim area: dark background + subtle grid
        pygame.draw.rect(self.screen, self.SIM_BG_COLOR, self.SIM_VIEW_RECT)

        grid_spacing = 40
        grid_color = (25, 25, 40)

        # vertical lines
        x = self.SIM_VIEW_RECT.left - (self.SIM_VIEW_RECT.left % grid_spacing)
        while x < self.SIM_VIEW_RECT.right:
            pygame.draw.line(
                self.screen,
                grid_color,
                (x, self.SIM_VIEW_RECT.top),
                (x, self.SIM_VIEW_RECT.bottom),
                1,
            )
            x += grid_spacing

        # horizontal lines
        y = self.SIM_VIEW_RECT.top - (self.SIM_VIEW_RECT.top % grid_spacing)
        while y < self.SIM_VIEW_RECT.bottom:
            pygame.draw.line(
                self.screen,
                grid_color,
                (self.SIM_VIEW_RECT.left, y),
                (self.SIM_VIEW_RECT.right, y),
                1,
            )
            y += grid_spacing

    def draw_layout(self):
        # full background
        self.screen.fill(self.BG_COLOR)

        # sim area behind everything
        self._draw_sim_background()

        # structural shells
        self._draw_left_panel_shell()
        self._draw_top_bar()

    def draw_stats(
        self,
        sun_intensity,
        num_plants,
        num_animals,
        max_plants,
        max_animals,
    ):
        stats_text = (
            f"Sun: {sun_intensity:.0f}%    "
            f"Plants: {num_plants}/{int(max_plants)}    "
            f"Animals: {num_animals}/{int(max_animals)}"
        )
        stats_surf = self.font.render(stats_text, True, self.TEXT_COLOR)

        # background pill for readability
        padding_x = 12
        padding_y = 6
        x = self.LEFT_PANEL_WIDTH + 300
        y = self.TOP_BAR_HEIGHT // 2 - stats_surf.get_height() // 2

        bg_rect = pygame.Rect(
            x - padding_x,
            y - padding_y,
            stats_surf.get_width() + padding_x * 2,
            stats_surf.get_height() + padding_y * 2,
        )

        overlay = pygame.Surface(bg_rect.size, pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 130))
        self.screen.blit(overlay, bg_rect.topleft)
        pygame.draw.rect(self.screen, self.TOP_BAR_ACCENT,
                         bg_rect, 1, border_radius=12)

        self.screen.blit(stats_surf, (x, y))

    def draw_plants(self, world):
        for plant in world.plants:
            pos = (int(plant.x), int(plant.y))
            radius = int(plant.radius)

            # outer glow
            pygame.draw.circle(self.screen, (20, 70, 30), pos, radius + 2)
            pygame.draw.circle(self.screen, (40, 150, 60), pos, radius)

    def draw_animals(self, world):
        for animal in world.animals:
            pos = (int(animal.x), int(animal.y))
            radius = int(animal.radius)

            # soft outline
            outline_radius = radius + 2
            pygame.draw.circle(self.screen, (0, 0, 0), pos, outline_radius)

            # body
            pygame.draw.circle(self.screen, animal.color, pos, radius)

            # mark sex visually (simple inner dot)
            if getattr(animal, "sex", 0) == 1:
                inner_radius = max(2, radius // 2)
                pygame.draw.circle(self.screen, (0, 0, 0), pos, inner_radius)

    # ui update ===

    def update_ui(self, dt):
        self.manager.update(dt)
        self.manager.draw_ui(self.screen)
        pygame.display.flip()
