import pygame

def run_battle(screen, clock, npc):
    font_big  = pygame.font.SysFont(None, 52)
    font_med  = pygame.font.SysFont(None, 36)
    font_small= pygame.font.SysFont(None, 28)

    SW, SH = screen.get_size()
    player_hp = 20
    npc_hp    = 10
    turn = "player"  # player / npc
    message = f"{npc.id.upper()} появился!"
    actions = ["⚔ Атака", "🏃 Убежать"]
    selected = 0
    result = None
    timer = 0.0

    running = True
    while running:
        dt = clock.tick(60) / 1000.0
        timer += dt

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "escape"

                if turn == "player" and result is None:
                    if event.key in (pygame.K_LEFT, pygame.K_a):
                        selected = (selected - 1) % len(actions)
                    if event.key in (pygame.K_RIGHT, pygame.K_d):
                        selected = (selected + 1) % len(actions)
                    if event.key == pygame.K_RETURN or event.key == pygame.K_z:
                        if selected == 0:  # Атака
                            npc_hp -= 3
                            message = f"Ты атаковал {npc.id}! -{3} HP"
                            if npc_hp <= 0:
                                result = "win"
                                message = f"{npc.id.upper()} побеждён!"
                            else:
                                turn = "npc"
                        elif selected == 1:  # Убежать
                            return "escape"

        # Ход NPC
        if turn == "npc" and result is None:
            timer = 0
            player_hp -= 2
            message = f"{npc.id.upper()} атаковал! -2 HP"
            if player_hp <= 0:
                result = "lose"
                message = "Ты проиграл..."
            else:
                turn = "player"

        # Выход после результата
        if result and timer > 2.0:
            return result

        # Отрисовка
        screen.fill((0, 0, 0))

        # NPC
        nw, nh = npc.img.get_width(), npc.img.get_height()
        scale = 120 / nh
        big = pygame.transform.scale(npc.img, (int(nw * scale), 100))
        screen.blit(big, (SW // 2 - big.get_width() // 2, 50))

        # HP
        hp_text = font_med.render(f"HP врага: {max(0, npc_hp)}/10", True, (255, 100, 100))
        screen.blit(hp_text, (SW // 2 - hp_text.get_width() // 2, 30))
        php_text = font_med.render(f"Твой HP: {max(0, player_hp)}/20", True, (100, 255, 100))
        screen.blit(php_text, (SW // 2 - php_text.get_width() // 2, 200))

        # Сообщение
        msg = font_med.render(message, True, (255, 255, 255))
        screen.blit(msg, (SW // 2 - msg.get_width() // 2, SH - 180))

        # Кнопки действий
        if turn == "player" and result is None:
            for i, action in enumerate(actions):
                color = (255, 255, 0) if i == selected else (180, 180, 180)
                txt = font_med.render(action, True, color)
                screen.blit(txt, (SW // 2 - 100 + i * 200 - txt.get_width() // 2, SH - 100))

        pygame.display.flip()

    return "escape"