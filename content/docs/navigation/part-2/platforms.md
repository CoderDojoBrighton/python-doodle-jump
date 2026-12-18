---
title: Platforms
weight: 2
---

# Part 2 - {{< param "title" >}}

This is a big part, so take your time.

We want the platforms in different places every game. Python can pick random numbers for us, but we have to ask for that toolbox first.

- Add this line at the very top of your file:

```python
import random
```

We'll have lots of platforms, so we keep them in a **list**. A list is like a box that holds many things.

- Add this line just under `player.vy = 0`

```python
platforms = []
```

The `[]` means the list starts empty.

- Change Boing's starting spot, so Boing drops onto the first platform:

```python
player.pos = (WIDTH / 2, HEIGHT - 150)
```

Now we'll write our own function that makes one platform at a random place across the screen, and use it to fill the screen with platforms.

- Add these lines just above `def draw():`

```python
def make_platform(y):
    platform = Actor("platform")
    platform.x = random.randint(40, WIDTH - 40)
    platform.y = y
    return platform


# A starting platform right under Boing
start = Actor("platform", (WIDTH / 2, HEIGHT - 50))
platforms.append(start)

# Stack more platforms up the screen
y = HEIGHT - 50
while y > 0:
    y = y - random.randint(60, 100)
    platforms.append(make_platform(y))
```

- `random.randint(40, WIDTH - 40)` picks a random whole number between 40 and 360. We stay 40 away from the edges so platforms aren't cut off.
- `return platform` hands the new platform back to whoever asked for it.
- `append` means "add to the end of the list".
- The `while` loop keeps going up the screen, a random 60 to 100 pixels at a time, adding platforms until it reaches the top.

Why 60 to 100? With our gravity and jump speed, Boing can jump about 145 pixels high. Keeping the gaps under 100 means there's always a platform Boing can reach.

- Change your `draw` function, so it draws the platforms between the background and Boing:

```python
def draw():
    screen.blit("background", (0, 0))
    for platform in platforms:
        platform.draw()
    player.draw()
```

`for platform in platforms` means "do this for each platform in the list, one at a time".

- Press **Play**

<img src="/python-doodle-jump/part-2/platforms.webp" alt="Platforms" style="width:200px;"/>

You'll see platforms, but Boing falls straight through them! Let's fix that next.
