import pygame
import json
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from механики import ходьба

# Загружаем настройки экрана из JSON
config_path = os.path.join(os.path.dirname(__file__), "экран.json")
with open(config_path, encoding="utf-8") as f:
    config = json.load(f)

pygame.init()
screen = pygame.display.set_mode((config["width"], config["height"]))
pygame.display.set_caption(config["title"])
clock = pygame.time.Clock()

ходьба.run(screen, clock, config)

pygame.quit()