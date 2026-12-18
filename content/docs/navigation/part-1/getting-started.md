---
title: Getting Started
weight: 1
---

# Part 1 - {{< param "title" >}}

## Getting the pictures and sounds

- Download [boing-assets.zip](/python-doodle-jump/boing-assets.zip) and unzip it. Inside are two folders, `images` and `sounds`.
- In Mu, click the **Images** button. This opens Mu's `images` folder. Copy all the pictures into it.
- Click the **Sounds** button and copy all the sounds into Mu's `sounds` folder. You won't need them until Part 3.

Here are the pictures you'll be using:

| Boing | Platforms | Monster |
| --- | --- | --- |
| <img src="/python-doodle-jump/images/boing_right.png" alt="Boing"/> | <img src="/python-doodle-jump/images/platform.png" alt="platform"/> <img src="/python-doodle-jump/images/platform_moving.png" alt="moving platform"/> <img src="/python-doodle-jump/images/platform_break.png" alt="breaking platform"/> <img src="/python-doodle-jump/images/platform_spring.png" alt="spring"/> | <img src="/python-doodle-jump/images/monster.png" alt="monster"/> |

**Want your own hero?** You can draw your own character in any paint program. Save it as a PNG about 50 pixels wide, with a see-through background. Name one copy `boing_right.png` and a mirrored copy `boing_left.png`, and put them in the images folder instead of ours.

## A window with Boing in it

Every Pygame Zero game starts by saying **how big the window is**.

- Press the **New** button in Mu to open a new file and enter the following lines:

```python
WIDTH = 400
HEIGHT = 600
TITLE = "Boing!"

player = Actor("boing_right")
player.pos = (WIDTH / 2, HEIGHT - 100)


def draw():
    screen.blit("background", (0, 0))
    player.draw()
```

- Press **Save** and save the file as boing.py
- Press **Play** to see what this code does.

<img src="/python-doodle-jump/part-1/boing.webp" alt="Boing on graph paper" style="width:200px;"/>

You should see Boing standing on graph paper!

- Our window is tall and thin, like a phone screen, because Boing climbs **up**.
- In Pygame Zero, a character on the screen is called an **Actor**. We make one from a picture's name, without the `.png`.
- `pos` is Boing's position: **x** (how far across) and **y** (how far down). `WIDTH / 2` means halfway across.
- `draw` is a special function. Pygame Zero runs it about 60 times every second to paint the screen. `screen.blit` paints the graph-paper background, starting at the top-left corner `(0, 0)`. Then Boing is painted on top.

## The big idea: y goes DOWN

In maths lessons, bigger y means higher up. **In computer games, it's the other way round.** `y = 0` is the **top** of the screen, and y gets bigger as you go **down**. Remember this, because it matters on the next page!

- Press the **Stop** button to end your program. You have to do this even if you closed the new window.

*Can you change `HEIGHT - 100` to `100`? Where does Boing go now?*

- Change it back afterwards.
