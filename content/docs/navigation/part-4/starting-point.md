---
title: Starting Point
weight: 1
---

# Part 4 - {{< param "title" >}}

In this part we'll add more things from the original game: springs for super jumps, monsters, and shooting.

At this point your code should look like this:

```python
import random

WIDTH = 400
HEIGHT = 600
TITLE = "Boing!"
GRAVITY = 0.4
JUMP_SPEED = -11
MOVE_SPEED = 5

player = Actor("boing_right")
platforms = []
high_score = 0


def make_platform(y):
    platform = Actor("platform")
    platform.x = random.randint(40, WIDTH - 40)
    platform.y = y
    platform.kind = "normal"
    platform.speed = 0

    roll = random.randint(1, 10)
    if roll <= 2:
        platform.kind = "moving"
        platform.image = "platform_moving"
        platform.speed = random.choice([-2, 2])
    elif roll == 3:
        platform.kind = "break"
        platform.image = "platform_break"
    return platform


def top_platform_y():
    top = HEIGHT
    for platform in platforms:
        # Breaking platforms don't count, so there's always a safe path
        if platform.kind in ["normal", "moving"] and platform.y < top:
            top = platform.y
    return top


def reset_game():
    global score, game_over
    score = 0
    game_over = False

    player.pos = (WIDTH / 2, HEIGHT - 150)
    player.vy = 0

    platforms.clear()
    start = Actor("platform", (WIDTH / 2, HEIGHT - 50))
    start.kind = "normal"
    start.speed = 0
    platforms.append(start)
    y = HEIGHT - 50
    while y > 0:
        y = top_platform_y() - random.randint(60, 100)
        platforms.append(make_platform(y))


reset_game()


def draw():
    screen.blit("background", (0, 0))
    for platform in platforms:
        platform.draw()
    player.draw()
    screen.draw.text("Score: " + str(int(score)), (10, 10), fontsize=32, color="black")
    screen.draw.text("Best: " + str(int(high_score)), topright=(WIDTH - 10, 10),
                     fontsize=32, color="black")
    if game_over:
        screen.draw.text("GAME OVER", center=(WIDTH / 2, HEIGHT / 2), fontsize=64, color="red")
        screen.draw.text("Press SPACE to play again", center=(WIDTH / 2, HEIGHT / 2 + 50),
                         fontsize=30, color="black")


def update():
    global score, game_over, high_score

    if game_over:
        return

    # Left and right
    if keyboard.left:
        player.x = player.x - MOVE_SPEED
        player.image = "boing_left"
    if keyboard.right:
        player.x = player.x + MOVE_SPEED
        player.image = "boing_right"

    # Wrap around the edges
    if player.x < 0:
        player.x = WIDTH
    if player.x > WIDTH:
        player.x = 0

    # Gravity pulls Boing down a little more every frame
    player.vy = player.vy + GRAVITY
    player.y = player.y + player.vy

    # Move the special platforms
    for platform in platforms:
        if platform.kind == "moving":
            platform.x = platform.x + platform.speed
            if platform.left < 0 or platform.right > WIDTH:
                platform.speed = -platform.speed
        if platform.kind == "broken":
            platform.y = platform.y + 8

    # Landing on platforms (only when falling!)
    if player.vy > 0:
        for platform in platforms:
            if player.colliderect(platform) and player.bottom - player.vy <= platform.top:
                if platform.kind == "break":
                    platform.kind = "broken"
                    platform.image = "platform_broken"
                    sounds.crack.play()
                elif platform.kind != "broken":
                    player.bottom = platform.top
                    player.vy = JUMP_SPEED
                    sounds.jump.play()

    # Scroll the world down when Boing gets above the middle
    if player.y < HEIGHT / 2:
        shift = HEIGHT / 2 - player.y
        player.y = HEIGHT / 2
        score = score + shift
        for platform in platforms:
            platform.y = platform.y + shift

    # Recycle platforms that fall off the bottom
    for platform in list(platforms):
        if platform.top > HEIGHT:
            platforms.remove(platform)
            new_y = top_platform_y() - random.randint(60, 100)
            platforms.append(make_platform(new_y))

    # Fell off the bottom? Game over!
    if player.top > HEIGHT:
        game_over = True
        sounds.gameover.play()
        if score > high_score:
            high_score = score


def on_key_down(key):
    if game_over and key == keys.SPACE:
        reset_game()
```
