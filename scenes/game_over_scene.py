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
    GAME_OVER_COLOR,
    WINNER_COLOR,
    SCORE_TEXT_COLOR,
)


class GameOverScene:
    """Muestra el resultado de la partida y ofrece reiniciarla o volver al menú."""

    def __init__(self, winner, player1_score, player2_score, assets):
        """
        Inicializa la pantalla final con el resultado y los recursos necesarios.

        Args:
            winner: Nombre del jugador ganador.
            player1_score: Puntaje final del jugador 1.
            player2_score: Puntaje final del jugador 2.
            assets: Administrador de recursos del juego.
        """
        self.assets = assets
        self.background = self.assets.get_image("game_over", WIDTH, HEIGHT)

        self.title_font = self.assets.get_font(64)
        self.text_font = self.assets.get_font(28)

        # Guarda los datos finales de la partida para mostrarlos en pantalla.
        self.winner = winner
        self.player1_score = player1_score
        self.player2_score = player2_score

        # Crea los botones para reiniciar o regresar al menú.
        self.restart_btn = pygame.Rect(0, 0, BUTTON_WIDTH, BUTTON_HEIGHT)
        self.back_btn = pygame.Rect(0, 0, BUTTON_WIDTH, BUTTON_HEIGHT)

        # Asocia cada botón con su etiqueta y la acción correspondiente.
        self.buttons = [
            (self.back_btn, "BACK", "back"),
            (self.restart_btn, "RESTART", "restart"),
        ]

        # Coloca los botones en la parte inferior de la pantalla.
        self.restart_btn.center = (WIDTH // 2, HEIGHT // 2 + 100)
        self.back_btn.center = (WIDTH // 2, HEIGHT // 2 + 200)

    def update(self):
        """No realiza actualizaciones; mantiene la interfaz común de las escenas."""

    def draw(self, screen):
        """Dibuja el resultado, el puntaje final y los botones."""
        screen.blit(self.background, (0, 0))

        # Dibuja el título de la pantalla final.
        title = self.title_font.render("GAME OVER", True, GAME_OVER_COLOR)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 4)))

        # Muestra el ganador.
        winner_text = self.text_font.render(
            f"{self.winner} WINS!",
            True,
            WINNER_COLOR,
        )
        screen.blit(
            winner_text,
            winner_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 35)),
        )

        # Muestra el puntaje final de ambos jugadores.
        score_text = self.text_font.render(
            f"{self.player1_score}  -  {self.player2_score}",
            True,
            SCORE_TEXT_COLOR,
        )
        screen.blit(
            score_text,
            score_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 15)),
        )

        mouse_pos = pygame.mouse.get_pos()

        # Dibuja cada botón y cambia sus colores cuando el cursor está encima.
        for button, label, _ in self.buttons:
            hovered = button.collidepoint(mouse_pos)

            fill_color = FILL_COLOR_HOVERED if hovered else FILL_COLOR
            border_color = BORDER_COLOR_HOVERED if hovered else BORDER_COLOR
            text_color = TEXT_COLOR_HOVERED if hovered else TEXT_COLOR

            # Dibuja la sombra del botón.
            shadow = button.move(0, 5)
            pygame.draw.rect(screen, (5, 7, 16), shadow)

            # Dibuja el borde y el área interior del botón.
            pygame.draw.rect(screen, border_color, button)
            inner_rect = button.inflate(-6, -6)
            pygame.draw.rect(screen, fill_color, inner_rect)

            # Centra el texto dentro del botón.
            text = self.text_font.render(label, True, text_color)
            screen.blit(text, text.get_rect(center=button.center))

    def handle_event(self, event):
        """
        Procesa clics y teclas para elegir la siguiente acción.

        Args:
            event: Evento de Pygame que se va a procesar.

        Returns:
            "back" o "restart" según el botón seleccionado; también devuelve
            "restart" con Enter y "back" con Escape. En los demás casos, None.
        """
        # Comprueba si se hizo clic izquierdo sobre alguno de los botones.
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for button, _, action in self.buttons:
                if button.collidepoint(event.pos):
                    return action

        # Enter reinicia la partida y Escape vuelve al menú.
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            return "restart"
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "back"

        return None
