# Sticky Town: Growing the Town - daily episode (3D), built from state/town3d.json.
# The newest row of state['days'] is today; it is compared with the row before it.
# Run: STICKY_STATE=../state/town3d.json python town3d.py town3d_daily out.mp4
import os, json, math
from town3d import stick3d, ez, _lerp
import engine as E
from town3d_ep1 import (GHOSTS, HX, HZ, HOUSE0, FAR, NEAR, v3, pop, rocket, fogmix, henry_tag, CLOSE_CAM, CLOSE_TGT)

STATE = json.load(open(os.environ.get('STICKY_STATE', os.path.join(os.path.dirname(__file__), '..', 'state', 'town3d.json')), encoding='utf-8'))
TODAY = STATE['days'][-1]
YEST = STATE['days'][-2] if len(STATE['days']) > 1 else dict(TODAY, residents=0)
DAY, Y, X = TODAY['day'], TODAY['residents'], YEST['residents']
Z = Y - X
SUBS = TODAY['subscribers']
RES = [r for r in STATE['residents'] if not r.get('founder')][:Y]

# lot order: Henry's block first, then nearby blocks (hologram blocks are skipped)
GHOST_BLOCKS = {(g['x'], g['z']) for g in GHOSTS}
BLOCKS = [(0, 0), (-14, 0), (0, 14), (-14, 14), (14, 14), (-28, 0), (-28, 14), (-28, -14), (28, 0), (28, 14),
          (0, 28), (-14, 28), (14, 28), (-28, 28), (28, 28), (28, -14), (-28, -28), (-14, -28), (14, -28), (28, -28)]
# bigger towns (80+ houses): the rest of the city grid, nearest blocks first
BLOCKS += sorted([(x, z) for x in range(-42, 43, 14) for z in range(-42, 29, 14) if (x, z) not in BLOCKS],
                 key=lambda b: (abs(b[0]) + abs(b[1]), b))
# 2026-12-20: the map had only 148 lots, so residents after that had no house. New streets (columns left and right of the
# town), filled one street at a time so one day's newcomers live together. Since 2026-12-27 the columns go to x = 168: room for all of 500+ (shader limit 640).
BLOCKS += sorted([(x, z) for x in range(-168, 169, 14) for z in range(-42, 29, 14) if (x, z) not in BLOCKS],
                 key=lambda b: (abs(b[0]), b[0], -b[1]))
LOT_ORDER = []
for bx, bz in BLOCKS:
    if (bx, bz) in GHOST_BLOCKS: continue
    for ox, oz in ((-2.5, 2.5), (2.5, 2.5), (-2.5, -2.5), (2.5, -2.5)):
        LOT_ORDER.append((bx + ox, bz + oz))
assert LOT_ORDER[0] == HOUSE0
RES_LOTS = LOT_ORDER[1:1 + len(RES)]
FREE = LOT_ORDER[1 + len(RES):1 + len(RES) + 8]          # a few empty lots keep their "for sale" signs

GOAL = next((g for g in STATE['goals'] if SUBS < g['followers']), STATE['goals'][-1])
TO_GO = max(0, GOAL['followers'] - SUBS)
GOAL_GHOST = next(g for g in GHOSTS if g['kind'] == GOAL['name'])

def houses(bt, pop_at=None):
    hs = []
    for i, ((x, z), r) in enumerate(zip(RES_LOTS, RES)):
        is_new = r.get('joined_day') == DAY
        s = pop(bt, pop_at + 0.15 * (i - X)) if (is_new and pop_at is not None) else (0.0 if is_new and pop_at is None and bt < 0 else 1.0)
        hs.append((x, z, s, 1 + i))
    return hs

def name_labels(only_new=False, a=1.0, s=1.4):
    labs = []
    for (x, z), r in zip(RES_LOTS, RES):
        if only_new and DAY not in (r.get('joined_day'), r.get('named_day')): continue
        if only_new and new_mystery > 4 and not r.get('name'): continue      # many newcomers: label only the named ones
        nm = r.get('name') or '?'
        ly = 6.6 if (x + 2.5) % 14 == 5 else 3.9      # right-hand lots float higher so long names don't overlap
        if only_new and (z + 2.5) % 14 == 0: ly += 7.0   # back-row lots float higher still, so front/back pairs don't stack
        lx = x
        if only_new and WIDE_WELCOME:   # wide shot: push left/right neighbours' labels apart
            lx = x + (2.6 if (x + 2.5) % 14 == 5 else -2.6)
        labs.append(((lx, ly, z), nm, dict(bg="#2f7cf6" if r.get('name') else "#555a66", size=32, s=s, a=a)))
    return labs

