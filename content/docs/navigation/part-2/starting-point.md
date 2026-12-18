---
title: Starting Point
weight: 1
---

# Part 2 - {{< param "title" >}}

At this point your code should look like this:

```python
WIDTH = 400
HEIGHT = 600
TITLE = "Boing!"
GRAVITY = 0.4
JUMP_SPEED = -11
MOVE_SPEED = 5

player = Actor("boing_right")
player.pos = (WIDTH / 2, HEIGHT - 100)
player.vy = 0


def draw():
    screen.blit("background", (0, 0))
    player.draw()


def update():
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

    # A pretend floor (we'll remove this later)
    if player.bottom > HEIGHT:
        player.bottom = HEIGHT
        player.vy = JUMP_SPEED
```
