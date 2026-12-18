---
title: Sounds and a High Score
weight: 5
---

# Part 3 - {{< param "title" >}}

Playing a sound in Pygame Zero is one line. Pygame Zero finds the file in your sounds folder by its name, so `sounds.jump.play()` plays `sounds/jump.wav`.

- In the landing code, add `sounds.crack.play()` when a platform breaks, and `sounds.jump.play()` after the bounce:

```python
                if platform.kind == "break":
                    platform.kind = "broken"
                    platform.image = "platform_broken"
                    sounds.crack.play()
                elif platform.kind != "broken":
                    player.bottom = platform.top
                    player.vy = JUMP_SPEED
                    sounds.jump.play()
```

Now let's remember the best score.

- Add this line just under `platforms = []`. It's outside `reset_game`, so it isn't wiped when you play again.

```python
high_score = 0
```

- Add `high_score` to the `global` line in `update`:

```python
    global score, game_over, high_score
```

- Change the game over code at the end of `update`:

```python
    # Fell off the bottom? Game over!
    if player.top > HEIGHT:
        game_over = True
        sounds.gameover.play()
        if score > high_score:
            high_score = score
```

- In your `draw` function, show the best score in the top-right corner, just under the score line:

```python
    screen.draw.text("Best: " + str(int(high_score)), topright=(WIDTH - 10, 10),
                     fontsize=32, color="black")
```

- Press **Play** and challenge your family to beat your best score!

<img src="/python-doodle-jump/part-3/high_score.webp" alt="The best score" style="width:200px;"/>
