---
title: Game Over
weight: 2
---

# Part 3 - {{< param "title" >}}

Time to make the game a real challenge. We'll remove the pretend floor, so missing a platform means game over. Then SPACE will start a new game.

When the player starts again, everything must go back to the beginning. So we'll put all the "starting" code into one function.

- **Delete** these old starting lines:
  - `player.pos = (WIDTH / 2, HEIGHT - 150)` and `player.vy = 0` near the top
  - `score = 0`
  - the `start` platform and the `while` loop, from `# A starting platform right under Boing` down to `platforms.append(make_platform(y))`

  Keep `platforms = []`, because the list is still needed.

- Add this function just under your `top_platform_y` function:

```python
def reset_game():
    global score, game_over
    score = 0
    game_over = False

    player.pos = (WIDTH / 2, HEIGHT - 150)
    player.vy = 0

    platforms.clear()
    start = Actor("platform", (WIDTH / 2, HEIGHT - 50))
    platforms.append(start)
    y = HEIGHT - 50
    while y > 0:
        y = y - random.randint(60, 100)
        platforms.append(make_platform(y))


reset_game()
```

- `platforms.clear()` empties the list, ready for a new set of platforms.
- The `reset_game()` at the end (not indented!) runs it once, to start the first game.
- `game_over` is a **True or False** value that remembers whether the game has finished.

- Change the start of your `update` function, so it includes `game_over` and stops when the game is over:

```python
def update():
    global score, game_over

    if game_over:
        return
```

`return` means "stop this function right now", so nothing moves.

- **Delete** the pretend floor code from `update` (the comment and the three lines under it), and put this at the end of `update` instead:

```python
    # Fell off the bottom? Game over!
    if player.top > HEIGHT:
        game_over = True
```

- Add these lines to the end of your `draw` function:

```python
    if game_over:
        screen.draw.text("GAME OVER", center=(WIDTH / 2, HEIGHT / 2), fontsize=64, color="red")
        screen.draw.text("Press SPACE to play again", center=(WIDTH / 2, HEIGHT / 2 + 50),
                         fontsize=30, color="black")
```

Pygame Zero runs a function called `on_key_down` whenever a key is pressed.

- Add this function at the very end of your file:

```python
def on_key_down(key):
    if game_over and key == keys.SPACE:
        reset_game()
```

- Press **Play**. Miss a platform on purpose, then press SPACE.

<img src="/python-doodle-jump/part-3/game_over.webp" alt="GAME OVER" style="width:200px;"/>

You now have a complete game! The rest of the tutorial adds the extra things from the original.
