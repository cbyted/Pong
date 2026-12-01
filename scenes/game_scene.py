import pygame
from entities.ball import ball
from entities.paddle import Paddle
from settings import (
    WIDTH,
    HEIGHT,
    PLAYER1_COORD_X,
    PLAYER1_COORD_Y,
    PLAYER2_COORD_X,
    PLAYER2_COORD_Y,
    PADDLE_WIDTH,
    PADDLE_HEIGHT,
    PADDLE_SPEED,
    BALL_SIZE,
    BALL_SPEED,
    BALL_COORD_X,
    BALL_COORD_Y,
    WHITE,
    GREEN,
    WINNING_SCORE,
)


class GameScene:
    """Gestiona la partida: jugadores, pelota, puntuación y dibujo."""

    def __init__(self, assets):
        """
        Inicializa los recursos y objetos de la partida.
        Args:
            assets: Administrador encargado de cargar imágenes, fuentes y sonidos.
        """
        self.assets = assets

        # Carga y ajusta las imágenes de fondo, paletas y pelota.
        self.background = self.assets.get_image(
            "background",
            width=WIDTH,
            height=HEIGHT,
        )
        self.player1_sprite = self.assets.get_image(
            "player1",
            width=PADDLE_WIDTH,
            height=PADDLE_HEIGHT,
        )
        self.player2_sprite = self.assets.get_image(
            "player2",
            width=PADDLE_WIDTH,
            height=PADDLE_HEIGHT,
        )
        self.ball_sprite = self.assets.get_image(
            "ball",
            width=BALL_SIZE,
            height=BALL_SIZE,
        )

        # Fuente usada para mostrar los puntajes.
        self.score_font = self.assets.get_font(60)

        # Límites verticales de movimiento para las paletas y la pelota.
        self.player_bounds = [0, HEIGHT - PADDLE_HEIGHT]
        self.ball_bounds = [BALL_SIZE // 2, HEIGHT - BALL_SIZE]

        # Crea las paletas con sus posiciones, dimensiones y velocidad.
        self.player1 = Paddle(
            PLAYER1_COORD_X,
            PLAYER1_COORD_Y,
            PADDLE_WIDTH,
            PADDLE_HEIGHT,
            PADDLE_SPEED,
            self.player1_sprite,
            self.player_bounds,
        )
        self.player2 = Paddle(
            PLAYER2_COORD_X,
            PLAYER2_COORD_Y,
            PADDLE_WIDTH,
            PADDLE_HEIGHT,
            PADDLE_SPEED,
            self.player2_sprite,
            self.player_bounds,
        )

        # Crea la pelota en su posición y con su velocidad iniciales.
        self.ball = ball(
            BALL_COORD_X,
            BALL_COORD_Y,
            BALL_SIZE,
            BALL_SPEED,
            self.ball_sprite,
            self.ball_bounds,
        )

        # Estado inicial de la puntuación y del indicador de punto anotado.
        self.scored = False
        self.player1_score = 0
        self.player2_score = 0

    def restore_players_pos(self):
        """Devuelve ambas paletas a sus posiciones iniciales."""
        self.player1.start_pos(PLAYER1_COORD_Y)
        self.player2.start_pos(PLAYER2_COORD_Y)

    def handle_event(self, event):
        """
        Procesa eventos de teclado de la escena.

        Args:
            event: Evento de Pygame que se va a revisar.

        Returns:
            "pause" si se presionó Escape; de lo contrario, None.
        """
        # Escape solicita al administrador cambiar a la escena de pausa.
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "pause"
        return None

    def update(self):
        """
        Actualiza el movimiento, las colisiones y la puntuación.

        Returns:
            El nombre del jugador ganador cuando alcanza el puntaje requerido;
            de lo contrario, None.
        """
        keys = pygame.key.get_pressed()

        # El jugador 1 se mueve con W y S.
        if keys[pygame.K_w]:
            self.player1.move("UP")
        if keys[pygame.K_s]:
            self.player1.move("DOWN")

        # El jugador 2 se mueve con las flechas arriba y abajo.
        if keys[pygame.K_UP]:
            self.player2.move("UP")
        if keys[pygame.K_DOWN]:
            self.player2.move("DOWN")

        # Actualiza la posición de la pelota.
        self.ball.move()

        # Si la pelota sale por la izquierda, anota el jugador 1.
        if self.ball.pos[0] < BALL_SIZE:
            self.ball.pos = [BALL_COORD_X, BALL_COORD_Y]
            self.ball.speed_x *= -1
            self.player1_score += 1
            self.scored = True
            self.restore_players_pos()
            self.assets.get_sound("points").play()

        # Si la pelota sale por la derecha, anota el jugador 2.
        if self.ball.pos[0] > WIDTH:
            self.ball.pos = [BALL_COORD_X, BALL_COORD_Y]
            self.ball.speed_x *= -1
            self.player2_score += 1
            self.scored = True
            self.restore_players_pos()
            self.assets.get_sound("points").play()

        # Comprueba si alguno de los jugadores alcanzó el puntaje ganador.
        if self.player1_score >= WINNING_SCORE:
            return "Player 1"
        if self.player2_score >= WINNING_SCORE:
            return "Player 2"

        # Comprueba las colisiones entre la pelota y las paletas.
        if self.player1.get_rect().colliderect(self.ball.get_rect()):
            self.ball.bounce(self.assets.get_sound("bounce"))

        if self.player2.get_rect().colliderect(self.ball.get_rect()):
            self.ball.bounce(self.assets.get_sound("bounce"))

        return None

    def draw_score(self, screen):
        """Dibuja el puntaje de ambos jugadores en la pantalla."""
        player1_score_text = self.score_font.render(
            str(self.player1_score), True, WHITE
        )
        player2_score_text = self.score_font.render(
            str(self.player2_score), True, WHITE
        )

        # Coloca los puntajes a ambos lados del centro de la pantalla.
        screen.blit(
            player1_score_text,
            player1_score_text.get_rect(center=(WIDTH // 2 + 100, 50)),
        )
        screen.blit(
            player2_score_text,
            player2_score_text.get_rect(center=(WIDTH // 2 - 100, 50)),
        )

    def draw(self, screen):
        """Dibuja el fondo, las paletas, la pelota y el puntaje."""
        screen.blit(self.background, (0, 0))
        self.player1.draw(screen, WHITE)
        self.player2.draw(screen, WHITE)
        self.ball.draw(screen, GREEN)
        self.draw_score(screen)
