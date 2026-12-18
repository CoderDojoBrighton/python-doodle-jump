---
title: Shooting
weight: 4
---

# Part 4 - {{< param "title" >}}

In the original game you can also shoot the monsters. Pressing SPACE will fire a bullet straight up.

- Add this line just under `monsters = []`

```python
bullets = []
```

- In your `reset_game` function, add `bullets.clear()` just under `monsters.clear()`:

```python
    monsters.clear()
    bullets.clear()
```

- Change your `on_key_down` function, so SPACE shoots while you're playing:

```python
def on_key_down(key):
    if game_over and key == keys.SPACE:
        reset_game()
    elif key == keys.SPACE:
        bullets.append(Actor("bullet", player.midtop))
        sounds.shoot.play()
```

`player.midtop` is the middle of the top of Boing, so bullets come out of Boing's head.

Bullets fly up, and disappear off the top of the screen or when they hit a monster.

- Add these lines in `update`, just above the `# Monsters slide side to side` comment:

```python
    # Bullets fly up and zap monsters
    for bullet in list(bullets):
        bullet.y = bullet.y - 12
        if bullet.bottom < 0:
            bullets.remove(bullet)
        else:
            for monster in list(monsters):
                if bullet.colliderect(monster):
                    monsters.remove(monster)
                    bullets.remove(bullet)
                    score = score + 200
                    sounds.stomp.play()
                    break
```

`break` stops checking the other monsters, because this bullet has already been used up.

- In your `draw` function, draw the bullets just after the monsters:

```python
    for monster in monsters:
        monster.draw()
    for bullet in bullets:
        bullet.draw()
```

- Press **Play** and zap some monsters!

<img src="/python-doodle-jump/part-4/shooting.webp" alt="Shooting a monster" style="width:200px;"/>
