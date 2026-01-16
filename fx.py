import pygame

def draw_text_aligned(surface, text, font, color, pos, anchor="topleft"):
    """
    Affiche un texte avec un alignement type CSS.
    anchor peut être: "topleft", "topright", "midbottom", etc.
    """
    text_surf = font.render(text, False, color)
    text_rect = text_surf.get_rect()
    
    # On définit la position selon l'ancre demandée (comme en CSS !)
    if anchor == "topleft":
        text_rect.topleft = pos
    elif anchor == "topright":
        text_rect.topright = pos
    elif anchor == "midtop":
        text_rect.midtop = pos
    elif anchor == "center":
        text_rect.center = pos

    # Rendu de l'ombre (fx retro) décalée par rapport au rect
    shadow = font.render(text, False, (0, 0, 0))
    surface.blit(shadow, (text_rect.x + 2, text_rect.y + 2))
    
    # Rendu du texte final
    surface.blit(text_surf, text_rect)

def draw_text_retro(surface, text, font, color, pos):
    """Affiche un texte avec une petite ombre portée pour le look 8-bit."""
    # 1. L'ombre (décalée de 2px en bas à droite)
    shadow = font.render(text, False, (0, 0, 0))
    surface.blit(shadow, (pos[0] + 2, pos[1] + 2))
    
    # 2. Le texte principal
    text_surf = font.render(text, False, color)
    surface.blit(text_surf, pos)

def apply_paper_flip(sprite, progress):
    """
    Retourne une surface transformée.
    progress: de -1.0 (gauche) à 1.0 (droite)
    """
    original_w, h = sprite.get_size()
    # Calcul de la largeur compressée (minimum 1 pixel pour éviter les erreurs)
    target_w = max(1, int(original_w * abs(progress)))
    
    # Redimensionnement horizontal uniquement
    scaled = pygame.transform.scale(sprite, (target_w, h))
    
    # Miroir si le progress est négatif
    if progress < 0:
        scaled = pygame.transform.flip(scaled, True, False)
        
    return scaled