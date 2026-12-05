# Week 4 Sticky Facts (09:00, 6.12-12.12). Real, checkable facts; each ends with a comment prompt.
import math
from engine import *

ME = {'acc': {'cap': '#f28c28'}}            # Henry hosts the facts
def h(x=540, pose='point', face='grin', **k): return dict(c='me', x=x, pose=pose, face=face, **k)

def popin(bt, at=0.0, d=0.35): return max(0.0, ease_out_back(min(1, max(0, bt - at) / d))) if bt >= at else 0.0

def _sc(c, x, y, s):
    s = max(s, 0.001)
    c.save(); c.translate(x, y); c.scale(s, s)

# ---------------------------------------------------------------- drawings
def octopus(hearts=0, blue=False):
    def d(c, tt, bt, dur):
        p = popin(bt); _sc(c, 540, 900, p * (1 + 0.02 * math.sin(tt * 3)))
        body = "#c0567a"
        for i in range(8):
            a = -0.2 + i * 0.48
            pts = [(math.cos(a) * 120 * k / 6 + 40 * math.sin(tt * 3 + i + k) * k / 6, 120 + k * 50) for k in range(7)]
            c.move_to(math.cos(a) * 60, 120)
            for x, y in pts: c.line_to(x * 2.2 - 0, y)
            src(c, body); c.set_line_width(34); c.set_line_cap(1); c.stroke()
        c.save(); c.scale(1, 1.15); circle(c, 0, -40, 190, body); c.restore()
        for dx in (-70, 70): circle(c, dx, 20, 34, "#ffffff"); circle(c, dx + 6, 26, 16, "#111111")
        for i in range(hearts):
            hx, hy = (-90, -120) if i == 0 else (90, -120) if i == 1 else (0, -30)
            s = 1 + 0.12 * max(0, math.sin(tt * 8 + i))
            c.save(); c.translate(hx, hy - 20); c.scale(s * 1.6, s * 1.6)
            c.move_to(0, 12); c.curve_to(-26, -6, -14, -28, 0, -14); c.curve_to(14, -28, 26, -6, 0, 12)
            src(c, "#2f7cf6" if blue else "#ff2a4a"); c.fill(); c.restore()
        c.restore()
    return d

def planets(show_day=False, show_year=False):
    def d(c, tt, bt, dur):
        circle(c, 540, 950, 110, "#ffcf3a")
        for k in range(4): circle(c, 540, 950, 110 + 30 * k, (1, 0.8, 0.2, 0.08))
        src(c, (1, 1, 1, 0.25)); c.set_line_width(3); c.arc(540, 950, 330, 0, 2 * math.pi); c.stroke()
        a = bt * 1.2
        vx, vy = 540 + math.cos(a) * 330, 950 + math.sin(a) * 330
        circle(c, vx, vy, 70, "#e8b86a")
        c.save(); c.translate(vx, vy); c.rotate(-bt * 0.25)
        line(c, [(0, -70), (0, 70)], (0.4, 0.25, 0.1, 0.7), 5); c.restore()
        text(c, "VENUS", vx, vy + 110, 40, "#ffffff")
        if show_day: text(c, "1 DAY = 243 EARTH DAYS", 540, 1430, 54, "#ffe600")
        if show_year: text(c, "1 YEAR = 225 EARTH DAYS", 540, 1520, 54, "#7fd3ff")
    return d

