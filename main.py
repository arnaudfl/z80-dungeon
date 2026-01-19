import pygame
import constants
from boot import BootScene
from title import TitleScene

class App:
    def __init__(self):
        pygame.init()
        # Fenêtre x4 pour le look rétro (640x480)
        self.screen = pygame.display.set_mode((constants.SCREEN_WIDTH * 2, constants.SCREEN_HEIGHT * 2))
        self.display = pygame.Surface((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        pygame.display.set_caption(constants.CAPTION)
        self.clock = pygame.time.Clock()
        self.running = True

        # Chargement propre des PNG
        self.assets = {
            "dungeon": pygame.image.load("assets/0x72_DungeonTilesetII_v1.7/0x72_DungeonTilesetII_v1.7.png").convert_alpha(),
            "textures": pygame.image.load("assets/Textures16x16ByAndrox/ALL_content.png").convert_alpha()
        }

        # ON FORCE LE DÉPART SUR LE BOOT
        self.current_scene = BootScene()

    def run(self):
        while self.running:
            # 1. Gestion du temps (Delta Time)
            dt = self.clock.tick(60)
            
            # 2. Gestion des événements (indispensable pour que la fenêtre réponde)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            # 3. MISE À JOUR (Une seule fois, avec dt)
            self.current_scene.update(dt)
            
            # 4. TRANSITION DE SCÈNE
            if self.current_scene.is_finished:
                if isinstance(self.current_scene, BootScene):
                    self.current_scene = TitleScene(self.assets)
                else:
                    # Plus tard, ici on lancera la GameScene
                    self.running = False

            # 5. DESSIN
            self.current_scene.draw(self.display)

            # Scaling pixel-art pour l'écran
            scaled_win = pygame.transform.scale(self.display, self.screen.get_size())
            self.screen.blit(scaled_win, (0, 0))
            pygame.display.flip()

if __name__ == "__main__":
    App().run()