import pygame


class Paddle:
    """Representa una paleta y controla su movimiento vertical."""

    def __init__(self, coord_x, coord_y, width, height, speed, sprite, bounds):
        """
        Inicializa la paleta.

        Args:
            coord_x: Coordenada horizontal de la paleta.
            coord_y: Coordenada vertical inicial de la paleta.
            width: Ancho de la paleta.
            height: Alto de la paleta.
            speed: Distancia que se mueve en cada actualización.
            sprite: Imagen utilizada para dibujar la paleta.
            bounds: Límites verticales en una lista [arriba, abajo].
        """
        self.speed = speed
        self.bounds = bounds
        self.pos = coord_y
        self.coord_x = coord_x
        self.coord_y = coord_y
        self.width = width
        self.height = height
        self.sprite = sprite

    def draw(self, screen, color=None):
        """Dibuja el sprite de la paleta en su posición actual."""
        rect = self.sprite.get_rect(topleft=(self.coord_x, self.pos))
        screen.blit(self.sprite, rect)

    def get_rect(self):
        """Devuelve el rectángulo de colisión de la paleta."""
        return pygame.Rect(self.coord_x, self.pos, self.width, self.height)

    def start_pos(self, coord_y):
        """Establece la posición vertical de la paleta."""
        self.pos = coord_y

    def move(self, key):
        """
        Mueve la paleta hacia arriba o abajo, respetando sus límites.
        Args:
            key: Dirección del movimiento: "UP" o "DOWN".
        """
        if key == "UP":
            if self.pos - self.speed > self.bounds[0]:
                self.pos -= self.speed
            else:
                self.pos = 0

        if key == "DOWN":
            if self.pos + self.speed < self.bounds[1]:
                self.pos += self.speed
            else:
                self.pos = self.bounds[1]
