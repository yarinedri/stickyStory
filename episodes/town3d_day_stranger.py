# Sticky Town daily growth episode WITH the stranger event (3D).
# A normal day starts -> darkness falls over the whole town (top-down shots) -> earthquake -> the ground cracks in the
# empty town-hall lot -> a dark stranger with red eyes rises -> note "At 250 you will see my face" -> daylight comes back,
# he is still standing there -> the normal daily update (real counts from the state file) -> next goal -> CTA.
# Only 250 matters: nothing happens before 250 (no 200 surprise).
# Run: STICKY_STATE=../state/town3d_ig.json python town3d.py town3d_day_stranger out.mp4 [frames]
import math
from town3d import stick3d, ez, _lerp
import engine as E
import town3d_daily as D
from town3d_daily import base, henry, RES_LOTS, STATE, span, DAY, MID_CAM, MID_TGT, henry_tag
from town3d_ep1 import v3, FAR, NEAR, HX, HZ, CLOSE_CAM, CLOSE_TGT
from town3d_hype_mystery import SX, SZ, shake, stranger, red_pulse, darken

IG = STATE.get('platform') == 'instagram'
FOL = "followers" if IG else "subscribers"
FOLLOW = "Follow" if IG else "Subscribe"
HOUSES = [(x, z, 1.0, 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
_pts = [(-2.5, 2.5)] + RES_LOTS
CX = sum(p[0] for p in _pts) / len(_pts); CZ = sum(p[1] for p in _pts) / len(_pts)
WIDE_CAM, WIDE_TGT = (-6, 26 + span * 0.25, 40), (6, 0, -8)

def sc_(cam, tgt, n=1.0, A=None, B=None, crack=0.0, glow=0.0, fog=NEAR, overlay=None, quake=0.0, tt=0.0, fl=None, labels=None):
    s = base(shake(cam, quake, tt), tgt, A=A, hs=HOUSES, fog=fog, labels=labels)
    s['lots'] = []
    s['night'] = max(0.0, min(1.0, n))
    if B is not None: s['B'] = B; s['bdark'] = 1.0
    if crack > 0: s['crack'] = (SX, 0.0, SZ, crack)
    if glow > 0: s['glow'] = (SX, 1.2, SZ, glow * s['night'])
    if overlay: s['overlay'] = overlay
    if fl: s['fl'] = fl
    return s

def with_stranger(scene):
    """A normal daily scene, but the stranger now stands in the empty lot (daylight, cracks cooled down)."""
    def f(bt, d, tt):
        s = scene(bt, d, tt)
        s['B'] = stranger(tt); s['bdark'] = 1.0; s['crack'] = (SX, 0.0, SZ, 9.0)
        return s
    return f

def note250(c, sc, bt, tt):
    E.rect(c, 0, 0, E.W, E.H, (0, 0, 0, 0.55))
    p = E.ease_out_back(min(1, bt / 0.35))
    c.save(); c.translate(540, 1000); c.scale(p, p); c.rotate(-0.04)
    E.rrect(c, -380, -260, 760, 520, 18); E.src(c, "#efe6cf"); c.fill()
    for i, (ln, col) in enumerate(((f"At 250 {FOL},", "#2a2a2a"), ("you will see my face.", "#8a0f0f"))):
        if bt > 0.5 + i * 1.0:
            E.text(c, ln, 0, -60 + i * 130, 68, col)
    c.restore()

# ---------------------------------------------------------------- the event
def e1(bt, d, tt):   # right after "day 8": the darkness falls on Henry, in the same close shot
    u = ez(bt / d)
    cam = v3(CLOSE_CAM, (HX + 0.5, 1.55, HZ + 3.6), u)
    return sc_(cam, CLOSE_TGT, n=ez((bt - 0.2) / (d * 0.7)), A=henry('stand' if bt < 0.6 else 'shrug', tt))

def e2(bt, d, tt):   # close-up from above on Henry, rising until the whole town is dark
    u = ez(bt / d)
    cam = (_lerp(HX + 0.3, CX, u), 10 * ((62 + span) / 10) ** u, _lerp(HZ + 5, CZ + 6, u))
    tgt = v3((HX, 0.5, HZ - 0.5), (CX, 0, CZ), u)
    return sc_(cam, tgt, n=1.0, A=stick3d(HX, HZ, 0.0, 'shrug', tt), fog=FAR)

def e3(bt, d, tt):   # earthquake
    q = 0.9 * math.exp(-max(0, bt - 0.1) * 0.6) if bt > 0.1 else 0
    cr = 3.5 * ez((bt - 0.9) / 1.8)
    ov = (lambda c, sc, b_, t_: E.rect(c, 0, 0, E.W, E.H, (1, 0.2, 0.1, 0.25 * max(0, math.sin(t_ * 14))))) if 0.1 < bt < 1.4 else None
    return sc_(WIDE_CAM, WIDE_TGT, fog=FAR, quake=q, tt=tt, crack=cr, glow=0.5 * cr / 3.5, overlay=ov)

def e4(bt, d, tt):   # Henry scared
    return sc_((HX + 0.6, 1.7, HZ + 3.6), (HX, 1.6, HZ - 0.3), A=henry('shrug', tt), quake=0.12, tt=tt)

def e5(bt, d, tt):   # fly to the empty lot, the ground cracks open
    u = ez(bt / d)
    cam = v3((HX + 6, 14, HZ + 18), (SX - 9, 7.5, SZ + 13), u); tgt = v3((HX, 1, HZ), (SX, 0.3, SZ), u)
    cr = 7.5 * ez((bt - 0.8) / (d - 0.8))
    return sc_(cam, tgt, crack=cr, glow=0.6 * cr / 7.5, quake=0.25, tt=tt)

def e6(bt, d, tt):   # he rises
    u = ez(bt / d); rise = ez((bt - 0.4) / 2.2)
    cam = v3((SX - 7, 4.5, SZ + 10), (SX - 3.2, 2.2, SZ + 6.2), u)
    return sc_(cam, (SX, 1.6 + rise * 0.6, SZ), B=stranger(tt, rise), crack=7.5, glow=1.0, quake=0.12 * (1 - rise), tt=tt, overlay=red_pulse)

def e7(bt, d, tt):   # the eyes
    u = ez(bt / d)
    cam = v3((SX - 2.4, 2.7, SZ + 4.4), (SX - 1.1, 2.75, SZ + 2.1), u)
    return sc_(cam, (SX, 2.7, SZ), B=stranger(tt), crack=7.5, glow=1.0, overlay=red_pulse)

def e8(bt, d, tt):   # the note
    return sc_((SX - 6, 3.5, SZ + 9), (SX, 1.8, SZ), B=stranger(tt), crack=7.5, glow=1.0, overlay=note250)

def e9(bt, d, tt):   # "See you at two fifty."
    return sc_((SX - 0.9, 2.75, SZ + 1.75), (SX, 2.72, SZ), B=stranger(tt), crack=9, glow=1.3, fl=1.6, overlay=darken(0.15))

def e10(bt, d, tt):  # the sun comes back... and he is still there
    u = ez(bt / d)
    cam = v3((SX - 8, 5, SZ + 12), (SX - 14, 11, SZ + 22), u)
    return sc_(cam, (SX, 1.5, SZ), n=1 - ez((bt - 0.3) / 1.6), B=stranger(tt), crack=9, glow=1.0,
               labels=[((SX, 4.6, SZ), "???", dict(bg="#8a0f0f", size=40, s=1.6, a=min(1, max(0, bt - 1.6) * 3)))])

def e11(bt, d, tt):  # daylight, close on him: 250
    u = ez(bt / d)
    cam = v3((SX - 4.5, 2.2, SZ + 7.5), (SX - 2.6, 2.6, SZ + 4.4), u)
    return sc_(cam, (SX, 2.4, SZ), n=0.0, B=stranger(tt, pose='point', face=-0.55), crack=9)

# ---------------------------------------------------------------- beats: normal day -> event -> normal update
normal = D.beats
opening, rest = normal[0], normal[1:]
nxt = next(b for b in rest if b['scene'] is D.s4)
cta = rest[-1]
rest = [dict(b, scene=with_stranger(b['scene'])) for b in rest if b is not cta]

reveal_line = (f"And at 250 {FOL}... we find out who he is." if D.GOAL['followers'] != 250 else
               f"And that's when we find out who he is.")
tail = [
    dict(say=reveal_line, title="250 = WHO IS HE?", scene=e11, sfx=[("heartbeat", 0.0, 0.6)], tension=2, min=3.0),
    dict(say=f"{FOLLOW}, comment your name, and tell us who you think he is!", title="WHO IS HE? COMMENT!",
         scene=with_stranger(cta['scene']), sfx=[("whoosh", 0.4, 0.6)], tension=1, post=1.2, min=4.2),
]

beats = [
    opening,
    dict(say=[('henry', "Wait... what is that?")], title="WAIT... WHAT IS IT?", scene=e1, sfx=[("hiss", 0.2, 0.5)], tension=2, min=2.6),
    dict(say="Darkness fell over the whole town.", scene=e2, sfx=[("heartbeat", 0.2, 0.6)], tension=2, min=3.2),
    dict(say="Then... the ground started shaking.", title="EARTHQUAKE!", title_at=0.3, scene=e3,
         sfx=[("boom", 0.1, 0.9), ("boom", 0.9, 0.7), ("riser", 0.0, 0.4)], tension=2, flash=True, min=3.2),
    dict(say=[('henry', "What is happening?!")], scene=e4, sfx=[("boom", 0.2, 0.5)], tension=2, min=2.0),
    dict(say="In the empty lot in the middle of town, the ground cracked open.", title="THE GROUND CRACKED OPEN",
         scene=e5, sfx=[("scratch", 0.8, 0.7), ("boom", 1.6, 0.7)], tension=2, min=4.2),
    dict(say="And something... came to Sticky Town.", title="SOMETHING CAME TO STICKY TOWN", title_at=1.6, scene=e6,
         sfx=[("heartbeat", 0.0, 0.8), ("riser", 0.2, 0.6), ("boom", 2.4, 0.9)], tension=2, drop=True, min=4.2),
    dict(say="No name. No face. Nobody knows who he is.", title="WHO IS HE?", scene=e7, sfx=[("heartbeat", 0.0, 0.7)], tension=2, min=3.2),
    dict(say="He left one message.", scene=e8, sfx=[("scratch", 0.3, 0.5)], tension=1, nocap=True, min=3.6),
    dict(say=[('x', "See you at two fifty.")], scene=e9, sfx=[("hiss", 0.0, 0.5)], tension=2, min=2.2),
    dict(say="Then the sun came back. But he was still there.", title="HE'S STILL HERE", scene=e10,
         sfx=[("whoosh", 0.2, 0.5)], tension=1, min=3.4),
    *rest, *tail,
]

STORY = dict(D.STORY, slug=f"town3d_{'ig_' if IG else ''}day{DAY}_stranger", mood="thriller", speed=1.2, music_gain=0.55,
             voices={'n': 'am_puck', 'henry': 'am_michael', 'x': 'bm_george'}, vspeed={'n': 1.08}, vgain={'n': 1.15}, beats=beats)
