import pygame
from pathlib import Path
from PIL import Image


class AssetsManager:
    def __init__(self):
        pygame.mixer.init()
        self.assets_path = Path(__file__).resolve().parents[1] / "assets"

        # Rutas a cada tipo de asset
        self.images = self.assets_path / "images"
        self.fonts = self.assets_path / "fonts"
        self.sounds = self.assets_path / "sounds"

    def get_font(self, size):
        return pygame.font.Font(str(self.fonts / "pixel_font.ttf"), size)

    def get_sound(self, type=None):
        if type == "intro":
            return pygame.mixer.Sound(str(self.sounds / "Intro.wav"))
        elif type == "background":
            return pygame.mixer.Sound(str(self.sounds / "background.mp3"))
        elif type == "points":
            return pygame.mixer.Sound(str(self.sounds / "points.wav"))
        elif type == "bounce":
            return pygame.mixer.Sound(str(self.sounds / "pong.wav"))
        elif type == "end":
            return pygame.mixer.Sound(str(self.sounds / "game_over.wav"))
        else:
            return None

    def open_image(self, path, width, height):
        pil_image = Image.open(path).convert("RGBA")
        image = pygame.image.fromstring(pil_image.tobytes(), pil_image.size, "RGBA")
        return pygame.transform.smoothscale(image, (width, height)).convert_alpha()

    def get_image(self, type=None, width=None, height=None):
        if type == "player1":
            return self.open_image(self.images / "paddle_player1.png", width, height)
        elif type == "player2":
            return self.open_image(self.images / "paddle_player2.png", width, height)
        elif type == "ball":
            return self.open_image(self.images / "ball.png", width, height)
        elif type == "background":
            return self.open_image(self.images / "background.png", width, height)
        elif type == "menu":
            return self.open_image(self.images / "menu_bg.png", width, height)
        elif type == "game_over":
            return self.open_image(self.images / "game_over_bg.png", width, height)
        elif type == "help":
            return self.open_image(self.images / "help_bg.png", width, height)
        elif type == "pause":
            return self.open_image(self.images / "pause_bg.png", width, height)
        else:
            return None
