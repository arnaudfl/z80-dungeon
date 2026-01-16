# boot.py
import pygame
import constants

class BootScene:
    def __init__(self):
        self.frame_count = 0
        self.is_finished = False
        self.typed_command = ""
        self.command = 'RUN "DUNGEON"'
        # Taille 12 est le sweet spot pour le 320x240
        self.font = pygame.font.SysFont("monospace", 12, bold=True)

    def update(self):
        self.frame_count += 1
        if 60 <= self.frame_count < 150:
            idx = int(((self.frame_count - 60) / 90) * len(self.command))
            self.typed_command = self.command[:idx]
        if self.frame_count > 250:
            self.is_finished = True

    def draw(self, surface):
        surface.fill(constants.COLOR_CPC_BLUE)
        
        # On calcule le centre de l'écran dynamiquement
        center_x = surface.get_width() // 2
        
        y = 40
        header = [
            "Amstrad 64K Microcomputer (v1)",
            "(c)1984 Amstrad Consumer Electronics"
        ]
        
        for line in header:
            # False pour garder les pixels nets (pas de flou)
            img = self.font.render(line, False, constants.COLOR_YELLOW)
            # Centrage horizontal parfait
            surface.blit(img, (center_x - img.get_width() // 2, y))
            y += 20

        # Ligne Ready
        ready_full = "Ready " + self.typed_command
        cmd_surf = self.font.render(ready_full, False, constants.COLOR_YELLOW)
        # On l'aligne un peu plus à gauche pour faire "terminal"
        surface.blit(cmd_surf, (30, 110))
        
        # Curseur clignotant calé sur le texte
        if (self.frame_count // 15) % 2 == 0:
            cursor_x = 30 + cmd_surf.get_width() + 4
            pygame.draw.rect(surface, constants.COLOR_YELLOW, (cursor_x, 110, 8, 12))