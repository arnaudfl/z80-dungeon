import pygame
import constants
import fx
import math
import sys

class TitleScene:
    def __init__(self, assets):
        self.assets = assets
        self.is_finished = False
        
        # Récupération de la texture mur pour le fond défilant
        # On utilise MUR_MILIEU comme suggéré
        self.wall_tex = self.assets["textures"].subsurface(constants.SPRITE_THEMES["DECORS"]["MUR_MILIEU"]["rect"])
        
        # Polices
        self.font_logo = pygame.font.Font("assets/fonts/MoriaCitadel.ttf", 24)
        self.font_menu = pygame.font.Font("assets/fonts/PressStart2P.ttf", 8)
        
        # Animation & Menu
        self.timer = 0
        self.bg_scroll_x = 0
        self.bg_scroll_y = 0
        self.options = ["COMMENCER", "QUITTER"]
        self.selected_index = 0

    def update(self, dt):
        self.timer += dt
        
        # Animation du fond : défilement lent en diagonale
        # On utilise dt pour que ce soit fluide quelle que soit la vitesse du PC
        self.bg_scroll_x = (self.bg_scroll_x + 0.05 * dt) % 16
        self.bg_scroll_y = (self.bg_scroll_y + 0.05 * dt) % 16
        
        # Gestion des entrées
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.selected_index = (self.selected_index - 1) % len(self.options)
                elif event.key == pygame.K_DOWN:
                    self.selected_index = (self.selected_index + 1) % len(self.options)
                elif event.key == pygame.K_RETURN:
                    if self.selected_index == 0:
                        self.is_finished = True
                    else:
                        pygame.quit()
                        sys.exit()
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

    def draw(self, surface):
        # 1. FOND DE BRIQUES DÉFILANT (Diagonale)
        # On dessine un peu plus large (-16 à +16) pour éviter les trous pendant le scroll
        for x in range(-16, constants.SCREEN_WIDTH + 16, 16):
            for y in range(-16, constants.SCREEN_HEIGHT + 16, 16):
                surface.blit(self.wall_tex, (x + self.bg_scroll_x, y + self.bg_scroll_y))

        # Voile noir pour assombrir le fond (effet opacité)
        overlay = pygame.Surface((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        overlay.set_alpha(180) # Plus ou moins sombre selon tes goûts
        overlay.fill((0, 0, 0))
        surface.blit(overlay, (0, 0))

        # --- LOGO STYLE DUNGEON 3D ---
        offset_y = math.sin(self.timer * 0.005) * 8
        logo_x = constants.SCREEN_WIDTH // 2
        logo_y = 60 + offset_y

        # 1. L'EFFET D'EXTRUSION (3D)
        # On dessine le texte plusieurs fois en noir en le décalant 
        # pour créer une épaisseur de "pierre"
        thickness = 3
        for i in range(thickness, 0, -1):
            shadow_surf = self.font_logo.render("Z80-DUNGEON", False, (30, 20, 10)) # Brun très sombre
            surface.blit(shadow_surf, shadow_surf.get_rect(center=(logo_x + i, logo_y + i)))

        # 2. LE TEXTE DE FACE (Or avec pulsation)
        pulse = (math.sin(self.timer * 0.01) + 1) / 2
        color_main = (210 + (45 * pulse), 170 + (30 * pulse), 60)
        
        logo_surf = self.font_logo.render("Z80-DUNGEON", False, color_main)
        logo_rect = logo_surf.get_rect(center=(logo_x, logo_y))
        surface.blit(logo_surf, logo_rect)

        # 3. MENU INTERACTIF
        for i, opt in enumerate(self.options):
            is_sel = (i == self.selected_index)
            color = constants.COLOR_WHITE if is_sel else (100, 100, 100)
            text = f"> {opt} <" if is_sel else opt
            
            y_pos = 160 + (i * 25)
            fx.draw_text_aligned(surface, text, self.font_menu, color, 
                                 (constants.SCREEN_WIDTH // 2, y_pos), anchor="center")