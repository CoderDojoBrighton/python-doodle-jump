---
title: Springs
weight: 2
---

# Part 4 - {{< param "title" >}}

Some platforms have a spring on them. Land on it and Boing gets a super jump, way up the screen!

- Add this setting just under `MOVE_SPEED = 5`

```python
SPRING_SPEED = -20
```

- In your `make_platform` function, add another `elif` for springs, just above `return platform`:

```python
        platform.image = "platform_break"
    elif roll == 4:
        platform.kind = "spring"
        platform.image = "platform_spring"
    return platform
```

A 4 on the dice makes a spring platform.

- In the landing code, add a new `elif` for springs, just above the `elif platform.kind != "broken":` line:

```python
                elif platform.kind == "spring":
                    player.bottom = platform.top
                    player.vy = SPRING_SPEED
                    sounds.spring.play()
```

The whole landing code should now look like this:

```python
    # Landing on platforms (only when falling!)
    if player.vy > 0:
        for platform in platforms:
            if player.colliderect(platform) and player.bottom - player.vy <= platform.top:
                if platform.kind == "break":
                    platform.kind = "broken"
                    platform.image = "platform_broken"
                    sounds.crack.play()
                elif platform.kind == "spring":
                    player.bottom = platform.top
                    player.vy = SPRING_SPEED
                    sounds.spring.play()
                elif platform.kind != "broken":
                    player.bottom = platform.top
                    player.vy = JUMP_SPEED
                    sounds.jump.play()
```

Spring platforms are safe to land on, so they should count when we look for the highest safe platform.

- In your `top_platform_y` function, add `"spring"` to the list:

```python
        if platform.kind in ["normal", "moving", "spring"] and platform.y < top:
```

- Press **Play** and find a spring. Boing!

<img src="/python-doodle-jump/part-4/spring.webp" alt="A spring" style="width:200px;"/>

*A `SPRING_SPEED` of -20 sends Boing about 500 pixels up. Can you make it even bigger?*
