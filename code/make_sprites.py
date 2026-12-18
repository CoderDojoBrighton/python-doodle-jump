"""Draw the Boing! pictures in a hand-drawn, graph-paper style.

Usage: python make_sprites.py <images folder>
"""
import os, sys, math, random
os.environ["SDL_VIDEODRIVER"] = "dummy"
import pygame

OUT = sys.argv[1] if len(sys.argv) > 1 else "images"
os.makedirs(OUT, exist_ok=True)
pygame.init()
INK = (40, 40, 40)
S = 2      # draw everything twice as big, then shrink it, for smooth edges


def save(s, name):
    w, h = s.get_size()
    pygame.image.save(pygame.transform.smoothscale(s, (w // S, h // S)), os.path.join(OUT, name + ".png"))


def surf(w, h):
    return pygame.Surface((w * S, h * S), pygame.SRCALPHA)


def ellipse(s, colour, rect, width=0):
    pygame.draw.ellipse(s, colour, [v * S for v in rect], width * S)


def rrect(s, colour, rect, radius, width=0):
    pygame.draw.rect(s, colour, [v * S for v in rect], width * S, border_radius=radius * S)


def line(s, colour, a, b, width=1):
    pygame.draw.line(s, colour, (a[0] * S, a[1] * S), (b[0] * S, b[1] * S), width * S)


def circle(s, colour, c, r, width=0):
    pygame.draw.circle(s, colour, (c[0] * S, c[1] * S), r * S, width * S)


# ---------- graph-paper background ----------
bg = pygame.Surface((400, 600))
bg.fill((250, 246, 232))
for x in range(0, 400, 20):
    pygame.draw.line(bg, (215, 225, 240), (x, 0), (x, 600))
for y in range(0, 600, 20):
    pygame.draw.line(bg, (215, 225, 240), (0, y), (400, y))
for x in range(0, 400, 100):
    pygame.draw.line(bg, (195, 210, 235), (x, 0), (x, 600))
pygame.draw.line(bg, (240, 170, 170), (30, 0), (30, 600), 2)
pygame.image.save(bg, os.path.join(OUT, "background.png"))


# ---------- Boing: a round green bouncer with a snout ----------
def boing():
    s = surf(52, 52)
    # feet
    for x in (14, 22, 30, 38):
        rrect(s, INK, (x - 3, 40, 7, 10), 3)
        rrect(s, (120, 190, 60), (x - 2, 41, 5, 7), 2)
    # body
    ellipse(s, INK, (4, 6, 40, 40))
    ellipse(s, (150, 210, 70), (6, 8, 36, 36))
    ellipse(s, (180, 230, 110), (10, 10, 18, 14))
    # stripes on the tummy
    for y in (32, 37):
        line(s, (100, 160, 50), (12, y), (36, y), 2)
    # snout pointing right
    rrect(s, INK, (36, 18, 16, 12), 5)
    rrect(s, (150, 210, 70), (37, 19, 14, 10), 4)
    circle(s, INK, (49, 24), 2)
    # eye
    circle(s, (255, 255, 255), (30, 18), 6)
    circle(s, INK, (30, 18), 6, 1)
    circle(s, INK, (32, 18), 3)
    circle(s, (255, 255, 255), (33, 17), 1)
    return s


right = boing()
save(right, "boing_right")
save(pygame.transform.flip(right, True, False), "boing_left")


# ---------- platforms ----------
def platform(fill, light, crack=False, broken=False):
    s = surf(60, 16)
    if broken:
        for (x, tilt) in ((2, -3), (31, 3)):
            pts = [(x, 4 + tilt), (x + 27, 4 - tilt), (x + 27, 14 - tilt), (x, 14 + tilt)]
            pygame.draw.polygon(s, INK, [(a * S, b * S) for a, b in pts])
            pts2 = [(x + 1, 5 + tilt), (x + 26, 5 - tilt), (x + 26, 13 - tilt), (x + 1, 13 + tilt)]
            pygame.draw.polygon(s, fill, [(a * S, b * S) for a, b in pts2])
        return s
    rrect(s, INK, (0, 1, 60, 14), 6)
    rrect(s, fill, (2, 3, 56, 10), 4)
    rrect(s, light, (6, 4, 40, 3), 2)
    if crack:
        pts = [(30, 3), (27, 7), (32, 9), (29, 13)]
        for a, b in zip(pts, pts[1:]):
            line(s, INK, a, b, 1)
        line(s, INK, (14, 3), (16, 8), 1)
        line(s, INK, (46, 13), (44, 9), 1)
    return s


save(platform((100, 190, 60), (160, 225, 110)), "platform")
save(platform((80, 160, 230), (150, 205, 250)), "platform_moving")
save(platform((165, 115, 70), (205, 160, 110), crack=True), "platform_break")
save(platform((165, 115, 70), (205, 160, 110), broken=True), "platform_broken")

# spring platform: same size box, taller, with a coil on top
s = surf(60, 30)
s.blit(platform((100, 190, 60), (160, 225, 110)), (0, 14 * S))
for i in range(4):
    y = 14 - i * 3
    line(s, INK, (20, y), (32, y - 2), 2)
    line(s, (180, 180, 190), (20, y), (32, y - 2), 1)
rrect(s, INK, (17, 0, 18, 4), 2)
rrect(s, (200, 60, 60), (18, 1, 16, 2), 1)
save(s, "platform_spring")

# ---------- monster: a fuzzy purple blob with horns ----------
m = surf(56, 44)
rnd = random.Random(4)
for _ in range(40):
    a = rnd.uniform(0, 2 * math.pi)
    circle(m, INK, (28 + 20 * math.cos(a), 24 + 16 * math.sin(a)), 5)
ellipse(m, INK, (6, 8, 44, 34))
for _ in range(40):
    a = rnd.uniform(0, 2 * math.pi)
    circle(m, (150, 80, 190), (28 + 19 * math.cos(a), 24 + 15 * math.sin(a)), 4)
ellipse(m, (150, 80, 190), (8, 10, 40, 30))
for hx in (14, 42):
    pygame.draw.polygon(m, INK, [((hx - 5) * S, 12 * S), ((hx + 5) * S, 12 * S), (hx * S, 1 * S)])
    pygame.draw.polygon(m, (240, 220, 120), [((hx - 3) * S, 11 * S), ((hx + 3) * S, 11 * S), (hx * S, 4 * S)])
for ex in (20, 36):
    circle(m, (255, 255, 255), (ex, 20), 6)
    circle(m, INK, (ex, 20), 6, 1)
    circle(m, (200, 30, 30), (ex, 21), 3)
pygame.draw.polygon(m, INK, [(16 * S, 30 * S), (40 * S, 30 * S), (34 * S, 37 * S), (22 * S, 37 * S)])
for tx in (20, 26, 32):
    pygame.draw.polygon(m, (255, 255, 255), [(tx * S, 30 * S), ((tx + 5) * S, 30 * S), ((tx + 2.5) * S, 34 * S)])
save(m, "monster")

# ---------- bullet ----------
b = surf(10, 10)
circle(b, INK, (5, 5), 5)
circle(b, (240, 200, 60), (5, 5), 3)
save(b, "bullet")
print("ok")
