# Sticky Town hype teaser: a mysterious stickman is coming.
# 200 followers -> something in the town changes; 250 -> the stranger is unmasked.
# HYPE_PLATFORM=yt|ig switches "Subscribe/subscribers" vs "Follow/followers". No live counts are shown (never invent numbers).
import os
from engine import *
import cairo

IG = os.environ.get('HYPE_PLATFORM', 'ig') == 'ig'
FOL = "followers" if IG else "subscribers"
FOLLOW = "Follow" if IG else "Subscribe"

HENRY = {'acc': {'cap': '#f28c28'}}

@P_("stranger")   # hooded stickman, all black, two glowing eyes (no white head showing through)
def _(c, x, y, s, t, alpha=1.0, eyes=True, glow="#ff2a2a"):
    K = (0.01, 0.01, 0.02)
    c.push_group()
    stick(c, x, y, s, "stand", t, "neutral", dir=-1, outline=False, col=K)
    hx, hy = x - 4 * s, y - 470 * s
    circle(c, hx, hy, 78 * s, K)                                   # hood covers the whole head
    c.move_to(hx - 78 * s, hy); c.line_to(hx - 95 * s, hy + 150 * s); c.line_to(hx + 95 * s, hy + 150 * s); c.line_to(hx + 78 * s, hy)
    src(c, K); c.fill()                                            # cloak shoulders
    rrect(c, x - 62 * s, y - 360 * s, 124 * s, 230 * s, 34 * s); src(c, K); c.fill()
    if eyes:
        blink = 0.15 if (t % 3.1) < 0.12 else 1.0
        for dx in (-22, 18):
            g = cairo.RadialGradient(hx + dx * s, hy, 0, hx + dx * s, hy, 30 * s)
            col = hexc(glow); g.add_color_stop_rgba(0, col[0], col[1], col[2], 0.9); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
            c.set_source(g); c.paint()
            c.save(); c.translate(hx + dx * s, hy); c.scale(1, blink); circle(c, 0, 0, 8 * s, (1, 0.85, 0.85)); c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(alpha)

def walk_in(x0, x1, d):
    return lambda bt: x0 + (x1 - x0) * min(1.0, bt / d)

def breathe(s0, s1, d):
    return lambda bt: s0 + (s1 - s0) * min(1.0, bt / d)

STORY = dict(
    slug=f"town_hype_mystery_{'ig' if IG else 'yt'}", mood="thriller", tag="STICKY TOWN", speed=1.2,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'x': 'am_fenrir'},
    chars={'henry': HENRY},
    beats=[
        dict(say="Something is coming to Sticky Town.", title="SOMETHING IS COMING...", bg="dark", cut_black=True,
             props=[("stranger", 540, 1450, 0.9, dict(alpha=lambda bt: min(1, bt / 1.6)))],
             sfx=[("heartbeat", 0.0, 0.7), ("boom", 0.2, 0.5)], tension=2, min=2.6),
        dict(say="Last night, a stranger walked into town. No name. No face. No house.", title="A STRANGER ARRIVED",
             bg="street_day", dark_overlay=0.72, props=[("lamp_glow", 760, 1300, 0.9),
                                                         ("stranger", walk_in(1200, 700, 2.4), 1500, 0.9)],
             sfx=[("creak", 0.1, 0.5), ("whoosh", 1.2, 0.4)], tension=2, min=3.8),
        dict(say=[('henry', "Hey... who are you?")], bg="hall_out", dark_overlay=0.45,
             actors=[dict(c='henry', x=300, pose='scared', face='worried', s=1.1)],
             props=[("stranger", 820, 1500, 1.0)], sfx=[("heartbeat", 0.2, 0.6)], tension=2, min=2.2),
        dict(say="He didn't answer. He just pointed at the empty lot in the middle of town.", title="HE JUST POINTED...",
             bg="cctv", props=[("stranger", 620, 1450, 0.8)], sfx=[("buzz", 0.1, 0.4)], tension=2, min=3.4),
        dict(say="And he left a note.", title="THE NOTE", bg="note",
             bgk=dict(lines=(f"At 200 {FOL},", "your town changes.", f"At 250,", "you will see my face.")),
             sfx=[("scratch", 0.2, 0.5)], tension=1, min=4.6),
        dict(say=f"At two hundred {FOL}, something in Sticky Town changes. Forever.", title=f"200 {FOL.upper()} = SURPRISE",
             bg="rays", bgk=dict(col="#1a0606", col2="#3a0d0d"),
             props=[("stranger", 540, 1500, 0.95)],
             sfx=[("riser", 0.0, 0.7), ("boom", 2.2, 0.7)], shake=8, tension=2, drop=True, min=3.6),
        dict(say=f"And at two hundred and fifty... the mask comes off.", title=f"250 = WHO IS HE?",
             bg="dark", props=[("stranger", 540, 1700, 1.45)],
             sfx=[("heartbeat", 0.0, 0.6), ("boom", 2.0, 0.8)], flash=True, shake=10, tension=2, min=3.4),
        dict(say=[('x', "See you at two fifty.")], bg="dark",
             props=[("stranger", 540, 1900, 2.2)], sfx=[("hiss", 0.0, 0.4)], tension=2, vig=0.8, min=2.0),
        dict(say=f"{FOLLOW} and comment who you think he is. Let's unmask him together.",
             title="WHO IS HE? COMMENT!", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=330, pose='think', face='worried')],
             props=[("stranger", 790, 1500, 0.95, dict(eyes=True))], tension=1, post=1.2, min=4.2),
    ])
