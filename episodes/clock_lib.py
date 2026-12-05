# Backgrounds for the week-4 series "3:07" (Sticky Town's new school clock). Registered into engine.BGS.
import math, random
import cairo
from engine import *
from engine import B_, BGS, GROUND

HENRY = {'acc': {'cap': '#f28c28'}}
MILA = {'acc': {'bun': '#6b3a1e', 'glasses': 1}}                  # the teacher
GUS = {'acc': {'mustache': '#d8d8d8', 'flatcap': '#5a4632'}}      # old clockmaker
PIP = {'acc': {'bow': '#ff5c8a'}, 's': 0.78}                       # Gus's granddaughter

def _stars(c, t, n=70, seed=3, top=900):
    r = random.Random(seed)
    for i in range(n):
        x, y = r.uniform(0, W), r.uniform(0, top); tw = 0.5 + 0.5 * math.sin(t * r.uniform(1, 3) + i)
        circle(c, x, y, r.uniform(1.5, 3.5), (1, 1, 1, 0.35 + 0.5 * tw))

def _moon(c, x, y, r=70):
    for k in range(4): circle(c, x, y, r + 30 * k, (1, 0.95, 0.75, 0.05))
    circle(c, x, y, r, "#fff4cf"); circle(c, x + 22, y - 12, r * 0.25, (0.85, 0.8, 0.6, 0.4))

def hands(c, cx, cy, R, hh, mm, col="#111111", wobble=0.0):
    a_m = (mm / 60) * 2 * math.pi + wobble; a_h = ((hh % 12) + mm / 60) / 12 * 2 * math.pi
    for a, L, w in ((a_h, 0.5, 14), (a_m, 0.78, 9)):
        line(c, [(cx, cy), (cx + math.sin(a) * R * L, cy - math.cos(a) * R * L)], col, w * R / 200)
    circle(c, cx, cy, R * 0.06, col)

def clock_face(c, cx, cy, R, hh=3, mm=7, t=0, rim="#d9ab30", wobble=0.0, glow=0.0):
    if glow:
        for k in range(5): circle(c, cx, cy, R + 18 * k, (1, 0.9, 0.5, 0.06 * glow))
    circle(c, cx, cy, R * 1.08, rim); circle(c, cx, cy, R, "#fbf7ea")
    for i in range(12):
        a = i / 12 * 2 * math.pi; L = 0.14 if i % 3 == 0 else 0.08
        line(c, [(cx + math.sin(a) * R * 0.92, cy - math.cos(a) * R * 0.92), (cx + math.sin(a) * R * (0.92 - L), cy - math.cos(a) * R * (0.92 - L))],
             "#2a2a2a", (7 if i % 3 == 0 else 4) * R / 200)
    hands(c, cx, cy, R, hh, mm, wobble=wobble)

def _school(c, t, night=True, light=False, shadow=False, hh=3, mm=7, lit_windows=(), y0=GROUND):
    brick = "#7a2e22" if night else "#b8452f"; trim = "#9aa0b0" if night else "#f2efe6"; roof = "#20263a" if night else "#465676"
    # wings
    for x0 in (60, 660):
        rect(c, x0, y0 - 430, 360, 430, brick); rect(c, x0 - 10, y0 - 440, 380, 18, trim)
        c.move_to(x0 - 20, y0 - 440); c.line_to(x0 + 180, y0 - 560); c.line_to(x0 + 380, y0 - 440); c.close_path(); src(c, roof); c.fill()
        for i in range(3):
            for j in range(2):
                wx, wy = x0 + 40 + i * 110, y0 - 380 + j * 190
                lit = (x0, i, j) in lit_windows
                rect(c, wx - 6, wy - 6, 82, 122, trim); rect(c, wx, wy, 70, 110, "#ffd977" if lit else ("#1c2540" if night else "#9fd0f2"))
                rect(c, wx + 33, wy, 4, 110, trim); rect(c, wx, wy + 53, 70, 4, trim)
    # tower
    tx = 540
    rect(c, tx - 140, y0 - 900, 280, 900, brick); rect(c, tx - 155, y0 - 910, 310, 22, trim)
    c.move_to(tx - 175, y0 - 910); c.line_to(tx, y0 - 1090); c.line_to(tx + 175, y0 - 910); c.close_path(); src(c, roof); c.fill()
    # tower window (light / shadow)
    wy = y0 - 560
    rect(c, tx - 56, wy - 6, 112, 172, trim)
    rect(c, tx - 50, wy, 100, 160, "#ffcf5a" if light else ("#141a2c" if night else "#9fd0f2"))
    if light:
        for k in range(4): circle(c, tx, wy + 80, 90 + 40 * k, (1, 0.8, 0.3, 0.06))
    if shadow:
        circle(c, tx + 5, wy + 55, 26, (0.02, 0.02, 0.03)); rrect(c, tx - 26, wy + 78, 62, 90, 20); src(c, (0.02, 0.02, 0.03)); c.fill()
    # door
    rrect(c, tx - 70, y0 - 220, 140, 220, 10); src(c, "#4a2a14" if night else "#7a4b2a"); c.fill()
    rect(c, tx - 2, y0 - 210, 4, 200, "#2a1608")
    # clock
    clock_face(c, tx, y0 - 735, 105, hh, mm, t, glow=0.8 if night else 0)

