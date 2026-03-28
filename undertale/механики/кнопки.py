import pygame
import os

IMG_DIR = r"C:\Users\user\PycharmProjects\undertale\основа\картинки"

menu_open = False

# Загрузка фото
def load_inventory(screen):
    global мама_img, папа_img
    try:
        мама_img = pygame.image.load(os.path.join(IMG_DIR, "мама.png")).convert_alpha()
    except:
        мама_img = None
    try:
        папа_img = pygame.image.load(os.path.join(IMG_DIR, "папа.png")).convert_alpha()
    except:
        папа_img = None

мама_img = None
папа_img = None

def handle(event, screen):
    global menu_open

    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_f:
            menu_open = not menu_open
            if menu_open:
                load_inventory(screen)

        if event.key == pygame.K_ESCAPE and menu_open:
            menu_open = False

        if event.key == pygame.K_r:
            print("R — бой или диалог")

def draw(screen):
    if not menu_open:
        return

    SW, SH = screen.get_size()
    font_title = pygame.font.SysFont(None, 48)
    font_label = pygame.font.SysFont(None, 28)

    # Фон окна
    win_w, win_h = 500, 400
    wx = SW // 2 - win_w // 2
    wy = SH // 2 - win_h // 2

    pygame.draw.rect(screen, (20, 20, 30), (wx, wy, win_w, win_h), border_radius=12)
    pygame.draw.rect(screen, (120, 120, 180), (wx, wy, win_w, win_h), 2, border_radius=12)

    # Заголовок
    title = font_title.render("Инвентарь", True, (255, 255, 255))
    screen.blit(title, (wx + win_w // 2 - title.get_width() // 2, wy + 15))

    # Линия под заголовком
    pygame.draw.line(screen, (120, 120, 180), (wx + 10, wy + 65), (wx + win_w - 10, wy + 65), 1)

    # Фото мама
    photo_w, photo_h = 160, 160
    mx = wx + 60
    my = wy + 90

    if мама_img:
        scaled = pygame.transform.scale(мама_img, (photo_w, photo_h))
        screen.blit(scaled, (mx, my))
    else:
        pygame.draw.rect(screen, (60, 60, 80), (mx, my, photo_w, photo_h), border_radius=6)
        no_img = font_label.render("нет фото", True, (150, 150, 150))
        screen.blit(no_img, (mx + photo_w//2 - no_img.get_width()//2, my + photo_h//2))

    label_м = font_label.render("фото Мами", True, (200, 200, 255))
    screen.blit(label_м, (mx + photo_w//2 - label_м.get_width()//2, my + photo_h + 8))

    # Фото папа
    px = wx + win_w - 60 - photo_w
    py = wy + 90

    if папа_img:
        scaled = pygame.transform.scale(папа_img, (photo_w, photo_h))
        screen.blit(scaled, (px, py))
    else:
        pygame.draw.rect(screen, (60, 60, 80), (px, py, photo_w, photo_h), border_radius=6)
        no_img = font_label.render("нет фото", True, (150, 150, 150))
        screen.blit(no_img, (px + photo_w//2 - no_img.get_width()//2, py + photo_h//2))

    label_п = font_label.render("фото Папи", True, (200, 200, 255))
    screen.blit(label_п, (px + photo_w//2 - label_п.get_width()//2, py + photo_h + 8))

    # Подсказка закрыть
    hint = font_label.render("ESC — закрыть", True, (120, 120, 140))
    screen.blit(hint, (wx + win_w//2 - hint.get_width()//2, wy + win_h - 35))