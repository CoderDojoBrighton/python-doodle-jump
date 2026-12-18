---
title: Starting Point
weight: 1
---

# Part 3 - {{< param "title" >}}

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
player.pos = (WIDTH / 2, HEIGHT - 150)
player.vy = 0
platforms = []
score = 0


def make_platform(y):
    platform = Actor("platform")
    platform.x = random.randint(40, WIDTH - 40)
    platform.y = y
    return platform


def top_platform_y():
    top = HEIGHT
    for platform in platforms:
        if platform.y < top:
            top = platform.y
    return top


# A starting platform right under Boing
start = Actor("platform", (WIDTH / 2, HEIGHT - 50))
platforms.append(start)

# Stack more platforms up the screen
y = HEIGHT - 50
while y > 0:
    y = y - random.randint(60, 100)
    platforms.append(make_platform(y))


def draw():
    screen.blit("background", (0, 0))
    for platform in platforms:
        platform.draw()
    player.draw()
    screen.draw.text("Score: " + str(int(score)), (10, 10), fontsize=32, color="black")


def update():
    global score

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

    # Landing on platforms (only when falling!)
    if player.vy > 0:
        for platform in platforms:
            if player.colliderect(platform) and player.bottom - player.vy <= platform.top:
                player.bottom = platform.top
                player.vy = JUMP_SPEED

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

    # A pretend floor (we'll remove this later)
    if player.bottom > HEIGHT:
        player.bottom = HEIGHT
        player.vy = JUMP_SPEED
```
