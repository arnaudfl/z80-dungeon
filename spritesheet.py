import pygame

class SpriteSheet:
    def __init__(self, filename):
        self.sheet = pygame.image.load(filename).convert_alpha()

    def get_image(self, x, y, width, height):
        """Extrait un seul rectangle de la planche."""
        rect = pygame.Rect(x, y, width, height)
        image = pygame.Surface(rect.size, pygame.SRCALPHA)
        image.blit(self.sheet, (0, 0), rect)
        return image

    def get_animation(self, rect_data, frames):
        """Extrait une liste de surfaces pour une animation."""
        x, y, w, h = rect_data
        images = []
        for i in range(frames):
            images.append(self.get_image(x + (i * w), y, w, h))
        return images