def fruit(which):
    def d(c, tt, bt, dur):
        if which in ('banana', 'both'):
            p = popin(bt); x = 330 if which == 'both' else 540
            _sc(c, x, 950, p * 1.3); c.rotate(-0.5)
            c.move_to(-180, 0); c.curve_to(-120, 160, 120, 160, 180, 0); c.curve_to(110, 80, -110, 80, -180, 0)
            src(c, "#ffd93b"); c.fill_preserve(); src(c, "#8a6a10"); c.set_line_width(6); c.stroke()
            circle(c, 180, 0, 12, "#5a3a10"); c.restore()
            text(c, "BERRY!", x, 1220, 56, "#27ae60")
        if which in ('strawberry', 'both'):
            p = popin(bt, 0.2); x = 760 if which == 'both' else 540
            _sc(c, x, 950, p * 1.3)
            c.move_to(0, 170); c.curve_to(-170, 40, -150, -120, 0, -110); c.curve_to(150, -120, 170, 40, 0, 170)
            src(c, "#e8243a"); c.fill()
            for i in range(14):
                sx, sy = -90 + (i % 4) * 60 + (30 if (i // 4) % 2 else 0), -60 + (i // 4) * 55
                circle(c, sx, sy, 8, "#ffe27a")
            for a in (-0.8, -0.3, 0.2, 0.7):
                c.move_to(0, -110); c.line_to(math.sin(a) * 90, -110 - math.cos(a) * 40); c.line_to(math.sin(a + 0.25) * 60, -100)
                src(c, "#2f9e44"); c.fill()
            c.restore()
            text(c, "NOT A BERRY", x, 1220, 56, "#ff3b3b")
    return d

def wombat(cubes=0):
    def d(c, tt, bt, dur):
        p = popin(bt); _sc(c, 420, 1050, p)
        c.save(); c.scale(1.3, 0.85); circle(c, 0, 0, 200, "#8a6a4a"); c.restore()
        circle(c, 230, -60, 110, "#8a6a4a"); circle(c, 280, -90, 16, "#111111"); circle(c, 330, -40, 22, "#3a2a1a")
        for ex in (180, 240): circle(c, ex, -160, 30, "#7a5a3a")
        for lx in (-150, -60, 60, 150): rrect(c, lx - 28, 130, 56, 80, 20); src(c, "#6e5236"); c.fill()
        c.restore()
        for i in range(cubes):
            q = popin(bt, 0.3 + i * 0.25)
            if q <= 0: continue
            x, y, s = 700 + (i % 3) * 110, 1150 - (i // 3) * 100, 80 * q
            rect(c, x - s / 2, y - s / 2, s, s, "#5a3e22"); rect(c, x - s / 2, y - s / 2, s, s * 0.22, "#6e4e2c")
            src(c, (0, 0, 0, 0.35)); c.set_line_width(3); c.rectangle(x - s / 2, y - s / 2, s, s); c.stroke()
    return d

def otters(hold=True):
    def d(c, tt, bt, dur):
        for i in range(0, W, 60):
            y = 1100 + 18 * math.sin(i * 0.02 + tt * 2)
            rect(c, i, y, 60, H - y, "#1d6fa5")
        for k, ox in enumerate((360, 720)):
            y = 1080 + 14 * math.sin(tt * 2 + k)
            c.save(); c.translate(ox, y); c.rotate(0.06 * math.sin(tt + k))
            c.save(); c.scale(1.6, 0.6); circle(c, 0, 0, 120, "#6b4a32"); c.restore()
            circle(c, -170 if k == 0 else 170, -40, 70, "#6b4a32"); circle(c, -170 if k == 0 else 170, -30, 40, "#d9c3a5")
            circle(c, (-190 if k == 0 else 190), -60, 9, "#111111")
            c.restore()
        if hold:
            src(c, "#6b4a32"); c.set_line_width(26); c.set_line_cap(1)
            c.move_to(470, 1060); c.curve_to(520, 1010, 560, 1010, 610, 1060); c.stroke()
            s = 1 + 0.1 * math.sin(tt * 6)
            c.save(); c.translate(540, 940); c.scale(s * 2, s * 2)
            c.move_to(0, 12); c.curve_to(-26, -6, -14, -28, 0, -14); c.curve_to(14, -28, 26, -6, 0, 12); src(c, "#ff4f7b"); c.fill(); c.restore()
    return d

def honey(years=False):
    def d(c, tt, bt, dur):
        p = popin(bt); _sc(c, 540, 1000, p * 1.2)
        rrect(c, -170, -200, 340, 380, 60); src(c, "#e9a21a"); c.fill()
        rrect(c, -150, -180, 80, 320, 40); src(c, (1, 1, 1, 0.25)); c.fill()
        rrect(c, -190, -260, 380, 80, 20); src(c, "#8a5a2a"); c.fill()
        rrect(c, -120, -60, 240, 120, 16); src(c, "#fff4d6"); c.fill()
        text(c, "HONEY", 0, 0, 52, "#8a5a2a")
        c.restore()
        if years:
            q = popin(bt, 0.6)
            if q > 0:
                _sc(c, 540, 1420, q); rrect(c, -330, -60, 660, 120, 30); src(c, "#111111"); c.fill()
                text(c, "3,000+ YEARS OLD", 0, 0, 58, "#ffe600"); c.restore()
    return d

def timeline(stage=2):
    def d(c, tt, bt, dur):
        line(c, [(110, 1300), (970, 1300)], "#ffffff", 8)
        marks = [(250, "450M", "SHARKS", "#2f7cf6"), (560, "385M", "TREES", "#27ae60"), (900, "TODAY", "YOU", "#ffe600")]
        for i, (x, yr, lab, col) in enumerate(marks[:stage]):
            q = popin(bt, 0.25 * i)
            if q <= 0: continue
            circle(c, x, 1300, 20 * q, col); text(c, yr, x, 1380, 44, "#ffffff"); text(c, lab, x, 1440, 40, col)
            _sc(c, x, 1150, q)
            if lab == "SHARKS":
                c.move_to(-120, 0); c.curve_to(-60, -60, 60, -50, 120, 0); c.curve_to(60, 40, -60, 40, -120, 0); src(c, "#6c8fb3"); c.fill()
                c.move_to(-10, -40); c.line_to(20, -100); c.line_to(40, -38); src(c, "#6c8fb3"); c.fill()
                c.move_to(-120, 0); c.line_to(-170, -50); c.line_to(-160, 40); src(c, "#6c8fb3"); c.fill()
                circle(c, 80, -10, 7, "#111111")
            elif lab == "TREES":
                rect(c, -14, -40, 28, 90, "#6b4a2e"); circle(c, 0, -90, 70, "#2f9e44"); circle(c, -40, -60, 50, "#2f9e44"); circle(c, 40, -60, 50, "#2f9e44")
            c.restore()
    return d

# ---------------------------------------------------------------- the 7 facts
def story(slug, beats):
    return dict(slug=slug, mood="comedy", tag="STICKY FACTS", speed=1.07, voices={'n': 'af_heart'}, chars={'me': ME}, beats=beats)

FACTS = {}
FACTS['octopus'] = story("fact_octopus", [
    dict(say="How many hearts does an octopus have?", title="HOW MANY HEARTS?", bg="rays", bgk=dict(col="#0d2a40", col2="#123a58"), draw=octopus(0),
         sfx=[("boing", 0.3, 0.5)], tension=1),
    dict(say="One? Nope. Three!", title="THREE HEARTS!", bg="rays", bgk=dict(col="#0d2a40", col2="#123a58"), draw=octopus(3),
         sfx=[("pop", 0.6), ("pop", 0.8), ("pop", 1.0)], shake=6, tension=2),
    dict(say="Two hearts pump blood through the gills. The third pumps it to the rest of the body.", bg="rays",
         bgk=dict(col="#0d2a40", col2="#123a58"), draw=octopus(3), tension=1),
    dict(say="And their blood isn't red. It's blue!", title="BLUE BLOOD", bg="rays", bgk=dict(col="#0d2a40", col2="#123a58"), draw=octopus(3, True),
         sfx=[("ding", 0.6, 0.5)], tension=1),
    dict(say="Here's the wild part. When an octopus swims, the body heart stops beating.", title="IT STOPS?!", bg="rays",
         bgk=dict(col="#2a0d18", col2="#40122a"), draw=octopus(2, True), sfx=[("heartbeat", 0.2, 0.6)], tension=2),
    dict(say="That's why octopuses would rather crawl than swim. Swimming wears them out!", bg="living",
         actors=[h(540, 'shock', 'shock')], tension=1),
    dict(say="If you had three hearts, what would you do with the extra two? Comment below!", title="3 HEARTS = ?", bg="rays",
         actors=[h(540, 'point', 'grin')], tension=1, min=3.5),
])
FACTS['venus'] = story("fact_venus", [
    dict(say="On one planet, a day is longer than a year.", title="A DAY > A YEAR?", bg="rays", bgk=dict(col="#14151d", col2="#1d1f2b"),
         draw=planets(), sfx=[("whoosh", 0.2, 0.5)], tension=1),
    dict(say="That planet is Venus.", title="VENUS", bg="rays", bgk=dict(col="#14151d", col2="#1d1f2b"), draw=planets(), tension=1),
    dict(say="Venus spins so slowly that one full turn takes two hundred and forty three Earth days.", bg="rays",
         bgk=dict(col="#14151d", col2="#1d1f2b"), draw=planets(show_day=True), tension=2),
    dict(say="But it goes around the Sun in just two hundred and twenty five.", bg="rays", bgk=dict(col="#14151d", col2="#1d1f2b"),
         draw=planets(True, True), sfx=[("ding", 0.6, 0.5)], tension=2),
    dict(say="So your birthday would come before the day ends!", title="BIRTHDAY FIRST!", bg="party", actors=[h(540, 'cheer', 'happy')],
         props=[("cake", 820, 1500, 0.9)], sfx=[("pop", 0.3)], tension=1),
    dict(say="And Venus spins backwards. The Sun rises in the west!", title="SUNRISE IN THE WEST", bg="rays",
         bgk=dict(col="#3a1a05", col2="#5a2a08"), actors=[h(540, 'shrug', 'shock')], tension=1),
    dict(say="Would you rather live one day on Venus, or one year? Comment day or year!", title="DAY OR YEAR?", bg="rays",
         actors=[h(540, 'point', 'grin')], tension=1, min=3.5),
])
FACTS['banana'] = story("fact_banana", [
    dict(say="Quick question. Is a banana a berry?", title="IS A BANANA A BERRY?", bg="rays", bgk=dict(col="#2a2a05", col2="#3a3a08"),
         draw=fruit('banana'), tension=1),
    dict(say="Yes! To a scientist, a banana is a berry.", title="YES!", bg="rays", bgk=dict(col="#0d2a14", col2="#123a1c"), draw=fruit('banana'),
         sfx=[("ding", 0.3, 0.5)], tension=1),
    dict(say="A berry grows from one flower with one ovary, and keeps its seeds inside. Bananas do exactly that.", bg="rays",
         bgk=dict(col="#0d2a14", col2="#123a1c"), draw=fruit('banana'), tension=1),
    dict(say="But a strawberry? Not a berry at all.", title="NOT A BERRY?!", bg="rays", bgk=dict(col="#2a0d10", col2="#3a1218"), draw=fruit('both'),
         sfx=[("boing", 0.3, 0.5)], shake=5, tension=2),
    dict(say="Its seeds are on the outside. And each tiny seed is actually its own little fruit.", bg="rays", bgk=dict(col="#2a0d10", col2="#3a1218"),
         draw=fruit('strawberry'), tension=1),
    dict(say="Which means botanists and fruit stands have been arguing for years.", bg="store_in", actors=[h(540, 'facepalm', 'grumpy')], tension=1),
    dict(say="Which fruit surprised you more? Comment banana or strawberry!", title="BANANA OR STRAWBERRY?", bg="rays",
         actors=[h(540, 'point', 'grin')], tension=1, min=3.5),
])
FACTS['wombat'] = story("fact_wombat", [
    dict(say="This animal does something no other animal does.", title="MEET THE WOMBAT", bg="street_day", draw=wombat(0), tension=1),
    dict(say="Its poop comes out... in cubes.", title="CUBE POOP!", bg="street_day", draw=wombat(6), sfx=[("pop", 0.3), ("pop", 0.55), ("pop", 0.8)],
         shake=5, tension=2),
    dict(say="Yes. Little brown dice.", bg="street_day", draw=wombat(6), actors=[dict(c='me', x=860, pose='facepalm', face='grumpy', s=0.8)], tension=1),
    dict(say="Scientists found out why. Parts of the wombat's gut are stiff and parts are soft, and that squeezes the poop into corners.",
         title="HOW?!", bg="office", actors=[h(380, 'think', 'neutral'), dict(x=740, pose='point', face='happy', dir=-1, acc={'glasses': 1}, col='#8899aa')], tension=1),
    dict(say="And cubes have a bonus. They don't roll away.", title="THEY DON'T ROLL", bg="street_day", draw=wombat(3), sfx=[("ding", 0.4, 0.5)], tension=1),
    dict(say="Wombats stack them on rocks and logs, like little signs that say: this spot is mine.", bg="street_day", draw=wombat(6), tension=1),
    dict(say="Rate this fact from one to ten in the comments!", title="RATE IT 1-10", bg="rays", actors=[h(540, 'point', 'grin')], tension=1, min=3.2),
])
FACTS['otters'] = story("fact_otters", [
    dict(say="Sea otters sleep floating on the water.", title="SLEEPING ON WATER", bg="rays", bgk=dict(col="#0d2a40", col2="#123a58"), draw=otters(False), tension=0),
    dict(say="But if they fall asleep, the waves could carry them away.", title="THE PROBLEM", bg="rays", bgk=dict(col="#0d2a40", col2="#123a58"),
         draw=otters(False), sfx=[("whoosh", 0.4, 0.5)], tension=2),
    dict(say="So what do they do? They hold hands.", title="THEY HOLD HANDS", bg="rays", bgk=dict(col="#0d2a40", col2="#123a58"), draw=otters(True),
         sfx=[("ding", 0.5, 0.5)], tension=0, drop=True),
    dict(say="Holding paws keeps them together while they sleep.", bg="rays", bgk=dict(col="#0d2a40", col2="#123a58"), draw=otters(True), tension=0),
    dict(say="Some even wrap themselves in seaweed, like a blanket that keeps them from drifting.", bg="rays", bgk=dict(col="#0d3a2a", col2="#125a3a"),
         draw=otters(True), tension=0),
    dict(say="A group of floating otters is called a raft.", title="A RAFT", bg="rays", bgk=dict(col="#0d2a40", col2="#123a58"), draw=otters(True), tension=0),
    dict(say="Tag the person you'd hold hands with so you don't float away!", title="TAG THEM", bg="rays", actors=[h(540, 'point', 'happy')], tension=0, min=3.4),
])
FACTS['honey'] = story("fact_honey", [
    dict(say="There's one food that basically never goes bad.", title="IT NEVER SPOILS", bg="kitchen_night", draw=honey(), tension=1),
    dict(say="Honey.", title="HONEY", bg="rays", bgk=dict(col="#3a2a05", col2="#5a3a08"), draw=honey(), sfx=[("ding", 0.2, 0.5)], tension=1),
    dict(say="Archaeologists found pots of honey in ancient Egyptian tombs. More than three thousand years old.", bg="rays",
         bgk=dict(col="#3a2a05", col2="#5a3a08"), draw=honey(True), sfx=[("boom", 0.6, 0.4)], tension=2),
    dict(say="And it was still preserved.", title="STILL GOOD?!", bg="rays", bgk=dict(col="#3a2a05", col2="#5a3a08"), draw=honey(True), shake=5, tension=2),
    dict(say="Why? Honey has almost no water, and it's very acidic. Germs can't survive in it.", bg="office", actors=[h(540, 'think', 'neutral')], tension=1),
    dict(say="Bees even add an enzyme that makes a tiny bit of hydrogen peroxide. A natural germ killer.", title="BEE POWER", bg="rays",
         bgk=dict(col="#3a2a05", col2="#5a3a08"), draw=honey(), tension=1),
    dict(say="Just keep the lid closed, so it stays dry. Honey, yes or no? Comment below!", title="HONEY: YES OR NO?", bg="rays",
         actors=[h(540, 'point', 'grin')], tension=1, min=3.5),
])
FACTS['sharks'] = story("fact_sharks", [
    dict(say="Sharks are older than trees.", title="OLDER THAN TREES?!", bg="rays", bgk=dict(col="#0d2a40", col2="#123a58"), draw=timeline(1),
         sfx=[("boom", 0.4, 0.4)], tension=2),
    dict(say="The first sharks swam in the ocean about four hundred and fifty million years ago.", bg="rays", bgk=dict(col="#0d2a40", col2="#123a58"),
         draw=timeline(1), tension=1),
    dict(say="The first real trees? About three hundred and eighty five million years ago.", bg="rays", bgk=dict(col="#0d2a40", col2="#123a58"),
         draw=timeline(2), sfx=[("pop", 0.5)], tension=1),
    dict(say="So sharks had sixty million years of swimming before there was a single forest.", title="60 MILLION YEARS", bg="rays",
         bgk=dict(col="#0d2a40", col2="#123a58"), draw=timeline(2), tension=2),
    dict(say="They even survived the asteroid that wiped out the dinosaurs.", title="THEY SURVIVED", bg="rays", bgk=dict(col="#3a1405", col2="#5a1f08"),
         actors=[h(540, 'shock', 'shock')], sfx=[("boom", 0.3, 0.6)], shake=8, tension=2),
    dict(say="And we only showed up at the very end.", bg="rays", bgk=dict(col="#0d2a40", col2="#123a58"), draw=timeline(3), tension=1),
    dict(say="What's the oldest thing in your house? Comment below!", title="OLDEST THING YOU OWN?", bg="rays", actors=[h(540, 'point', 'grin')], tension=1, min=3.4),
])
ORDER = ['octopus', 'venus', 'banana', 'wombat', 'otters', 'honey', 'sharks']
