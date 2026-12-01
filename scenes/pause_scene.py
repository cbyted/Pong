import pygame
from settings import (
    WIDTH,
    HEIGHT,
    BUTTON_WIDTH,
    BUTTON_HEIGHT,
    FILL_COLOR,
    FILL_COLOR_HOVERED,
    BORDER_COLOR,
    BORDER_COLOR_HOVERED,
    TEXT_COLOR,
    TEXT_COLOR_HOVERED,
    TITLE_TEXT_COLOR,
)


class PauseScene:
    """Muestra el menú de pausa y gestiona sus opciones."""

    def __init__(self, assets):
        """
        Inicializa el fondo, las fuentes y los botones de pausa.

        Args:
            assets: Administrador de recursos del juego.
        """
        self.assets = assets
        self.background = self.assets.get_image("pause", WIDTH, HEIGHT)

        self.title_font = self.assets.get_font(60)
        self.text_font = self.assets.get_font(26)

        # Crea los botones para reanudar la partida o salir.
        self.back_btn = pygame.Rect(0, 0, BUTTON_WIDTH, BUTTON_HEIGHT)
        self.leave_btn = pygame.Rect(0, 0, BUTTON_WIDTH, BUTTON_HEIGHT)

        self.back_btn.center = (WIDTH // 2, HEIGHT // 2 + 200)
        self.leave_btn.center = (WIDTH // 2, HEIGHT // 2 + 280)

        # Asocia cada botón con su texto y la acción correspondiente.
        self.buttons = [
            (self.back_btn, "BACK", "back"),
            (self.leave_btn, "LEAVE", "leave"),
        ]

    def draw(self, screen):
        """Dibuja el fondo, el mensaje de pausa y los botones."""
        screen.blit(self.background, (0, 0))

        # Muestra el título de la escena.
        title = self.title_font.render("PAUSED", True, TITLE_TEXT_COLOR)
        screen.blit(
            title,
            title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 100)),
        )

        # Indica al jugador cómo reanudar usando el teclado.
        text = self.text_font.render(
            "Press esc to resume game",
            True,
            TITLE_TEXT_COLOR,
        )
        screen.blit(
            text,
            text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50)),
        )

        mouse_pos = pygame.mouse.get_pos()

        # Dibuja cada botón con colores que cambian al pasar el cursor.
        for button, label, _ in self.buttons:
            hovered = button.collidepoint(mouse_pos)

            fill_color = FILL_COLOR_HOVERED if hovered else FILL_COLOR
            border_color = BORDER_COLOR_HOVERED if hovered else BORDER_COLOR
            text_color = TEXT_COLOR_HOVERED if hovered else TEXT_COLOR

            # Dibuja la sombra del botón.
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
        Procesa los clics y las teclas de la escena.

        Args:
            event: Evento de Pygame que se va a procesar.

        Returns:
            "back" o "leave" si se selecciona uno de los botones;
            "resume" si se presiona Escape o Enter; de lo contrario, None.
        """
        # Comprueba si se hizo clic izquierdo sobre un botón.
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for button, _, action in self.buttons:
                if button.collidepoint(event.pos):
                    return action

        # Escape o Enter reanudan la partida.
        if event.type == pygame.KEYDOWN and (
            event.key == pygame.K_ESCAPE or event.key == pygame.K_RETURN
        ):
            return "resume"

        return None

    def update(self):
        """No realiza actualizaciones mientras el juego está en pausa."""
