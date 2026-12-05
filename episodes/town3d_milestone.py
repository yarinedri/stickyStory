# Sticky Town milestone episode (3D): "We hit N followers - we built the <building>!"
# MILESTONE=park|school picks the building. Reads the platform state file (STICKY_STATE), newest row of days.
# The building rises out of the ground for real (shader parkP / schoolP), with confetti.
# Run: MILESTONE=park STICKY_STATE=../state/town3d.json python town3d.py town3d_milestone out.mp4 [frames]
import os, math, random
from town3d import stick3d, ez, _lerp
import engine as E
import town3d_daily as D
from town3d_daily import base, henry, henry_tag, name_labels, MID_CAM, MID_TGT, RES_LOTS, RES, GHOSTS, FAR, STATE, TODAY, span
from town3d_ep1 import v3, rocket, fogmix, pop

KIND = os.environ.get('MILESTONE', 'park')
GOALS = STATE['goals']
GOAL = next(g for g in GOALS if g['name'] == KIND)
SUBS = TODAY['subscribers']
assert SUBS >= GOAL['followers'], f"{KIND} needs {GOAL['followers']} followers, the town has {SUBS}: never fake a milestone"
IG = STATE.get('platform') == 'instagram'
G = next(g for g in GHOSTS if g['kind'] == KIND)
GX, GZ = G['x'], G['z']
ORDER = [g['name'] for g in GOALS]
BEFORE = {k: 1.0 for k in ORDER[:ORDER.index(KIND)] if k in ('park', 'school')}   # older goals already stand
NEXT_GOAL = GOALS[ORDER.index(KIND) + 1]
NEXT_REACHED = SUBS >= NEXT_GOAL['followers']
NG = next(g for g in GHOSTS if g['kind'] == NEXT_GOAL['name'])
TOP_Y = 8.5 if KIND == 'school' else 5.5
LABEL = GOAL['label']
FOLLOW = "Follow" if IG else "Subscribe"
HOUSES = [(x, z, 1.0, 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
BUILD_AT = 0.55     # seconds into the build beat when the ground opens

def ghosts(built_now, hl_next=False, alpha=1.0):
    gs, labs = [], []
    for g in GHOSTS:
        if g['kind'] in BEFORE or (built_now and g['kind'] == KIND): continue
        a = alpha
        if g['kind'] == KIND and not built_now: a = 1.0
        gs.append(dict(g, p=1.0, a=a))
        if hl_next and g is NG:
            labs.append(((g['x'], g['ly'] * g['sc'], g['z']), g['label'], dict(bg="#e67e22", size=32, s=2.3, a=1.0)))
    return gs, labs

def done_labels(a=1.0, s=2.0):
    out = []
    for k in list(BEFORE) + [KIND]:
        g = next(q for q in GHOSTS if q['kind'] == k)
        out.append(((g['x'], 8.5 if k == 'school' else 5.5, g['z']), f"{k.upper()}: BUILT!", dict(bg="#27ae60", size=34, s=s, a=a)))
    return out

def sc_(cam, tgt, A=None, gh=None, labels=None, fog=FAR, build=None, arrow=None, overlay=None, fl=None):
    s = base(cam, tgt, A=A, hs=HOUSES, labels=labels, gh=gh, fog=fog, arrow=arrow)
    s['build'] = dict(BEFORE, **(build or {}))
    if overlay: s['overlay'] = overlay
    if fl: s['fl'] = fl
    return s

# ---------------------------------------------------------------- confetti + sparkles (cairo overlay)
_rng = random.Random(7)
CONF = [(_rng.uniform(0, E.W), _rng.uniform(-900, -40), _rng.uniform(-60, 60), _rng.uniform(380, 700), _rng.uniform(0, 6.28),
         _rng.choice(["#ffe600", "#ff4f7b", "#2f7cf6", "#27ae60", "#ff8a00", "#ffffff"]), _rng.uniform(12, 24)) for _ in range(170)]

def confetti(t0):
    def draw(c, sc, bt, tt):
        t = bt - t0
        if t < 0: return
        for x, y, vx, vy, ph, col, sz in CONF:
            px = x + vx * t + 30 * math.sin(t * 3 + ph); py = y + vy * t
            if py > E.H + 40: continue
            c.save(); c.translate(px, py); c.rotate(ph + t * 5)
            w = sz * abs(math.cos(t * 6 + ph)) + 3
            E.src(c, col); c.rectangle(-w / 2, -sz * 0.3, w, sz * 0.6); c.fill(); c.restore()
    return draw

def shake(cam, bt, t0, d=0.9, amp=0.35):
    k = bt - t0
    if k < 0 or k > d: return cam
    a = amp * (1 - k / d)
    return (cam[0] + a * math.sin(k * 61), cam[1] + a * math.sin(k * 47 + 1), cam[2] + a * math.sin(k * 53 + 2))

# ---------------------------------------------------------------- beats
CLOSE = ((D.HX + 0.4, 1.75, D.HZ + 4.2), (D.HX, 1.8, D.HZ - 0.3))

def m1(bt, d, tt):   # Henry jumps for joy
    u = ez(bt / d)
    return sc_(v3((D.HX + 0.4, 1.9, D.HZ + 5.4), CLOSE[0], u), CLOSE[1], A=henry('cheer', tt), fog=D.NEAR, overlay=confetti(0.2))

def m2(bt, d, tt):   # rocket up: the whole town + the hologram of the building that is about to be real
    u = ez(min(1, bt / (d * 0.7)))
    cam, tgt = rocket(u, c1=MID_CAM, t1=MID_TGT)
    gh, _ = ghosts(False, alpha=0.35)
    hl = [((GX, G['ly'] * G['sc'], GZ), f"{GOAL['followers']} FOLLOWERS!", dict(bg="#27ae60", size=34, s=2.2, a=min(1, max(0, u - 0.6) * 3)))]
    return sc_(cam, tgt, A=henry('cheer', tt), gh=gh, labels=[henry_tag(min(1, u * 2), s=1.6)] + hl, fog=fogmix(u),
               arrow=(GX, G['ly'] * G['sc'] + 3, GZ) if u > 0.85 else None)

# building camera: 3/4 view of the block
if KIND == 'park':
    BC0, BC1, BT = (GX + 15, 13, GZ + 19), (GX + 9.5, 7.0, GZ + 11.5), (GX, 0.8, GZ)
else:
    BC0, BC1, BT = (GX + 13, 13, GZ + 21), (GX + 8.5, 6.0, GZ + 13.5), (GX - 0.5, 2.4, GZ)

def m3(bt, d, tt):   # the hologram turns into the real thing
    u = ez(bt / d)
    p = 0.0 if bt < BUILD_AT else min(1.15, E.ease_out_back(min(1, (bt - BUILD_AT) / 1.5)))
    built = bt >= BUILD_AT
    gh, _ = ghosts(built, alpha=0.3)
    if not built:   # hologram flickers just before
        for g in gh:
            if g['kind'] == KIND: g['a'] = 0.6 + 0.4 * math.sin(bt * 40)
    cam = shake(v3(BC0, BC1, u), bt, BUILD_AT, d=1.4, amp=0.25)
    labs = done_labels(a=min(1, max(0, bt - BUILD_AT - 1.2) * 3), s=2.4)[-1:]
    if KIND == 'school': labs = [((P[0], 6.9, P[2]), t, k) for P, t, k in labs]   # stays below the title in the close shot
    return sc_(cam, BT, gh=gh, labels=labs, build={KIND: p}, overlay=confetti(BUILD_AT + 0.9), fog=D.NEAR * 0.4)

# Henry visits the new building
if KIND == 'park':
    HV = (GX + 0.9, GZ + 1.95, 0.55)         # on the ring path in front of the fountain
else:
    HV = (GX + 1.6, GZ + 2.9, 0.4)           # in the school yard
def m4(bt, d, tt):   # slow orbit around the new building
    a = 0.75 - 0.55 * ez(bt / d)
    R, h = (10.5, 5.5) if KIND == 'park' else (12.5, 5.2)
    cam = (GX + R * math.sin(a), h, GZ + R * math.cos(a))
    A = stick3d(HV[0], HV[1], a, 'cheer' if KIND == 'park' else 'wave', tt)
    gh, _ = ghosts(True, alpha=0.3)
    return sc_(cam, (GX, 1.4 if KIND == 'park' else 2.6, GZ), A=A, gh=gh, build={KIND: 1.0}, fog=D.NEAR * 0.4,
               labels=[((HV[0], 2.7, HV[1]), "HENRY", dict(bg="#e67e22", size=36, s=1.4))])

def m5(bt, d, tt):   # pull back over the town, built goals in green
    u = ez(bt / d)
    gh, _ = ghosts(True, alpha=0.35)
    cam = v3(BC1, MID_CAM, u); tgt = v3(BT, MID_TGT, u)
    return sc_(cam, tgt, A=henry('wave', tt), gh=gh, build={KIND: 1.0}, labels=done_labels(a=min(1, u * 2)) + [henry_tag(s=1.6)],
               fog=fogmix(0.6 + 0.4 * u))

def m6(bt, d, tt):   # next goal (or the teaser, if it is already reached)
    u = ez(bt / d)
    gh, gl = ghosts(True, hl_next=True)
    if NEXT_REACHED:
        for g in gh:
            if g['kind'] == NEXT_GOAL['name']: g['a'] = 0.55 + 0.45 * math.sin(bt * 9)
        gl = [((NG['x'], NG['ly'] * NG['sc'], NG['z']), "???", dict(bg="#e67e22", size=40, s=2.6))]
    return sc_(v3(MID_CAM, (NG['x'] * 0.6, 55, NG['z'] + 48), u), v3(MID_TGT, (NG['x'] * 0.8, 0, NG['z'] + 4), u),
               A=henry('stand', tt), gh=gh, build={KIND: 1.0}, labels=gl + done_labels(s=1.7), fog=FAR,
               arrow=(NG['x'], NG['ly'] * NG['sc'] + 3, NG['z']))

def m7(bt, d, tt):   # CTA: Henry waves, zoom out over everything
    u = ez(bt / d)
    cam = v3((NG['x'] * 0.6, 55, NG['z'] + 48), (0, 95 + span * 0.5, 52), u); tgt = v3((NG['x'] * 0.8, 0, NG['z'] + 4), (0, 0, -10), u)
    gh, _ = ghosts(True, alpha=0.6)
    return sc_(cam, tgt, A=henry('wave', tt), gh=gh, build={KIND: 1.0}, labels=done_labels(s=1.6) + [henry_tag(s=1.6)], fog=FAR)

N = GOAL['followers']
if KIND == 'park':
    tour = "A fountain, benches, trees and flowers. A place for every neighbor to hang out!"
    tour_title = "A FOUNTAIN, BENCHES, TREES!"
else:
    tour = "A clock tower, big classrooms, a flag, and even a yellow school bus!"
    tour_title = "CLOCK TOWER + SCHOOL BUS!"

if NEXT_REACHED:   # e.g. Instagram is already past the school: tease it, the next video shows it
    nxt = dict(say="But wait... the town already has even more followers than that. Something big is coming next!",
               title="SOMETHING BIG IS COMING...", scene=m6, sfx=[("whoosh", 0.2, 0.6)], tension=2, min=4.0)
else:
    togo = NEXT_GOAL['followers'] - SUBS
    nxt = dict(say=f"Next: the {NEXT_GOAL['label'].lower()}, at {NEXT_GOAL['followers']:,} followers. Can we make it?",
               title=f"NEXT: {NEXT_GOAL['label']} · {togo} TO GO", scene=m6, tension=2, min=3.8)

# YouTube only: the race against Instagram's town (real numbers from state/town3d_ig.json)
RIVAL = None
if not IG and os.environ.get('RIVAL_STATE'):
    import json
    RIVAL = json.load(open(os.environ['RIVAL_STATE'], encoding='utf-8'))['days'][-1]['subscribers']

def scoreboard(c, sc, bt, tt):
    a = min(1.0, bt * 3)
    x0, y0, w, h = 90, 1130, E.W - 180, 330
    c.save(); c.push_group()
    E.rrect(c, x0, y0, w, h, 34); E.src(c, (0.05, 0.05, 0.07, 0.88)); c.fill()
    E.text(c, "THE RACE", E.W / 2, y0 + 52, 40, "#ffe600")
    for i, (name, n, col, note) in enumerate((("INSTAGRAM", RIVAL, "#e1306c", "SCHOOL: BUILT!"),
                                               ("YOUTUBE", SUBS, "#ff2a2a", f"SCHOOL: {max(0, 100 - SUBS)} TO GO"))):
        cx = x0 + w * (0.27 if i == 0 else 0.73)
        E.text(c, name, cx, y0 + 120, 40, col)
        E.text(c, f"{n}", cx, y0 + 200, 86, "#ffffff")
        E.text(c, note, cx, y0 + 280, 30, "#27ae60" if i == 0 else "#ff8a00")
    E.text(c, "VS", E.W / 2, y0 + 200, 54, "#ffe600")
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def m6r(bt, d, tt):
    s = m6(bt, d, tt); s['overlay'] = scoreboard; return s

if RIVAL is not None and RIVAL >= 100 and not NEXT_REACHED:
    togo = NEXT_GOAL['followers'] - SUBS
    rival = [dict(say="But Instagram's Sticky Town already passed 100 followers, and they built their school!",
                  title="INSTAGRAM HAS A SCHOOL!", scene=m6r, sfx=[("whoosh", 0.2, 0.6)], tension=2, min=4.0),
             dict(say=f"We need just {togo} more to get ours. Let's catch them, and beat them!",
                  title="LET'S BEAT INSTAGRAM!", scene=m6r, sfx=[("ding", 0.3, 0.5)], tension=2, min=3.4)]
    nxt = rival[0]
else:
    rival = []

beats = [
    dict(say="Guys... we did it!", title="WE DID IT!!", scene=m1, sfx=[("pop", 0.1, 0.5), ("ding", 0.25, 0.5)], tension=1, min=1.8),
    dict(say=f"Sticky Town just passed {N} followers!", title=f"{N} FOLLOWERS!", scene=m2,
         sfx=[("whoosh", 0.0, 0.6), ("ding", 1.6, 0.5)], tension=1, min=3.0),
    dict(say=f"And that means... we built the {LABEL.lower()}!", title=f"THE {LABEL} IS HERE!", title_at=BUILD_AT + 0.9, scene=m3,
         sfx=[("whoosh", 0.0, 0.5), ("pop", BUILD_AT, 0.7), ("pop", BUILD_AT + 0.5, 0.5), ("ding", BUILD_AT + 0.9, 0.6)],
         tension=2, drop=True, min=4.2),
    dict(say=tour, title=tour_title, scene=m4, sfx=[("ding", 0.3, 0.4)], tension=1, min=4.2),
    dict(say="Thank you, neighbors! You built this.", title="THANK YOU, NEIGHBORS!", scene=m5, tension=1, min=2.6),
    nxt, *rival[1:],
    dict(say=f"{FOLLOW}, comment your name, and get your own house in Sticky Town!", title=f"{FOLLOW.upper()} + COMMENT YOUR NAME",
         scene=m7, sfx=[("whoosh", 0.4, 0.6)], tension=1, post=1.2, min=4.2),
]

STORY = dict(D.STORY, slug=f"town3d_{'ig_' if IG else ''}milestone_{KIND}", tag=f"STICKY TOWN · {N} FOLLOWERS",
             population=TODAY['residents'], beats=beats)
