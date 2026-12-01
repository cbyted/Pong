import pygame
import random


"""
Class para la pelota
"""


class ball:
    def __init__(self, coord_x, coord_y, radio, speed, sprite, bounds):
        """
        bouds es una lista que contiene [up, bottom, left, right]
        """
        self.speed_x = speed
        self.speed_y = speed

        self.bounds = bounds
        self.pos = [coord_x, coord_y]
        self.radio = radio

        self.sprite = sprite

    def draw(self, screen, color=None):
        rect = self.sprite.get_rect(center=self.pos)
        screen.blit(self.sprite, rect)

    def get_rect(self):
        radius = self.radio // 2
        return pygame.Rect(
            self.pos[0] - radius,
            self.pos[1] - radius,
            self.radio,
            self.radio,
        )

    def bounce(self, sound):
        self.speed_x *= -1
        self.speed_y = random.randint(-8, 8)
        sound.play()

    def move(self):
        """
        Función para moder el jugador
        """
        self.pos[0] += self.speed_x
        self.pos[1] -= self.speed_y

        # Limite superior e inferior
        if (self.pos[1] < self.bounds[0]) or (self.pos[1] > self.bounds[1]):
            self.speed_y *= -1
