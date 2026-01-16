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

SPRITES = {
    "MUR_FOND": pygame.Rect(0, 0, 16, 16),
    "GROS_DEMON": pygame.Rect(16, 368, 32, 32),
}