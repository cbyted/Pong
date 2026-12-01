import pygame
from settings import *
from core.scene_manager import SceneManager
from core.assets_manager import AssetsManager
from scenes.menu_scene import MenuScene
from scenes.game_scene import GameScene
from scenes.game_over_scene import GameOverScene
from scenes.help_scene import HelpScene
from scenes.pause_scene import PauseScene


class Game:
    """Coordina el ciclo principal, las escenas y los recursos del juego."""

    def __init__(self):
        """Inicializa la ventana, el reloj y los administradores del juego."""
        self.running = True
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.assets_manager = AssetsManager()
        self.scene_manager = None
        self.saved_game = None
        self.winner = None

    def run(self):
        """Inicia Pygame y ejecuta el ciclo principal hasta salir del juego."""
        pygame.init()
        pygame.display.set_caption(TITLE)

        # Crea y muestra el menú inicial, y reproduce el sonido de introducción.
        self.scene_manager = SceneManager(MenuScene(self.assets_manager))
        self.scene_manager.scene.draw(self.screen)
        self.assets_manager.get_sound("intro").play()

        while self.running:
            # Procesa los eventos de la ventana, como la solicitud de cierre.
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    break

            # Pausa brevemente después de que una escena indique que se anotó.
            if (
                hasattr(self.scene_manager.scene, "scored")
                and self.scene_manager.scene.scored
            ):
                self.scene_manager.scene.scored = False
                pygame.time.delay(1000)

            # La escena actual interpreta el evento y devuelve una acción.
            action = self.scene_manager.scene.handle_event(event)

            # Cambia de escena o controla el estado del juego según la acción.
            if action == "play":
                self.assets_manager.get_sound("background").play()
                self.scene_manager.change_scene(GameScene(self.assets_manager))
            elif action == "help":
                self.screen.fill((0, 0, 0))
                self.scene_manager.change_scene(HelpScene(self.assets_manager))
            elif action == "leave":
                self.running = False
                break
            elif action == "restart":
                self.assets_manager.get_sound("background").play()
                self.scene_manager.change_scene(GameScene(self.assets_manager))
            elif action == "back":
                self.screen.fill((0, 0, 0))
                self.scene_manager.change_scene(MenuScene(self.assets_manager))
            elif action == "pause":
                # Guarda la partida para poder volver a la misma escena.
                self.screen.fill((0, 0, 0))
                self.saved_game = self.scene_manager.scene
                self.scene_manager.change_scene(PauseScene(self.assets_manager))
                pygame.time.delay(250)
            elif action == "resume":
                # Restaura la partida guardada y libera la referencia temporal.
                self.scene_manager.change_scene(self.saved_game)
                self.saved_game = None
                pygame.time.delay(250)

            # Actualiza la escena y, si hay ganador, muestra la pantalla final.
            self.winner = self.scene_manager.scene.update()
            if self.winner is not None:
                game_scene = self.scene_manager.scene
                self.scene_manager.change_scene(
                    GameOverScene(
                        self.winner,
                        game_scene.player1_score,
                        game_scene.player2_score,
                        self.assets_manager,
                    )
                )
                self.assets_manager.get_sound("end").play()

            # Dibuja la escena actual y limita la velocidad de fotogramas.
            self.scene_manager.scene.draw(self.screen)
            pygame.display.flip()
            self.clock.tick(FPS)

        # Cierra los recursos de Pygame al terminar el ciclo.
        pygame.quit()
