import pygame
from settings import (
    WIDTH,
    HEIGHT,
    FILL_COLOR,
    FILL_COLOR_HOVERED,
    BORDER_COLOR,
    BORDER_COLOR_HOVERED,
    TEXT_COLOR,
    TEXT_COLOR_HOVERED,
    TITLE_TEXT_COLOR,
    BUTTON_WIDTH,
    BUTTON_HEIGHT,
)


class MenuScene:
    """Muestra el menú principal y gestiona sus opciones."""

    def __init__(self, assets):
        """
        Inicializa el fondo, las fuentes y los botones del menú.

        Args:
            assets: Administrador de recursos del juego.
        """
        self.assets = assets
        self.background = self.assets.get_image("menu", WIDTH, HEIGHT)

        self.title_font = self.assets.get_font(80)
        self.text_font = self.assets.get_font(36)

        # Crea los botones con el tamaño definido en la configuración.
        self.play_btn = pygame.Rect(0, 0, BUTTON_WIDTH, BUTTON_HEIGHT)
        self.help_btn = pygame.Rect(0, 0, BUTTON_WIDTH, BUTTON_HEIGHT)
        self.leave_btn = pygame.Rect(0, 0, BUTTON_WIDTH, BUTTON_HEIGHT)

        # Relaciona cada botón con su texto y la acción que devuelve.
        self.buttons = [
            (self.play_btn, "PLAY", "play"),
            (self.help_btn, "HELP", "help"),
            (self.leave_btn, "LEAVE", "leave"),
        ]

        # Distribuye los botones verticalmente en el centro de la pantalla.
        self.play_btn.center = (WIDTH // 2, HEIGHT // 2)
        self.help_btn.center = (WIDTH // 2, HEIGHT // 2 + 120)
        self.leave_btn.center = (WIDTH // 2, HEIGHT // 2 + 120 * 2)

    def update(self):
        """No realiza actualizaciones; mantiene la interfaz común de las escenas."""

    def draw(self, screen):
        """Dibuja el fondo, el título y los botones del menú."""
        screen.blit(self.background, (0, 0))

        # Dibuja el título centrado.
        title = self.title_font.render("= PONG =", True, TITLE_TEXT_COLOR)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, 250)))

        mouse_pos = pygame.mouse.get_pos()

        # Dibuja cada botón y adapta sus colores al estado del cursor.
        for button, label, _ in self.buttons:
            hovered = button.collidepoint(mouse_pos)

            fill_color = FILL_COLOR_HOVERED if hovered else FILL_COLOR
            border_color = BORDER_COLOR_HOVERED if hovered else BORDER_COLOR
            text_color = TEXT_COLOR_HOVERED if hovered else TEXT_COLOR

            # Dibuja una sombra ligeramente desplazada.
            shadow = button.move(0, 5)
            pygame.draw.rect(screen, (5, 7, 16), shadow)

            # Dibuja el borde y el interior del botón.
            pygame.draw.rect(screen, border_color, button)
            inner_rect = button.inflate(-6, -6)
            pygame.draw.rect(screen, fill_color, inner_rect)

            # Centra el texto dentro del botón.
            text = self.text_font.render(label, True, text_color)
            screen.blit(text, text.get_rect(center=button.center))

    def handle_event(self, event):
        """
        Procesa clics y teclas del menú.

        Args:
            event: Evento de Pygame que se va a procesar.

        Returns:
            La acción del botón seleccionado, "play" al presionar Enter,
            "leave" al presionar Escape o None si no hay una acción.
        """
        # Comprueba si se hizo clic izquierdo sobre alguno de los botones.
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for button, _, action in self.buttons:
                if button.collidepoint(event.pos):
                    return action

        # Permite iniciar o salir usando el teclado.
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                return "play"
            if event.key == pygame.K_ESCAPE:
                return "leave"

        return None
