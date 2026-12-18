---
title: Left and Right
weight: 3
---

# Part 1 - {{< param "title" >}}

- Add this setting just under `JUMP_SPEED = -11`

```python
MOVE_SPEED = 5
```

- Add these lines at the **start** of your `update` function, above the gravity lines. Make sure they're indented the same amount:

```python
    # Left and right
    if keyboard.left:
        player.x = player.x - MOVE_SPEED
        player.image = "boing_left"
    if keyboard.right:
        player.x = player.x + MOVE_SPEED
        player.image = "boing_right"
```

`keyboard.left` is `True` while you hold down the Left arrow key. We also swap Boing's picture, so Boing looks the way it's going.

- Press **Play**. Boing moves! But what happens if you go off the edge? Boing disappears...

In the original game, if you go off one side, you come back on the other side. This is called **wrapping around**.

- Add these lines just after the left and right code:

```python
    # Wrap around the edges
    if player.x < 0:
        player.x = WIDTH
    if player.x > WIDTH:
        player.x = 0
```

- Press **Play** again. Now zoom off the left side and pop out on the right!

Wrapping around is really useful later: if the next platform is on the far side of the screen, it can be quicker to go off the other edge.

*Can you make Boing move faster or slower by changing `MOVE_SPEED`?*
