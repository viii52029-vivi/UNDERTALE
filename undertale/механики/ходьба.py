import pygame
import math
import json

from механики import кнопки
from механики import нпс as npc_mod
from механики import бой

DOWN, UP, LEFT, RIGHT = 0, 1, 2, 3

MAPS_DIR = r"C:\Users\user\PycharmProjects\undertale\карты"
IMG_DIR  = r"C:\Users\user\PycharmProjects\undertale\основа\картинки"

def load_map(name):
    path = MAPS_DIR + f"\\{name}.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    tile_size = data["tile_size"]
    walls = []
    portals = []
    for row_i, line in enumerate(data["tiles"]):
        for col_i, char in enumerate(line):
            if char == "#":
                rect = pygame.Rect(col_i * tile_size, row_i * tile_size, tile_size, tile_size)
                walls.append(rect)
    map_w = max(len(line) for line in data["tiles"]) * tile_size
    map_h = len(data["tiles"]) * tile_size
    for p in data.get("portals", []):
        rect = pygame.Rect(p["tile_x"] * tile_size, p["tile_y"] * tile_size, tile_size, tile_size)
        portals.append({"rect": rect, "to_map": p["to_map"], "spawn_x": p["spawn_x"], "spawn_y": p["spawn_y"]})
    return walls, portals, tile_size, map_w, map_h, data

def draw_map(screen, walls, portals, tile_size, cam_x, cam_y):
    for wall in walls:
        pygame.draw.rect(screen, (80, 80, 100), wall.move(-cam_x, -cam_y))
    for p in portals:
        pygame.draw.rect(screen, (80, 180, 255), p["rect"].move(-cam_x, -cam_y))

def load_sprite(path, scale):
    img = pygame.image.load(path).convert_alpha()
    w, h = img.get_size()
    return pygame.transform.scale(img, (w * scale, h * scale))

