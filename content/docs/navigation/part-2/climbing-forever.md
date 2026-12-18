---
title: Climbing Forever
weight: 4
---

# Part 2 - {{< param "title" >}}

Right now, Boing can reach the top of the screen and then... nothing. In the real game the screen **scrolls** as you climb. Here's the trick:

**Boing never actually goes above the middle of the screen. Instead, everything else moves down.** It looks like Boing is climbing!

We'll keep a score too. It will be how high you've climbed.

- Add this line just under `platforms = []`

```python
score = 0
```

- Add `global score` as the first line inside your `update` function. It tells Python we want to change the `score` that lives outside the function:

```python
def update():
    global score
```

- Add these lines in `update`, just after the landing code and before the pretend floor:

```python
    # Scroll the world down when Boing gets above the middle
    if player.y < HEIGHT / 2:
        shift = HEIGHT / 2 - player.y
        player.y = HEIGHT / 2
        score = score + shift
        for platform in platforms:
            platform.y = platform.y + shift
```

`shift` is how far Boing went above the middle. We push Boing back to the middle, and push every platform down by the same amount. We also add it to the score.

Platforms that scroll off the bottom are wasted. We'll **recycle** them: take the ones that fell off the bottom and make new ones above the highest platform. First we need a helper function that finds the highest platform.

- Add this function just under your `make_platform` function:

```python
def top_platform_y():
    top = HEIGHT
    for platform in platforms:
        if platform.y < top:
            top = platform.y
    return top
```

It looks at every platform and remembers the smallest y, which is the highest one, because y goes down!

- Add these lines in `update`, just after the scrolling code:

```python
    # Recycle platforms that fall off the bottom
    for platform in list(platforms):
        if platform.top > HEIGHT:
            platforms.remove(platform)
            new_y = top_platform_y() - random.randint(60, 100)
            platforms.append(make_platform(new_y))
```

`list(platforms)` makes a copy of the list to loop over. Removing things from a list while you loop over that same list makes Python skip some, so we loop over a copy and change the original.

Finally, show the score.

- Add this line to the end of your `draw` function:

```python
    screen.draw.text("Score: " + str(int(score)), (10, 10), fontsize=32, color="black")
```

`int` chops off the decimals, and `str` turns the number into text, so we can join it to `"Score: "`. Watch out: Pygame Zero uses the American spelling `color`, not `colour`. If you spell it the British way here, you'll get an error!

- Press **Play** and climb as high as you can!

<img src="/python-doodle-jump/part-2/climbing.webp" alt="Climbing" style="width:200px;"/>
