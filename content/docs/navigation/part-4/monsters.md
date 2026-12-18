---
title: Monsters
weight: 3
---

# Part 4 - {{< param "title" >}}

Once you've climbed high enough, fuzzy purple monsters appear. Bump into one and it's game over. But just like the original game, if you land on top of one, you squash it and bounce off!

- Add this line just under `platforms = []`

```python
monsters = []
```

- Add this function just under your `top_platform_y` function:

```python
def make_monster(y):
    monster = Actor("monster")
    monster.x = random.randint(40, WIDTH - 40)
    monster.y = y
    monster.speed = random.choice([-1, 1])
    monsters.append(monster)
```

Monsters can end the game, and so can falling off the bottom. Both need to do the same things: stop the game, play a sound and save the high score. So we'll put those in a function, and use it in both places.

- Add this function just under your `make_monster` function:

```python
def end_game():
    global game_over, high_score
    game_over = True
    sounds.gameover.play()
    if score > high_score:
        high_score = score
```

- Change the game over code at the end of `update`, so it uses the new function:

```python
    # Fell off the bottom? Game over!
    if player.top > HEIGHT:
        end_game()
```

A new game should have no monsters.

- In your `reset_game` function, add `monsters.clear()` just under `platforms.clear()`:

```python
    platforms.clear()
    monsters.clear()
```

Monsters scroll down with everything else.

- In the scrolling code in `update`, add two lines at the end, so it looks like this:

```python
    # Scroll the world down when Boing gets above the middle
    if player.y < HEIGHT / 2:
        shift = HEIGHT / 2 - player.y
        player.y = HEIGHT / 2
        score = score + shift
        for platform in platforms:
            platform.y = platform.y + shift
        for monster in monsters:
            monster.y = monster.y + shift
```

Monsters appear when we recycle a platform, once your score is over 2000.

- In the recycling code in `update`, add two lines under `platforms.append(make_platform(new_y))`:

```python
            platforms.append(make_platform(new_y))
            if score > 2000 and random.randint(1, 8) == 1:
                make_monster(new_y - 50)
```

About 1 in 8 new platforms gets a monster floating just above it.

Now make the monsters move, and check whether Boing touches one.

- Add these lines in `update`, just after the recycling code:

```python
    # Monsters slide side to side, and you can stomp on them
    for monster in list(monsters):
        monster.x = monster.x + monster.speed
        if monster.left < 0 or monster.right > WIDTH:
            monster.speed = -monster.speed
        if monster.top > HEIGHT:
            monsters.remove(monster)
        elif player.colliderect(monster):
            if player.vy > 0 and player.bottom - player.vy <= monster.top + 10:
                monsters.remove(monster)
                player.vy = JUMP_SPEED
                score = score + 200
                sounds.stomp.play()
            else:
                end_game()
                return
```

- Monsters slide side to side, just like the moving platforms.
- If Boing is falling and its feet were near the top of the monster a moment ago, that's a stomp. The monster goes, Boing bounces, and you get 200 points. The `+ 10` makes stomping a little easier.
- Any other bump is game over. `return` stops `update` straight away.

- In your `draw` function, draw the monsters just after the platforms:

```python
    for platform in platforms:
        platform.draw()
    for monster in monsters:
        monster.draw()
```

- Press **Play** and climb past 2000.

<img src="/python-doodle-jump/part-4/monster.webp" alt="A monster" style="width:200px;"/>

*Want to meet a monster straight away? Change `score > 2000` to `score > 0`. Change it back afterwards.*
