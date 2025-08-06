import pgzrun
from pygame import Rect
import time

WIDTH = 800
HEIGHT = 600

game_state = "menu"
music_on = True
game_over_time = None
start_time = None
background = Actor("background", center=(WIDTH//2,HEIGHT//2))
# --- Sprites ---
player_images_idle = ["hero_idle", "hero_idle"]
player_images_run = ["hero_walk_a", "hero_walk_b"]
enemy1_images = ["enemy_1_a", "enemy_1_b"]
enemy2_images = ["enemy_2_walk_a","enemy_2_walk_b"]

player = Actor(player_images_idle[0], (100, 300))
player.vx = 0
player.vy = 0
player.on_ground = False
player.frame = 0

# --- Dois inimigos ---
enemy1 = Actor(enemy1_images[0], (750, 500))
enemy1.images = enemy1_images
enemy1.direction = -1
enemy1.frame = 0

enemy2 = Actor(enemy2_images[0], (1000, 500))
enemy2.images = enemy2_images
enemy2.frame = 0
enemy2.direction = -1

enemies = [enemy1,enemy2]
platforms = [Rect((0, 580), (800, 20))]

# --- Menu ---
def draw_menu():
    screen.clear()
    screen.draw.text("Zorblin salva a floresta!", center=(400, 100), fontsize=60, color="green")
    screen.draw.text("Clique para começar sua aventura!", center=(400, 250), fontsize=40)
    screen.draw.text("Para desligar o som clique na letra S", center=(400, 320), fontsize=30)
    screen.draw.text("Para sair aperte: ESC", center=(400, 370), fontsize=30)

#--- Fim de Jogo ---
def draw_game_over():
    screen.clear()
    screen.draw.text("GAME OVER", center=(WIDTH // 2, HEIGHT // 2), fontsize=80, color="red")
    screen.draw.text("Pressione R para reiniciar", center=(WIDTH // 2, HEIGHT // 2 + 60), fontsize=40, color="white")
# --- Jogo ---
def draw_game():
    screen.clear()
    background.draw()
    for plat in platforms:
        screen.draw.filled_rect(plat, "darkgreen")

    player.draw()
    for enemy in enemies:
        enemy.draw()

def update(dt):
    global game_state, game_over_time

    if game_state == "menu":
        return
    if game_state == "game_over":
        if game_over_time is None:
            game_over_time = time.time()
        return
    # --- Lógica do Jogador ---
    player.frame = (player.frame + dt * 5) % 2
    keys = keyboard
    player.vx = 0

    if keys.left:
        player.vx = -200
        player.image = player_images_run[int(player.frame)]
        player.flip_x = True
    elif keys.right:
        player.vx = 200
        player.image = player_images_run[int(player.frame)]
        player.flip_x = False
    else:
        player.image = player_images_idle[int(player.frame)]

    player.vy += 200 * dt
    if keys.up and player.on_ground:
        player.vy = -400
        player.on_ground = False
        if music_on: sounds.jump.play()

    # Movimento Horizontal
    player.x += player.vx * dt
    # Movimento Vertical
    player.y += player.vy * dt

    # Colisao com a plataforma
    player.on_ground = False
    for plat in platforms:
        if player.colliderect(plat) and player.vy >= 0:
            player.y = plat.top  - player.height/2
            player.vy = 0
            player.on_ground = True

    # --- Lógica para os inimigos ---
    for enemy in enemies:
        enemy.frame = (enemy.frame + dt * 3) % 2
        enemy.image = enemy.images[int(enemy.frame)]
        enemy.x += 30 * dt * enemy.direction
    # --- Lógica para reaparecer do lado oposto quando sair da tela
        if enemy.direction > 0 and enemy.left > WIDTH:
            enemy.right = 0
        elif enemy.direction < 0 and enemy.right < 0:
         enemy.left = WIDTH
    # --- Verifica a colisao com o jogador
        if start_time is None or time.time() - start_time > 1:
            if enemy.collidepoint(player.center):
                if music_on:
                    sounds.hit.play()
                game_state = "game_over"
                game_over_time = None
                music.stop()

def draw():
    if game_state == "menu":
        draw_menu()
    elif game_state == "playing":
        draw_game()
    elif game_state == "game_over":
        draw_game_over()

def on_key_down(key):
    global music_on, game_state, player, game_over_time
    if key == keys.S:
        music_on = not music_on
        if music_on:
            music.play("bgm")
        else:
            music.stop()
    elif key == keys.ESCAPE:
        exit()
    elif key == keys.R and game_state == "game_over":
        # Reinicia o jogo
        if game_over_time is not None and time.time() - game_over_time > 2:
            game_state = "menu"
            player.pos = (100, 500)
            player.vx = 0
            player.vy = 0

def on_mouse_down(pos):
    global game_state, player, game_over_time, start_time
    if game_state == "menu":
        game_state = "playing"
        player.pos = (50, 400)
        player.vx = 0
        player.vy = 0
        game_over_time = None
        start_time = time.time()
        if music_on:
            music.play("bgm")

pgzrun.go()
