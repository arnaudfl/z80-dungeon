# title.py
import pygame
import constants

class TitleScene:
    def __init__(self, assets):
        self.assets = assets
        self.is_finished = False
        # Récupération des sprites
        self.wall = self.assets["textures"].subsurface(constants.SPRITES["MUR_FOND"])
        self.monster = self.assets["dungeon"].subsurface(constants.SPRITES["GROS_DEMON"])
        self.font = pygame.font.SysFont("monospace", 12, bold=True)

    def update(self):
        if pygame.key.get_pressed()[pygame.K_RETURN]:
            self.is_finished = True

    def draw(self, surface):
        # 1. Fond Mur de briques
        for x in range(0, constants.SCREEN_WIDTH, 16):
            for y in range(0, constants.SCREEN_HEIGHT, 16):
                surface.blit(self.wall, (x, y))

        # 2. Rectangle central noir pour la lisibilité (comme sur ton image_c60a6f.png)
        # On laisse une bordure de briques de 16 pixels
        inner_rect = pygame.Rect(16, 16, constants.SCREEN_WIDTH - 32, constants.SCREEN_HEIGHT - 32)
        pygame.draw.rect(surface, (0, 0, 0), inner_rect)

        # 3. Le Monstre (bien net au milieu)
        surface.blit(self.monster, (constants.SCREEN_WIDTH//2 - 16, 65))
        
        # 4. Le Titre (SANS anti-aliasing pour la netteté)
        title_surf = self.font.render("Z80 - DUNGEON", False, constants.COLOR_YELLOW)
        surface.blit(title_surf, (constants.SCREEN_WIDTH//2 - title_surf.get_width()//2, 35))

        # 5. Press Start (clignotant)
        if (pygame.time.get_ticks() // 500) % 2 == 0:
            start_surf = self.font.render("PRESS START", False, (255, 255, 255))
            surface.blit(start_surf, (constants.SCREEN_WIDTH//2 - start_surf.get_width()//2, 100))