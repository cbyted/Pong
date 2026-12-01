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
    WIN_INFO_COLOR,
    TITLE_TEXT_COLOR,
)


class HelpScene:
    """Muestra las instrucciones y permite volver a la escena anterior."""

    def __init__(self, assets):
        """
        Inicializa el fondo, las fuentes y el botón para regresar.

        Args:
            assets: Administrador de recursos del juego.
        """
        self.assets = assets
        self.background = self.assets.get_image("help", WIDTH, HEIGHT)

        # Fuentes para el título, subtítulo e instrucciones.
        self.title_font = self.assets.get_font(80)
        self.subtitle_font = self.assets.get_font(36)
        self.text_font = self.assets.get_font(26)

        # Define el área y la posición del botón para regresar.
        self.back_btn = pygame.Rect(0, 0, 340, 65)
        self.back_btn.center = (WIDTH // 2, HEIGHT - 100)

    def update(self):
        """No realiza actualizaciones; se incluye para mantener la interfaz de escenas."""

    def draw(self, screen):
        """Dibuja el fondo, las instrucciones y el botón para regresar."""
        screen.blit(self.background, (0, 0))

        # Dibuja el título centrado en la parte superior.
        title = self.title_font.render("HELP", True, TITLE_TEXT_COLOR)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, 200)))

        # Muestra la condición para ganar la partida.
        points = self.text_font.render(
            "First to 5 points wins!",
            True,
            WIN_INFO_COLOR,
        )
        screen.blit(points, points.get_rect(center=(WIDTH // 2, 500)))

        # Cambia los colores del botón cuando el cursor está encima.
        mouse_pos = pygame.mouse.get_pos()
        hovered = self.back_btn.collidepoint(mouse_pos)

        fill_color = FILL_COLOR_HOVERED if hovered else FILL_COLOR
        border_color = BORDER_COLOR_HOVERED if hovered else BORDER_COLOR
        text_color = TEXT_COLOR_HOVERED if hovered else TEXT_COLOR

        # Dibuja la sombra del botón.
        shadow = self.back_btn.move(0, 5)
        pygame.draw.rect(screen, (5, 7, 16), shadow)

        # Dibuja el borde y el área interior del botón.
        pygame.draw.rect(screen, border_color, self.back_btn)
        inner_rect = self.back_btn.inflate(-6, -6)
        pygame.draw.rect(screen, fill_color, inner_rect)

        # Centra el texto dentro del botón.
        text = self.text_font.render("BACK", True, text_color)
        screen.blit(text, text.get_rect(center=self.back_btn.center))

    def handle_event(self, event):
        """
        Comprueba si se hizo clic en el botón para regresar.

        Args:
            event: Evento de Pygame que se va a procesar.

        Returns:
            "back" si se hizo clic con el botón izquierdo dentro del botón;
            de lo contrario, None.
        """
        if (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
            and self.back_btn.collidepoint(event.pos)
        ):
            return "back"

        return None