BUILT_KINDS = {q['name'] for q in STATE['goals'] if SUBS >= q['followers']}
BUILD = {k: 1.0 for k in BUILT_KINDS if k in ('park', 'school')}      # real 3D buildings in the shader

def ghosts_all(alpha=1.0, labels=True, highlight=None):
    gs, labs = [], []
    for g in GHOSTS:
        if g['kind'] not in BUILD: gs.append(dict(g, p=1.0, a=alpha))   # built ones are real 3D, no hologram
        if labels:
            hl = highlight is not None and g is highlight
            if highlight is not None and not hl: continue
            done = any(q['name'] == g['kind'] and SUBS >= q['followers'] for q in STATE['goals'])     # reached goal: green check
            labs.append(((g['x'], (8.5 if g['kind'] == 'school' else 5.5) if g['kind'] in BUILD else g['ly'] * g['sc'], g['z']), g['label'].split(' ·')[0] + ': BUILT!' if done else g['label'],
                         dict(bg="#27ae60" if done else "#e67e22" if hl else "#0b6fa8", size=32, s=2.3 if hl else 1.7, a=alpha)))
    return gs, labs

def lots_signs(built):
    return [(x, z, 1.0, 0.0) for (x, z) in FREE if (x, z) not in built][:16]

def base(cam, tgt, A=None, hs=None, labels=None, gh=None, fog=NEAR, arrow=None):
    return dict(cam=cam, tgt=tgt, A=A, B=None, houses=[(HOUSE0[0], HOUSE0[1], 1.0, 0)] + (hs or []),
                lots=lots_signs([]), labels=labels or [], ghosts=gh or [], fog=fog, arrow=arrow, build=dict(BUILD))

def henry(pose, t): return stick3d(HX, HZ, 0.0, pose, t)

span = 30 + 4 * math.sqrt(max(1, len(RES)))       # camera height for the houses shot grows with the town
_pts = [HOUSE0] + RES_LOTS
_cx = sum(p[0] for p in _pts) / len(_pts); _cz = sum(p[1] for p in _pts) / len(_pts)
MID_CAM, MID_TGT = (_cx, span, _cz + span * 0.75), (_cx, 0, _cz - 2)

def s1(bt, d, tt):
    u = ez(bt / d)
    return base(v3((HX + 0.4, 1.8, HZ + 5.0), CLOSE_CAM, u), CLOSE_TGT, A=henry('wave', tt))

def s2(bt, d, tt):   # yesterday vs today: rise up, new houses pop in
    u = ez(min(1, bt / (d * 0.55)))
    cam, tgt = rocket(u, c1=MID_CAM, t1=MID_TGT)
    hs = [(x, z, (pop(bt, d * 0.55 + 0.12 * k) if r.get('joined_day') == DAY else 1.0), 1 + i)
          for k, (i, ((x, z), r)) in enumerate([(i, p) for i, p in enumerate(zip(RES_LOTS, RES))])]
    gh, _ = ghosts_all(alpha=0.35, labels=False)
    return base(cam, tgt, A=henry('cheer' if Z > 0 and bt > d * 0.55 else 'stand', tt), hs=hs, gh=gh,
                labels=[henry_tag(min(1, u * 2), s=1.6)], fog=fogmix(u))

WIDE_WELCOME = False
def welcome_cam():   # frame the houses that get a label, so no label is pushed to the screen edge
    global WIDE_WELCOME
    pts = [p for p, q in zip(RES_LOTS, RES) if DAY in (q.get('joined_day'), q.get('named_day')) and (q.get('name') or new_mystery <= 4)]
    if not pts: return MID_CAM, MID_TGT
    xs, zs = [p[0] for p in pts], [p[1] for p in pts]
    cx, cz = (min(xs) + max(xs)) / 2, (min(zs) + max(zs)) / 2
    dx, dz = max(xs) - min(xs), max(zs) - min(zs)
    WIDE_WELCOME = dx > 40
    if WIDE_WELCOME and dz <= 20:   # wide but shallow band of names (e.g. all in the back rows): aim at the band, closer
        h = (dx + 10) * 0.95
        return (cx, h, cz + h * 0.75), (cx, 0, cz - 2)
    if WIDE_WELCOME:   # names spread over the whole city: overview camera + wide lens (see s3)
        return (0, 95 + span * 0.5, 52), (0, 0, -10)   # same overview as the last shot
    h = max(30, (dx + 10) * 1.75, (dz + 10) * 1.1) * float(os.environ.get('WELCOME_ZOOM', '1'))   # >1 pulls the camera back
    return (cx, h, cz + h * 0.75), (cx, 0, cz - 2)

