# constants.py
import pygame

# Résolution "Mode 1" Amstrad (plus de place pour le texte)
SCREEN_WIDTH = 320
SCREEN_HEIGHT = 240
CAPTION = "Z80-DUNGEON - CPC MODE 1"

COLOR_BLACK  = (0, 0, 0)
COLOR_WHITE  = (255, 255, 255)
COLOR_YELLOW = (255, 255, 0)
COLOR_CYAN   = (0, 255, 255)
COLOR_CPC_BLUE = (0, 0, 170)

# constants.py
UI_BUTTONS = {
    "KEY_H": {
        "idle":   (112, 32, 16, 16),  # (x, y, w, h) sur ta planche
        "active": (112, 144, 16, 16)
    },
    "KEY_Q": {
        "idle":   (0, 64, 16, 16),
        "active": (0, 176, 16, 16)
    }
}

SPRITE_THEMES = {
    "HEROS": {
        # Le Guerrier commence un peu plus haut pour inclure la plume (Y=108 était trop bas)
        "GUERRIER_IDLE": {"rect": (128, 76, 16, 20), "frames": 4},
        "GUERRIER_RUN":  {"rect": (192, 69, 16, 26), "frames": 4},
        "MAGICIEN_IDLE": {"rect": (128, 139, 16, 21), "frames": 4},
        "HEROS_IDLE":    {"rect": (128, 16, 16, 16), "frames": 4},
    },
    "ENNEMIS": {
        "GROS_DEMON":    {"rect": (16, 336, 32, 32), "frames": 4},
        # Le zombie et le squelette ont souvent besoin d'un Y ajusté de 2-4 pixels
        "PETIT_ZOMBIE":  {"rect": (368, 158, 16, 18), "frames": 4}, 
        "SQUELETTE":     {"rect": (368, 88, 16, 16), "frames": 4},
    },
    # constants.py - Mise à jour de la section DECORS pour Androx
    "DECORS": {
        # On commence après la légende (X=16, Y=16)
        "BRICK_GREY_1": {"sheet": "androx", "rect": (16, 16, 16, 16), "frames": 1},
        "BRICK_GREY_2": {"sheet": "androx", "rect": (32, 16, 16, 16), "frames": 1},
        
        # Juste en dessous (Ligne Y=32)
        "FLOOR_STONE":  {"sheet": "androx", "rect": (16, 32, 16, 16), "frames": 1},
        "FLOOR_WOOD":   {"sheet": "androx", "rect": (32, 32, 16, 16), "frames": 1},
        
        # Un mur un peu différent (Ligne Y=48)
        "WALL_DARK":    {"sheet": "androx", "rect": (16, 48, 16, 16), "frames": 1},

        "MUR_HAUT":      {"rect": (16, 0, 16, 16), "frames": 1},
        "MUR_MILIEU":    {"rect": (16, 16, 16, 16), "frames": 1},
        "SOL_PIERRE":    {"rect": (16, 64, 16, 16), "frames": 1},
        "PORTE_BOIS":    {"rect": (16, 144, 32, 32), "frames": 1},
    }
}