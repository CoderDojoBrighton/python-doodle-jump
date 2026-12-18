---
title: Breaking Platforms
weight: 4
---

# Part 3 - {{< param "title" >}}

In the original game, the **brown** platforms crumble when you land on them, and you fall straight through.

- In your `make_platform` function, add an `elif` for breaking platforms, just above `return platform`:

```python
        platform.speed = random.choice([-2, 2])
    elif roll == 3:
        platform.kind = "break"
        platform.image = "platform_break"
    return platform
```

A 3 on the dice makes a breaking platform.

When a breaking platform is landed on, it becomes `"broken"`, and broken platforms fall down the screen.

- In your `update` function, add two lines to the end of the `# Move the special platforms` loop. Line the new `if` up with the `if platform.kind == "moving":` line, not inside it:

```python
        if platform.kind == "broken":
            platform.y = platform.y + 8
```

- Change the landing code, so breaking platforms crumble instead of bouncing you:

```python
    # Landing on platforms (only when falling!)
    if player.vy > 0:
        for platform in platforms:
            if player.colliderect(platform) and player.bottom - player.vy <= platform.top:
                if platform.kind == "break":
                    platform.kind = "broken"
                    platform.image = "platform_broken"
                elif platform.kind != "broken":
                    player.bottom = platform.top
                    player.vy = JUMP_SPEED
```

`!=` means "is not equal to". The broken picture shows the platform snapped in two.

## Keep the game fair

If a breaking platform happens to be the only way up, the player is stuck! So when we look for the highest platform, we'll ignore breaking ones. Each new platform is then always within reach of a safe one.

- Change your `top_platform_y` function, so it looks like this:

```python
def top_platform_y():
    top = HEIGHT
    for platform in platforms:
        # Breaking platforms don't count, so there's always a safe path
        if platform.kind in ["normal", "moving"] and platform.y < top:
            top = platform.y
    return top
```

The platforms at the start of the game need the same rule. Otherwise two breaking platforms in a row could leave a gap that's too big to jump.

- In your `reset_game` function, change the line inside the `while` loop that works out `y`, so the loop looks like this:

```python
    while y > 0:
        y = top_platform_y() - random.randint(60, 100)
        platforms.append(make_platform(y))
```

- Press **Play**. Watch out for the brown ones!

<img src="/python-doodle-jump/part-3/breaking.webp" alt="A broken platform falling" style="width:200px;"/>
