import pygame
import random


class ball:
    """Representa la pelota y controla su movimiento y rebotes."""

    def __init__(self, coord_x, coord_y, radio, speed, sprite, bounds):
        """
        Inicializa la pelota.

        Args:
            coord_x: Coordenada horizontal inicial del centro.
            coord_y: Coordenada vertical inicial del centro.
            radio: Tamaño de la pelota en píxeles.
            speed: Velocidad inicial en los ejes horizontal y vertical.
            sprite: Imagen utilizada para dibujar la pelota.
            bounds: Límites verticales en una lista [arriba, abajo].
        """
        self.speed_x = speed
        self.speed_y = speed
        self.bounds = bounds
        self.pos = [coord_x, coord_y]
        self.radio = radio
        self.sprite = sprite

    def draw(self, screen, color=None):
        """Dibuja el sprite de la pelota centrado en su posición."""
        rect = self.sprite.get_rect(center=self.pos)
        screen.blit(self.sprite, rect)

    def get_rect(self):
        """Devuelve el rectángulo de colisión de la pelota."""
        radius = self.radio // 2
        return pygame.Rect(
            self.pos[0] - radius,
            self.pos[1] - radius,
            self.radio,
            self.radio,
        )

    def bounce(self, sound):
        """Invierte la dirección horizontal y asigna una dirección vertical aleatoria."""
        self.speed_x *= -1
        self.speed_y = random.randint(-8, 8)
        sound.play()

    def move(self):
        """Mueve la pelota y la hace rebotar en los límites verticales."""
        self.pos[0] += self.speed_x
        self.pos[1] -= self.speed_y

        # Invierte la dirección vertical si la pelota alcanza un borde.
        if self.pos[1] < self.bounds[0] or self.pos[1] > self.bounds[1]:
            self.speed_y *= -1