def run(screen, clock, config):
    SPEED = 180
    SCALE = 4
    ANIM_SPEED = 0.15
    BG_COLOR = tuple(config["background_color"])
    FPS = config["fps"]
    SW = config["width"]
    SH = config["height"]

    current_map = "старт"
    walls, portals, tile_size, map_w, map_h, map_data = load_map(current_map)
    npcs = npc_mod.load_npcs(map_data, tile_size)

    frames = {
        DOWN:  [load_sprite(IMG_DIR + r"\перс_вниз_1.png",  SCALE),
                load_sprite(IMG_DIR + r"\перс_вниз_2.png",  SCALE),
                load_sprite(IMG_DIR + r"\перс_вниз_3.png",  SCALE)],
        UP:    [load_sprite(IMG_DIR + r"\перс_вверх_1.png", SCALE),
                load_sprite(IMG_DIR + r"\перс_вверх_2.png", SCALE),
                load_sprite(IMG_DIR + r"\перс_вверх_3.png", SCALE)],
        LEFT:  [load_sprite(IMG_DIR + r"\перс_влево_1.png", SCALE),
                load_sprite(IMG_DIR + r"\перс_влево_2.png", SCALE),
                load_sprite(IMG_DIR + r"\перс_влево_3.png", SCALE)],
        RIGHT: [load_sprite(IMG_DIR + r"\перс_вправо_1.png", SCALE),
                load_sprite(IMG_DIR + r"\перс_вправо_2.png", SCALE),
                load_sprite(IMG_DIR + r"\перс_вправо_3.png", SCALE)],
    }

    PW = frames[DOWN][0].get_width()
    PH = frames[DOWN][0].get_height()

    # Цветы для карты старт
    flowers_img = pygame.image.load(IMG_DIR + r"\цветы.png").convert_alpha()
    flowers_x = int(map_w / 7.0) - flowers_img.get_width() // 2
    flowers_y = int(map_h / 2.0) - flowers_img.get_height() // 2

    # Поляна для карты флауер — загружаем ОДИН РАЗ
    poliana_raw = pygame.image.load(IMG_DIR + r"\поляна.png").convert_alpha()
    pw, ph = poliana_raw.get_size()
    poliana_img = pygame.transform.scale(poliana_raw, (pw * 4, ph * 4))

    # Подсказки управления
    hint_f    = pygame.image.load(IMG_DIR + r"\F.png").convert_alpha()
    hint_r    = pygame.image.load(IMG_DIR + r"\R.png").convert_alpha()
    hint_wasd = pygame.image.load(IMG_DIR + r"\WASD.png").convert_alpha()
    HINT_SCALE = 2
    hint_f    = pygame.transform.scale(hint_f,    (hint_f.get_width()*HINT_SCALE,    hint_f.get_height()*HINT_SCALE))
    hint_r    = pygame.transform.scale(hint_r,    (hint_r.get_width()*HINT_SCALE,    hint_r.get_height()*HINT_SCALE))
    hint_wasd = pygame.transform.scale(hint_wasd, (hint_wasd.get_width()*HINT_SCALE, hint_wasd.get_height()*HINT_SCALE))

    player_x = map_w / 7.0
    player_y = map_h / 2.0
    direction = DOWN
    anim_frame = 0
    anim_timer = 0.0

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                for npc in npcs:
                    if npc.is_near(player_x, player_y):
                        if npc.battle:
                            result = бой.run_battle(screen, clock, npc)
                            print("Результат боя:", result)
            кнопки.handle(event, screen)

        keys = pygame.key.get_pressed()
        dx, dy = 0, 0
        moving = False

        if keys[pygame.K_w] or keys[pygame.K_UP]:    dy -= 1; direction = UP;    moving = True
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:  dy += 1; direction = DOWN;  moving = True
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:  dx -= 1; direction = LEFT;  moving = True
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]: dx += 1; direction = RIGHT; moving = True

        length = math.hypot(dx, dy)
        if length > 0:
            dx /= length
            dy /= length

        if moving:
            anim_timer += dt
            if anim_timer >= ANIM_SPEED:
                anim_timer = 0
                anim_frame = (anim_frame % 2) + 1
        else:
            anim_frame = 0

        half_w = PW // 2
        half_h = PH // 2

        new_x = player_x + dx * SPEED * dt
        rect_x = pygame.Rect(new_x - half_w + 2, player_y - half_h + PH - 6, PW - 4, 6)
        if not any(rect_x.colliderect(w) for w in walls):
            player_x = new_x

        new_y = player_y + dy * SPEED * dt
        rect_y = pygame.Rect(player_x - half_w + 2, new_y - half_h + PH - 6, PW - 4, 6)
        if not any(rect_y.colliderect(w) for w in walls):
            player_y = new_y

        player_x = max(half_w, min(map_w - half_w, player_x))
        player_y = max(half_h, min(map_h - half_h, player_y))

        # Проверка порталов
        player_feet = pygame.Rect(int(player_x) - half_w + 2, int(player_y) - half_h + PH - 6, PW - 4, 6)
        for portal in portals:
            if player_feet.colliderect(portal["rect"]):
                current_map = portal["to_map"]
                walls, portals, tile_size, map_w, map_h, map_data = load_map(current_map)
                npcs = npc_mod.load_npcs(map_data, tile_size)
                player_x = portal["spawn_x"] * tile_size + tile_size / 2
                player_y = portal["spawn_y"] * tile_size + tile_size / 2
                flowers_x = int(map_w / 7.0) - flowers_img.get_width() // 2
                flowers_y = int(map_h / 2.0) - flowers_img.get_height() // 2
                break

        cam_x = max(0, min(map_w - SW, int(player_x - SW / 2)))
        cam_y = max(0, min(map_h - SH, int(player_y - SH / 2)))

        # Отрисовка
        screen.fill(BG_COLOR)

        # Цветы только на карте старт
        if current_map == "старт":
            screen.blit(flowers_img, (flowers_x - cam_x, flowers_y - cam_y))

        # Поляна только на карте флауер
        if current_map == "флауер":
            poliana_x = map_w // 2 - poliana_img.get_width() // 2
            poliana_y = map_h // 2 - poliana_img.get_height() // 2
            screen.blit(poliana_img, (poliana_x - cam_x, poliana_y - cam_y))

        draw_map(screen, walls, portals, tile_size, cam_x, cam_y)

        draw_x = int(player_x) - cam_x - half_w
        draw_y = int(player_y) - cam_y - half_h
        screen.blit(frames[direction][anim_frame], (draw_x, draw_y))

        for npc in npcs:
            npc.draw(screen, cam_x, cam_y)

        кнопки.draw(screen)

        # Подсказки в левом верхнем углу
        screen.blit(hint_f,    (10, 10))
        screen.blit(hint_r,    (10, 10 + hint_f.get_height() + 3))
        screen.blit(hint_wasd, (10, 10 + hint_f.get_height() + 3 + hint_r.get_height() + 3))

        pygame.display.flip()