def s3(bt, d, tt):   # welcome the new names
    hs = [(x, z, 1.0, 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
    gh, _ = ghosts_all(alpha=0.35, labels=False)
    cam, tgt = welcome_cam()
    sc = base(cam, tgt, A=henry('wave', tt), hs=hs, gh=gh, labels=name_labels(only_new=True, s=0.95 if WIDE_WELCOME else 1.05 if len(new_named) > 6 else 1.4) + [henry_tag(s=1.6)], fog=FAR)
    if WIDE_WELCOME: sc['fl'] = 0.72   # wider lens so names on the far edges of the city stay on screen
    return sc

def s4(bt, d, tt):   # next goal
    u = ez(bt / d)
    gx, gz = GOAL_GHOST['x'], GOAL_GHOST['z']
    hs = [(x, z, 1.0, 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
    gh, gl = ghosts_all(highlight=GOAL_GHOST)
    return base(v3(MID_CAM, (gx * 0.6, 55, gz + 48), u), v3(MID_TGT, (gx * 0.8, 0, gz + 4), u), A=henry('stand', tt), hs=hs,
                gh=gh, labels=gl, fog=FAR, arrow=(gx, GOAL_GHOST['ly'] * GOAL_GHOST['sc'] + 3, gz))

def s5(bt, d, tt):   # CTA: wave, zoom out over everything
    u = ez(max(0, bt - 0.4) / (d - 0.9))
    cam, tgt = rocket(min(1, u), c1=(0, 95 + span * 0.5, 52), t1=(0, 0, -10))
    hs = [(x, z, 1.0, 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
    gh, gl = ghosts_all(alpha=min(1, u * 1.5), labels=u > 0.6)
    return base(cam, tgt, A=henry('wave', tt), hs=hs, gh=gh, labels=gl + [henry_tag(min(1, max(0, u - 0.5) * 3))], fog=fogmix(min(1, u)))

def say_names(names):
    if len(names) == 1: return names[0]
    return ", ".join(names[:-1]) + " and " + names[-1]

SAY = {r['name']: r['say_as'] for r in RES if r.get('name') and r.get('say_as')}
new_named = [r['name'] for r in RES if r.get('name') and DAY in (r.get('joined_day'), r.get('named_day'))]
new_mystery = sum(1 for r in RES if r.get('joined_day') == DAY and not r.get('name'))

if Z > 0:
    line2 = f"Yesterday, the town had {X} neighbors. Today... {Y}!"
    title2 = f"+{Z} NEW NEIGHBOR{'S' if Z != 1 else ''}!"
elif Z == 0:
    line2 = f"Yesterday, {X} neighbors. Today... still {Y}."
    title2 = "NO NEW NEIGHBORS TODAY"
else:
    line2 = f"Yesterday, {X} neighbors. Today, {Y}. Some houses are for sale."
    title2 = f"{Z} NEIGHBORS"

beats = [
    dict(say=f"Sticky Town, day {DAY}.", title=f"DAY {DAY}", scene=s1, sfx=[("pop", 0.1, 0.4)], tension=0, min=1.6),
    dict(say=line2, title=title2, scene=s2, sfx=[("whoosh", 0.0, 0.6), ("pop", 2.0, 0.5)], tension=1, min=3.6),
]
if new_named or new_mystery:
    parts = []
    if new_named: parts.append(f"Welcome to the town, {say_names([SAY.get(n, n) for n in new_named])}!")   # friendly names keep the subtitles short
    if new_mystery: parts.append(f"And {new_mystery} mystery neighbor{'s' if new_mystery > 1 else ''}. Comment your name to put it on your house!")
    beats.append(dict(say=" ".join(parts), title="WELCOME!", scene=s3, sfx=[("ding", 0.2, 0.5)], tension=1, min=2.4,
                      title_y=int(os.environ.get('WELCOME_TITLE_Y', '330'))))   # move the title off the name labels if needed
beats += [
    dict(say=f"Next goal: the {GOAL['label'].lower()}, at {GOAL['followers']} followers. Only {TO_GO} to go!",
         title=f"NEXT: {GOAL['label']} · {TO_GO} TO GO", scene=s4, tension=2, min=3.4),
    dict(say=("Follow" if STATE.get('platform') == 'instagram' else "Subscribe") + ", comment your name, and help Henry get there!", title="HELP HENRY GET THERE", scene=s5,
         sfx=[("whoosh", 0.4, 0.6)], tension=1, post=1.2, min=4.2),
]

STORY = dict(slug=f"town3d_day{DAY}", mood="warm", tag=f"STICKY TOWN · DAY {DAY}", speed=1.25, music_gain=0.5,
             population=Y, voices={'n': 'am_fenrir'}, beats=beats,
             pron={r['name']: r['say_as'] for r in RES if r.get('name') and r.get('say_as')})
