# Sticky Town 3D hype teaser: night, an earthquake, the ground cracks open in the empty town-hall lot,
# and a dark stranger with glowing red eyes rises out of it. 200 followers -> the town changes, 250 -> he is unmasked.
# Uses the platform's own town (STICKY_STATE). No live counts are shown (never invent numbers).
# Run: STICKY_STATE=../state/town3d_ig.json python town3d.py town3d_hype_mystery out.mp4 [frames]
import math
from town3d import stick3d, ez, _lerp
import engine as E
import town3d_daily as D
from town3d_daily import base, henry, RES_LOTS, STATE, span
from town3d_ep1 import v3, FAR, NEAR, HX, HZ

IG = STATE.get('platform') == 'instagram'
FOL = "followers" if IG else "subscribers"
FOLLOW = "Follow" if IG else "Subscribe"
HOUSES = [(x, z, 1.0, 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
SX, SZ = 14.0, -14.0                       # the empty lot in the middle of town (town hall block)
WIDE_CAM, WIDE_TGT = (-6, 26 + span * 0.25, 40), (6, 0, -8)

def shake(cam, amt, tt):
    if amt <= 0: return cam
    return (cam[0] + amt * math.sin(tt * 61), cam[1] + amt * math.sin(tt * 47 + 1), cam[2] + amt * math.sin(tt * 53 + 2))

def stranger(tt, rise=1.0, pose='stand', face=-0.6):
    J = stick3d(SX, SZ, face, pose, tt, s=1.3)
    dy = (1.0 - rise) * 3.2
    return [(j[0], j[1] - dy, j[2]) if i < 13 else j for i, j in enumerate(J)]

def night(cam, tgt, A=None, B=None, crack=0.0, glow=0.0, fog=NEAR, overlay=None, quake=0.0, tt=0.0, fl=None):
    s = base(shake(cam, quake, tt), tgt, A=A, hs=HOUSES, fog=fog)
    s['lots'] = []
    s['night'] = 1.0
    if B is not None: s['B'] = B; s['bdark'] = 1.0
    if crack > 0: s['crack'] = (SX, 0.0, SZ, crack)
    if glow > 0: s['glow'] = (SX, 1.2, SZ, glow)
    if overlay: s['overlay'] = overlay
    if fl: s['fl'] = fl
    return s

def darken(a):
    def d(c, sc, bt, tt): E.rect(c, 0, 0, E.W, E.H, (0, 0, 0, a))
    return d

def red_pulse(c, sc, bt, tt):
    a = 0.10 + 0.08 * math.sin(tt * 6)
    E.rect(c, 0, 0, E.W, E.H, (0.6, 0.0, 0.0, a))

def note(c, sc, bt, tt):
    E.rect(c, 0, 0, E.W, E.H, (0, 0, 0, 0.55))
    p = E.ease_out_back(min(1, bt / 0.35))
    c.save(); c.translate(540, 1000); c.scale(p, p); c.rotate(-0.04)
    E.rrect(c, -380, -330, 760, 660, 18); E.src(c, "#efe6cf"); c.fill()
    for i, (ln, col) in enumerate(((f"At 200 {FOL},", "#2a2a2a"), ("your town changes.", "#2a2a2a"),
                                   ("At 250,", "#8a0f0f"), ("you will see my face.", "#8a0f0f"))):
        if bt > 0.5 + i * 0.9:
            E.text(c, ln, 0, -190 + i * 120, 62, col)
    c.restore()

# ---------------------------------------------------------------- beats
def b1(bt, d, tt):   # a quiet night
    u = ez(bt / d)
    return night(v3((-14, 34 + span * 0.3, 50), WIDE_CAM, u), WIDE_TGT, fog=FAR)

def b2(bt, d, tt):   # earthquake
    q = 0.9 * math.exp(-max(0, bt - 0.1) * 0.6) if bt > 0.1 else 0
    cr = 3.5 * ez((bt - 0.9) / 1.8)
    return night(WIDE_CAM, WIDE_TGT, fog=FAR, quake=q, tt=tt, crack=cr, glow=0.5 * cr / 3.5,
                 overlay=(lambda c, sc, b_, t_: E.rect(c, 0, 0, E.W, E.H, (1, 0.2, 0.1, 0.25 * max(0, math.sin(t_ * 14))))) if bt > 0.1 and bt < 1.4 else None)

def b3(bt, d, tt):   # Henry wakes up scared
    cam = (HX + 0.6, 1.7, HZ + 3.6); tgt = (HX, 1.6, HZ - 0.3)
    return night(cam, tgt, A=henry('shrug', tt), quake=0.12, tt=tt, glow=0.0)

def b4(bt, d, tt):   # fly to the empty lot, the ground cracks open
    u = ez(bt / d)
    cam = v3((HX + 6, 14, HZ + 18), (SX - 9, 7.5, SZ + 13), u); tgt = v3((HX, 1, HZ), (SX, 0.3, SZ), u)
    cr = 7.5 * ez((bt - 0.8) / (d - 0.8))
    return night(cam, tgt, crack=cr, glow=0.6 * cr / 7.5, quake=0.25, tt=tt)

def b5(bt, d, tt):   # something rises out of the crack
    u = ez(bt / d)
    rise = ez((bt - 0.4) / 2.2)
    cam = v3((SX - 7, 4.5, SZ + 10), (SX - 3.2, 2.2, SZ + 6.2), u)
    return night(cam, (SX, 1.6 + rise * 0.6, SZ), B=stranger(tt, rise), crack=7.5, glow=1.0, quake=0.12 * (1 - rise), tt=tt,
                 overlay=red_pulse)

def b6(bt, d, tt):   # close on the eyes
    u = ez(bt / d)
    cam = v3((SX - 2.4, 2.7, SZ + 4.4), (SX - 1.1, 2.75, SZ + 2.1), u)
    return night(cam, (SX, 2.7, SZ), B=stranger(tt), crack=7.5, glow=1.0, overlay=red_pulse)

def b7(bt, d, tt):   # the note
    return night((SX - 6, 3.5, SZ + 9), (SX, 1.8, SZ), B=stranger(tt), crack=7.5, glow=1.0, overlay=note)

def b8(bt, d, tt):   # 200: the whole town changes
    u = ez(bt / d)
    cam = v3((SX - 10, 9, SZ + 15), (-10, 40 + span * 0.3, 44), u); tgt = v3((SX, 1, SZ), (4, 0, -8), u)
    return night(cam, tgt, B=stranger(tt), crack=7.5 + 6 * u, glow=1.4, quake=0.5 * math.exp(-bt * 0.9) if bt > 1.6 else 0, tt=tt,
                 fog=FAR, overlay=red_pulse)

def b9(bt, d, tt):   # 250: who is he?
    u = ez(bt / d)
    cam = v3((SX - 4.5, 2.2, SZ + 7.5), (SX - 2.6, 2.6, SZ + 4.4), u)
    return night(cam, (SX, 2.4, SZ), B=stranger(tt, pose='point', face=-0.55), crack=9, glow=1.2, overlay=red_pulse)

def b10(bt, d, tt):  # "See you at two fifty."
    cam = (SX - 0.9, 2.75, SZ + 1.75)
    return night(cam, (SX, 2.72, SZ), B=stranger(tt), crack=9, glow=1.3, fl=1.6, overlay=darken(0.15))

def b11(bt, d, tt):  # CTA: Henry looks at the red glow far away
    u = ez(bt / d)
    cam = v3((HX - 2.6, 3.0, HZ + 3.2), (HX - 4.2, 5.0, HZ + 5.0), u)
    return night(cam, (SX, 0.5, SZ), A=stick3d(HX, HZ, 2.41, 'shrug', tt), B=stranger(tt, face=-0.73), crack=9, glow=1.3)

def hud_q(c, story):
    E.rrect(c, 640, 92, 400, 56, 14); E.src(c, (0.05, 0.05, 0.07, 0.85)); c.fill()
    E.text(c, "POPULATION: ???", 840, 120, 30, "#ff3b3b")

beats = [
    dict(say="It was a quiet night in Sticky Town.", scene=b1, sfx=[("tick", 0.2, 0.3)], tension=0, min=2.6),
    dict(say="Then... the ground started shaking.", title="EARTHQUAKE!", title_at=0.3, scene=b2,
         sfx=[("boom", 0.1, 0.9), ("boom", 0.9, 0.7), ("riser", 0.0, 0.4)], tension=2, flash=True, min=3.2),
    dict(say=[('henry', "What is happening?!")], scene=b3, sfx=[("boom", 0.2, 0.5)], tension=2, min=2.0),
    dict(say="In the empty lot in the middle of town, the ground cracked open.", title="THE GROUND CRACKED OPEN",
         scene=b4, sfx=[("scratch", 0.8, 0.7), ("boom", 1.6, 0.7)], tension=2, min=4.2),
    dict(say="And something... came to Sticky Town.", title="SOMETHING CAME TO STICKY TOWN", title_at=1.6, scene=b5,
         sfx=[("heartbeat", 0.0, 0.8), ("riser", 0.2, 0.6), ("boom", 2.4, 0.9)], tension=2, drop=True, min=4.2),
    dict(say="No name. No face. Nobody knows who he is.", title="WHO IS HE?", scene=b6,
         sfx=[("heartbeat", 0.0, 0.7)], tension=2, min=3.2),
    dict(say="He left one message.", scene=b7, sfx=[("scratch", 0.3, 0.5)], tension=1, nocap=True, min=4.4),
    dict(say=f"At two hundred {FOL}, Sticky Town changes. Forever.", title=f"200 {FOL.upper()} = THE TOWN CHANGES",
         scene=b8, sfx=[("riser", 0.0, 0.7), ("boom", 1.6, 0.9)], tension=2, min=3.8),
    dict(say="And at two hundred and fifty... we find out who he is.", title="250 = THE MASK COMES OFF", scene=b9,
         sfx=[("heartbeat", 0.0, 0.6), ("boom", 2.2, 0.8)], tension=2, flash=True, min=3.6),
    dict(say=[('x', "See you at two fifty.")], scene=b10, sfx=[("hiss", 0.0, 0.5)], tension=2, min=2.2),
    dict(say=f"{FOLLOW} now, and comment who you think he is.", title="WHO IS HE? COMMENT!", scene=b11,
         tension=1, post=1.2, min=4.0),
]

STORY = dict(slug=f"town3d_hype_mystery_{'ig' if IG else 'yt'}", mood="thriller", tag="STICKY TOWN", speed=1.15,
             music_gain=0.6, population=0, hud_fn=hud_q,
             voices={'n': 'bm_george', 'henry': 'am_michael', 'x': 'am_fenrir'}, beats=beats)
