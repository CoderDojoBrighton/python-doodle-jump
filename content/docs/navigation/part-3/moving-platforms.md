---
title: Moving Platforms
weight: 3
---

# Part 3 - {{< param "title" >}}

In the original game, the **blue** platforms slide from side to side. Each platform will now remember its **kind** (`"normal"` or `"moving"`) and its **speed**.

- Change your `make_platform` function, so it looks like this:

```python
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
    return platform
```

It's like rolling a 10-sided dice. A 1 or 2 makes a moving platform, and anything else stays normal. `random.choice([-2, 2])` picks left or right to start.

The starting platform in `reset_game` needs a kind too, and it should always be safe.

- In your `reset_game` function, add two lines after the start platform is made, so that part looks like this:

```python
    start = Actor("platform", (WIDTH / 2, HEIGHT - 50))
    start.kind = "normal"
    start.speed = 0
    platforms.append(start)
```

- Add these lines in `update`, just after the gravity lines:

```python
    # Move the special platforms
    for platform in platforms:
        if platform.kind == "moving":
            platform.x = platform.x + platform.speed
            if platform.left < 0 or platform.right > WIDTH:
                platform.speed = -platform.speed
```

When a moving platform hits the edge, we flip its speed to go the other way.

- Press **Play** and try to land on a blue platform.

<img src="/python-doodle-jump/part-3/moving.webp" alt="Moving blue platforms" style="width:200px;"/>