@B_("tower_night")
def _(c, t, bt=0, dur=3, light=False, shadow=False, hh=3, mm=7, lit=(), **k):
    grad_bg(c, "#0b1030", "#2a2350"); _stars(c, t); _moon(c, 880, 220)
    rect(c, 0, GROUND, W, H - GROUND, "#1a2a1e"); rect(c, 0, GROUND, W, 14, "#263a2a")
    _school(c, t, True, light, shadow, hh, mm, lit)

@B_("tower_day")
def _(c, t, bt=0, dur=3, hh=9, mm=15, **k):
    grad_bg(c, "#7fc4ff", "#d8f0ff")
    for cx, cy, s in ((200, 260, 1.0), (760, 180, 0.8)):
        x = cx + (t * 12) % 120
        for dx, dy, r in ((0, 0, 50), (50, -20, 60), (100, 0, 50)): circle(c, x + dx * s, cy + dy * s, r * s, (1, 1, 1, 0.9))
    rect(c, 0, GROUND, W, H - GROUND, "#5fa84a"); rect(c, 0, GROUND, W, 14, "#4c8f3a")
    _school(c, t, False, hh=hh, mm=mm)

@B_("clock_close")
def _(c, t, bt=0, dur=3, hh=3, mm=7, stuck=True, night=True, run=0.0, **k):
    grad_bg(c, "#120f24", "#2a1f3d") if night else grad_bg(c, "#6a3324", "#8a4030")
    for i in range(0, W, 90):
        for j in range(0, H, 46):
            rect(c, i + (45 if (j // 46) % 2 else 0), j, 84, 40, (0.5, 0.18, 0.13, 0.35) if night else (0.75, 0.3, 0.2, 0.5))
    m = mm + run * bt
    wob = 0.035 * math.sin(bt * 40) if stuck else 0
    clock_face(c, 540, 900, 380, hh, m, t, wobble=wob, glow=0.6)

@B_("old_photo")
def _(c, t, bt=0, dur=3, year="1907", **k):
    rect(c, 0, 0, W, H, "#1b140f")
    c.save(); c.translate(540, 900); c.rotate(-0.04)
    rect(c, -400, -520, 800, 1040, "#efe2c4")
    rect(c, -350, -470, 700, 800, "#b59a6a")
    grad = cairo.LinearGradient(0, -470, 0, 330); grad.add_color_stop_rgb(0, .82, .72, .52); grad.add_color_stop_rgb(1, .62, .5, .32)
    c.set_source(grad); c.rectangle(-350, -470, 700, 800); c.fill()
    rect(c, -350, 120, 700, 210, "#8a7148")
    rect(c, -40, -230, 80, 360, "#5c4a30")                                # a lone tower in an empty field
    c.move_to(-60, -230); c.line_to(0, -300); c.line_to(60, -230); c.close_path(); src(c, "#4a3a24"); c.fill()
    circle(c, 0, -150, 30, "#e8dcc0"); hands(c, 0, -150, 30, 3, 7, "#3a2a18")
    for i in range(6): stick(c, -250 + i * 100, 300, 0.32, "stand", t, "neutral", col=(0.3, 0.22, 0.12), outline=False)
    text(c, year, 0, 420, 70, "#5a4630", font="DejaVu Serif", weight=0)
    c.restore()
    vignette(c, 0.4)

@B_("clock_shop")
def _(c, t, bt=0, dur=3, **k):
    room(c, "#3b2a20", "#2a1e16")
    r = random.Random(5)
    for i in range(14):
        x, y, R = 90 + (i % 7) * 150, 330 + (i // 7) * 260, r.uniform(45, 70)
        rect(c, x - 4, y - R - 60, 8, 60, "#6b4a2e")
        clock_face(c, x, y, R, 3, 7 + (0 if i % 3 else 1) * math.sin(t * 2) * 0.0, t, rim="#b08a3a")
    rect(c, 0, 1180, W, 40, "#5a3a22")
    prop(c, "lamp_glow", 860, 1180, 0.8, t)

@B_("chalkboard")
def _(c, t, bt=0, dur=3, lines=(), cps=22, lamp=True, **k):
    room(c, "#2b3448", "#1d2232")
    rect(c, 80, 330, 920, 640, "#6b4a2e"); rect(c, 100, 350, 880, 600, "#1f3b2c")
    shown = int(bt * cps); n = 0
    for i, l in enumerate(lines):
        part = l[:max(0, shown - n)]; n += len(l)
        text(c, part, 540, 470 + i * 120, 80, (0.95, 0.95, 0.9, 0.9), font="DejaVu Serif", weight=0)
    for i in range(5): rect(c, 150 + i * 160, 1080, 120, 60, "#7a5a3a")
    if lamp:
        for k_ in range(5): circle(c, 540, 0, 300 + 80 * k_, (1, 0.9, 0.6, 0.04))

@B_("park_night")
def _(c, t, bt=0, dur=3, steps=0, **k):
    steps = min(steps, bt * 3.5)
    grad_bg(c, "#0b1030", "#1f2448"); _stars(c, t, 50, 9, 700); _moon(c, 200, 200, 55)
    rect(c, 0, GROUND - 120, W, H, "#1c3322")
    # fountain
    c.save(); c.translate(540, GROUND - 10)
    c.scale(1, 0.35); circle(c, 0, 0, 300, "#6c7280"); circle(c, 0, 0, 260, "#2a5f8a"); c.restore()
    rect(c, 525, GROUND - 260, 30, 250, "#7c8290")
    c.save(); c.translate(540, GROUND - 260); c.scale(1, 0.3); circle(c, 0, 0, 110, "#7c8290"); c.restore()
    for i in range(6):
        a = (t * 2 + i) % 1.0
        circle(c, 540 + (i - 2.5) * 30 * a, GROUND - 270 - 80 * math.sin(a * math.pi), 6, (0.6, 0.85, 1, 0.8))
    for x in (130, 950): prop(c, "lamp_glow", x, GROUND - 40, 0.8, t)
    # wet footprints
    for i in range(int(steps)):
        fx, fy = 600 + i * 62, GROUND - 40 + (i % 2) * 34 - i * 6
        c.save(); c.translate(fx, fy); c.scale(1, 0.55); circle(c, 0, 0, 22, (0.55, 0.85, 1, 0.9)); c.restore()

@B_("parade")
def _(c, t, bt=0, dur=3, n=24, **k):
    grad_bg(c, "#7fc4ff", "#ffe6a8")
    for k_ in range(10):
        a = k_ / 10 * 2 * math.pi + t * 0.2
        c.move_to(540, 760); c.arc(540, 760, 1400, a, a + 0.17); c.close_path(); src(c, (1, 1, 1, 0.13)); c.fill()
    rect(c, 300, 760, 480, 1160, "#b8452f")
    clock_face(c, 540, 760, 230, 12, 0, t, glow=1.0)
    # tiny figures marching out around the clock, one per neighbor
    for i in range(n):
        p = (bt * 0.25 + i / n) % 1.0
        a = p * 2 * math.pi
        x, y = 540 + math.sin(a) * 300, 760 - math.cos(a) * 300
        stick(c, x, y + 40, 0.22, "walk", t + i, "happy",
              col=[(0.95, 0.55, 0.15), (0.2, 0.5, 0.95), (0.9, 0.3, 0.4), (0.25, 0.7, 0.35)][i % 4], outline=False)

@B_("box_open")
def _(c, t, bt=0, dur=3, **k):
    BGS["office"](c, t, bt=bt, dur=dur)
    rect(c, 0, 0, W, H, (0, 0, 0.05, 0.45))
    x, y = 540, 1150
    op = ease(min(1, max(0, bt - 0.6) / 0.8))
    if op > 0:
        for k_ in range(6): circle(c, x, y - 120, 120 + 60 * k_, (1, 0.85, 0.4, 0.07 * op))
    rrect(c, x - 260, y - 160, 520, 260, 16); src(c, "#6b4122"); c.fill()
    rect(c, x - 260, y - 60, 520, 14, "#c9a14a"); circle(c, x, y - 40, 22, "#c9a14a")
    c.save(); c.translate(x - 260, y - 160); c.rotate(-1.9 * op)
    rrect(c, 0, -70, 520, 70, 14); src(c, "#7c4c28"); c.fill(); rect(c, 0, -20, 520, 10, "#c9a14a")
    c.restore()
