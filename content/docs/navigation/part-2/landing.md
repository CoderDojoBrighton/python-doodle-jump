---
title: Landing
weight: 3
---

# Part 2 - {{< param "title" >}}

- In your `update` function, add these lines **after** the gravity lines and **before** the pretend floor:

```python
    # Landing on platforms (only when falling!)
    if player.vy > 0:
        for platform in platforms:
            if player.colliderect(platform) and player.bottom - player.vy <= platform.top:
                player.bottom = platform.top
                player.vy = JUMP_SPEED
```

There are three checks, and all of them must be true:

1. `player.vy > 0` means **Boing is falling**. In the original game you jump up **through** platforms from underneath. You only land when coming down.
2. `player.colliderect(platform)` means **Boing is touching the platform**.
3. `player.bottom - player.vy <= platform.top` means **Boing's feet were above the platform a moment ago**. This stops Boing landing if its feet were already below the top of the platform, for example if it jumped up into the platform from underneath and started falling while still inside it.

When all three are true, Boing gets put on top of the platform and bounces.

- Press **Play** and hop from platform to platform!

Watch what happens when you get near the top of the screen. We'll deal with that next.
