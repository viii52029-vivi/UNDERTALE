import pygame
import os

IMG_DIR = r"C:\Users\user\PycharmProjects\undertale\основа\картинки"
INTERACT_DIST = 80  # пикселей

class NPC:
    def __init__(self, data, tile_size):
        self.id = data["id"]
        self.x = data["tile_x"] * tile_size + tile_size // 2
        self.y = data["tile_y"] * tile_size + tile_size // 2
        self.dialog = data.get("dialog", "...")
        self.battle = data.get("battle", False)

        img = pygame.image.load(os.path.join(IMG_DIR, data["sprite"])).convert_alpha()
        w, h = img.get_size()
        # Масштабируем до 64px высоты
        scale = 64 / h
        self.img = pygame.transform.scale(img, (int(w * scale), 64))
        self.w = self.img.get_width()
        self.h = self.img.get_height()

    def draw(self, screen, cam_x, cam_y):
        screen.blit(self.img, (self.x - self.w // 2 - cam_x, self.y - self.h // 2 - cam_y))

    def is_near(self, player_x, player_y):
        dist = ((self.x - player_x) ** 2 + (self.y - player_y) ** 2) ** 0.5
        return dist < INTERACT_DIST

def load_npcs(map_data, tile_size):
    npcs = []
    for n in map_data.get("npcs", []):
        npcs.append(NPC(n, tile_size))
    return npcs