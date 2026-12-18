# Python Boing!

A step-by-step tutorial for building Boing!, a game that plays like the classic Doodle Jump, in Python using [Pygame Zero](https://pygame-zero.readthedocs.io/) and the [Mu editor](https://codewith.mu/).

Boing bounces up and up on platforms while you steer left and right. Watch out for platforms that slide and crumble, bounce on springs, and stomp or shoot the monsters. Miss and fall off the bottom, and it's game over.

The tutorial is published at https://coderdojobrighton.github.io/python-doodle-jump

## What's in this repository

```text
python-doodle-jump/
├── code/boing.py         # The finished game (with all the Part 4 extras)
├── code/make_sprites.py  # Draws the pictures
├── content/              # The tutorial pages (Markdown, built with Hugo)
├── static/               # Screenshots, the game's pictures and sounds, and the favicon
├── themes/hugo-book/     # The Hugo theme
└── hugo.toml             # Hugo settings
```

The pictures are in `static/images`, and bundled with the sounds in `static/boing-assets.zip`. To redraw them, run `python code/make_sprites.py static/images` (needs Pygame).

## The tutorial

1. **Part 1** - Boing, gravity, and moving left and right
2. **Part 2** - platforms, landing on them, and climbing forever
3. **Part 3** - game over, moving and breaking platforms, sounds and a high score
4. **Part 4** - springs, monsters and shooting

## Run the finished game

Open `code/boing.py` in Mu, switch to **Pygame Zero** mode and press **Play**. The game needs its pictures and sounds, so first copy the files from `static/images` into Mu's images folder and `static/sounds` into Mu's sounds folder (the **Images** and **Sounds** buttons in Mu open them).

Without Mu, install Pygame Zero and run it with `pgzrun`:

```bash
pip install pgzero
cp -r static/images static/sounds code/
pgzrun code/boing.py
```

## Controls

| Key | Action |
| --- | --- |
| Left / Right | Move (go off one side to come back on the other) |
| Space | Shoot, or play again after game over |

## Working on the tutorial

The tutorial is built with [Hugo](https://gohugo.io/) and the [hugo-book](https://github.com/alex-shpak/hugo-book) theme. To preview it locally:

```bash
make docs
```

or run `hugo server` and open http://localhost:1313/python-doodle-jump/

Pushing to `main` builds and deploys the site to GitHub Pages using `.github/workflows/hugo.yaml`.
