---
title: Gravity
weight: 2
---

# Part 1 - {{< param "title" >}}

Things in games don't fall by magic. We have to write the rules of gravity ourselves!

Boing needs a **speed going up and down**. We'll call it `vy`, short for "velocity y". Velocity is a fancy word for speed.

- Add these two settings just under the `TITLE` line:

```python
GRAVITY = 0.4
JUMP_SPEED = -11
```

- Give Boing a speed, just under the `player.pos` line:

```python
player.vy = 0
```

Pygame Zero runs `update` 60 times a second too. It's where the game's rules go.

- Add this function to the end of your file:

```python
def update():
    # Gravity pulls Boing down a little more every frame
    player.vy = player.vy + GRAVITY
    player.y = player.y + player.vy

    # A pretend floor (we'll remove this later)
    if player.bottom > HEIGHT:
        player.bottom = HEIGHT
        player.vy = JUMP_SPEED
```

- Press **Play**. Boing bounces!

<img src="/python-doodle-jump/part-1/bounce.webp" alt="Boing bouncing" style="width:200px;"/>

Every frame, gravity adds a tiny bit to Boing's speed, so Boing falls faster and faster, just like a real ball. When Boing hits the bottom, we set the speed to **-11**. Why negative? Because **negative y is up**. So Boing shoots up, slows down as gravity pulls, then falls again.

*Can you change `GRAVITY` to `0.1`? Boing is on the Moon! Try `1` for a heavy planet. What happens if you change `JUMP_SPEED` to `-20`?*

- Put them back to `0.4` and `-11` before moving on.
