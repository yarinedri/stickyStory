# HANRY_VIDEO - Henry's "state of the town" episode (3D), same animation as the latest growth episode.
# v8 (user, 2026-12-25): every video opens with "In this town, every new follower adds a house!", then "Here's what happened so far" (short recap).
# v7.5 (2026-12-25): daily spice - Christmas hats: Henry and the two neighbors who jump in wear Santa hats in the opening, and so does the
# stranger when he slides out behind Henry ('find out who he is').
# v7.4 (2026-12-24): daily spice - first snow: it snows over the whole town in the sunny shots (opening, street, park, school, flight,
# new houses, ending); the stranger's shots stay clear and dark.
# v7.3 (2026-12-23): daily spice - new stranger shot on 'Nobody knows who he is!': after the staring crowd, one brave kid waves at him...
# and the stranger slowly lifts a hand and waves back.
# v7.2 (2026-12-22): daily spice - town-life moment in the opening: right after the cold open two neighbors and a dog pop up beside
# Henry and wave too, so the first sunny shot already shows a town full of people.
# v7.1 (2026-12-21): daily spice - hidden clue: in the happy park shot (line 2) the stranger already stands behind the fountain,
# watching us; nobody in the park notices him.
# v7 (2026-12-20, approved by the user): follower names are back on the houses (s_fly: flight over the streets with name signs),
# a quick scene right after 'Look how big' shows every new house popping up and then each new named neighbor at their own
# house (MEET beats, built from the state file), narrator am_adam. Only people who commented a name get a name sign.
# v6.11 (2026-12-20): daily spice - new stranger shot on the countdown line: after the crash zoom a hard cut close on him while he
# slowly lifts a hand to his hood... and stops ('Only N to go').
# v6.10 (2026-12-19): daily spice - cold open: the very first frames are the stranger's red eyes in the dark (0.7 s, boom),
# then a hard cut to Henry's sunny 'Welcome to Sticky Town!'.
# v6.9 (2026-12-18): daily spice - payoff on the last line: right after 'My name is ...' is posted, a hard cut to a new house
# springing up with a 'YOUR NAME' sign over it while the neighbors cheer.
# v6.8 (2026-12-17): daily spice - camera move on the note line ('He left one note'): instead of a still shot the camera
# circles half way around the stranger and pushes in while the 250 note appears, red glow growing.
# v6.7 (2026-12-16): daily spice - town-life moment on '1 follower = 1 house': a brand-new house springs up out of
# the next empty lot while two neighbors cheer and a kid jumps (third quick cut of line 2).
# v6.6 (2026-12-15): daily spice - crash zoom on the countdown line: the camera dives from high over the town
# straight down onto the stranger on the town-hall lot while the 250 bar fills ('Only N to go').
# v6.5 (2026-12-14): daily spice - the sky darkens while Henry waves and the stranger slides out right behind him,
# red eyes over his shoulder; Henry never notices (line 'find out who he is').
# v6.4 (2026-12-13): daily spice - new stranger shot: the camera hides behind his hood while he watches the sleeping town,
# then a hard cut to his red eyes (line 'someone strange moved in').
# v6.3 (2026-12-12): daily spice - the townsfolk gather around the stranger and stare while a dog keeps its distance,
# then a hard cut to him pointing at the camera (line 'Nobody knows who he is!').
# v6.2 (2026-12-11): daily spice - a progress bar fills up to {SUBS}/250 under the stranger on the countdown line.
# v6.1 (2026-12-10): daily spice - the first frame's title teases the stranger ("WHO MOVED IN?") instead of "STICKY TOWN".
# v6 (2026-12-09): nicer 3D people (shader), animated 'write your name in the comments' box at the end.
# v5 (2026-12-09): the town is alive (townsfolk, a dog, kids at school, park, cars), quick cuts between places,
# young male voice (am_puck), excited delivery.
# v4 (2026-12-09): one clear story: 1 follower = 1 house -> a stranger moved in -> at 250 we see his face -> follow.
# Natural young male voice (am_puck, no pitch shift), normal pace, few words on screen.
# v3 (2026-12-09): fixed opening (town + goal + population + 1 follower = 1 house + goals), fast and weird,
# no follower names on screen, the stranger stands on the 250 (town hall) lot, younger voice (am_puck, pitch up).
# v2 (2026-12-09): hook first ("every follower = a house"), the hooded stranger is the main tension,
# "at 250 the whole town changes", smoother voice (slower Kokoro, am_michael instead of fast am_fenrir).
# Only 250 matters for the stranger: he is unmasked at 250, nothing happens before.
# Run: STICKY_STATE=../state/town3d.json python town3d.py town3d_henry out.mp4 [frame list]
import os, math
import numpy as np
import engine as E
import town3d_daily as D
from town3d_daily import RES, DAY, FREE, s1, s2, s4, s5, base, henry, henry_tag, ghosts_all, name_labels, MID_CAM, MID_TGT, RES_LOTS, GHOSTS, FAR, STATE, TODAY
from town_life import alive, cut, PARK, SCHOOL
from town3d_ep1 import v3, HX, HZ, pop
from town3d import ez, stick3d, project
from town3d_hype_mystery import SX, SZ, stranger, red_pulse
from town3d_day_stranger import with_stranger, sc_, e7, e8, e11, note250, FOL, FOLLOW

SUBS = TODAY['subscribers']
PEOPLE = TODAY['residents']                     # houses on screen = people in Sticky Town
GOALS = STATE['goals']
BUILT = [g for g in GOALS if SUBS >= g['followers']]
NEXT = next((g for g in GOALS if SUBS < g['followers']), None)
FOL1 = FOL[:-1]                                  # subscriber / follower

def say_list(items):
    if len(items) == 1: return items[0]
    return ", ".join(items[:-1]) + " and " + items[-1]

def built_labels():
    out = []
    for g in GHOSTS:
        if any(b['name'] == g['kind'] for b in BUILT):
            out.append(((g['x'], (8.5 if g['kind'] == 'school' else 5.5) if g['kind'] in D.BUILD else g['ly'] * g['sc'], g['z']),
                        f"{g['kind'].upper()}: BUILT!", dict(bg="#27ae60", size=32, s=2.0)))
    return out

def s_houses(bt, d, tt):     # all houses + every name, built buildings highlighted
    hs = [(x, z, 1.0, 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
    gh, _ = ghosts_all(alpha=0.35, labels=False)
    for g in gh:
        if any(b['name'] == g['kind'] for b in BUILT): g['a'] = 1.0
    return base(MID_CAM, MID_TGT, A=henry('cheer', tt), hs=hs, gh=gh,
                labels=built_labels() + [henry_tag(s=1.6)], fog=FAR)

def s_end(bt, d, tt):        # second half of the CTA zoom-out only (its start flies through a roof)
    return s5(d * 0.5 + bt * 0.5, d, tt)

def s_street(bt, d, tt):     # low along the road in front of Henry's house: cars pass, a man walks his dog
    u = ez(bt / d)
    return base(v3((3.5, 2.2, 14.5), (0.5, 2.6, 13.5), u), v3((-2.5, 1.2, 5.5), (-2.5, 1.3, 5.0), u),
                A=henry('wave', tt), labels=[henry_tag(s=1.4)])

def s_park(bt, d, tt):       # orbit the park: people stroll, the dog runs circles
    a = 0.9 + 0.5 * ez(bt / d)
    cam = (PARK[0] + 13.5 * math.cos(a), 5.8, PARK[1] + 13.5 * math.sin(a))
    return base(cam, (PARK[0], 0.8, PARK[1]))

def s_park_clue(bt, d, tt):  # the same sunny park... but the hooded stranger stands behind the fountain and stares at the camera
    s = s_park(bt, d, tt)
    x, z = PARK[0] + 5.6 * math.cos(1.2 + math.pi), PARK[1] + 5.6 * math.sin(1.2 + math.pi)
    s['B'] = stick3d(x, z, math.atan2(s['cam'][0] - x, s['cam'][2] - z), 'stand', tt, s=1.3); s['bdark'] = 1.0
    s['tgt'] = (PARK[0], 2.0, PARK[1])       # look a bit higher so his head stays below the title
    return s

def s_school(bt, d, tt):     # kids running in front of the school
    u = ez(bt / d)
    return base(v3((SCHOOL[0] + 7.0, 3.0, SCHOOL[1] + 15.0), (SCHOOL[0] + 3.0, 4.0, SCHOOL[1] + 14.0), u),
                (SCHOOL[0], 1.6, SCHOOL[1] + 4.0))

def comment_box(c, sc, bt, tt):
    """A comment box slides up, 'Your name' is typed in, then the house gets the name."""
    u = E.ease_out_back(min(1, bt / 0.45))
    y = 1330 + (1 - u) * 500
    E.rrect(c, 90, y - 95, 900, 190, 34); E.src(c, (1, 1, 1, 0.97)); c.fill()
    E.circle(c, 180, y, 48, "#e67e22"); E.text(c, "?", 180, y + 2, 56, "#ffffff")
    E.text(c, "Add a comment...", 255, y - 48, 34, "#8a8a8a", anchor="l")
    txt = "My name is ______"
    n = int(max(0, bt - 0.6) * 14)
    shown = txt[:n]
    E.text(c, shown + ("|" if int(tt * 3) % 2 == 0 else ""), 255, y + 18, 54, "#111111", anchor="l")
    if bt > 0.6 + len(txt) / 14 + 0.2:          # posted: "+1 house with your name"
        v = E.ease_out_back(min(1, (bt - (0.6 + len(txt) / 14 + 0.2)) / 0.4))
        c.save(); c.translate(540, y - 230); c.scale(v, v)
        E.rrect(c, -300, -60, 600, 120, 60); E.src(c, "#27ae60"); c.fill()
        E.text(c, "YOUR NAME ON A HOUSE!", 0, 4, 44, "#ffffff")
        c.restore()

def progress_bar(c, sc, bt, tt):
    """Countdown bar: fills from 0 to SUBS/250, the empty part glows red toward the 250 face reveal."""
    u = E.ease_out_back(min(1, bt / 0.35))
    y = 1560 + (1 - u) * 300
    x0, w, h = 110, 860, 64
    E.rrect(c, x0 - 8, y - h / 2 - 8, w + 16, h + 16, 40); E.src(c, (0, 0, 0, 0.55)); c.fill()
    E.rrect(c, x0, y - h / 2, w, h, 32); E.src(c, (0.75, 0.1, 0.1, 0.55 + 0.25 * math.sin(tt * 6))); c.fill()
    f = min(1.0, max(0.0, (bt - 0.3) / 1.0)) * SUBS / 250
    if f > 0.02:
        E.rrect(c, x0, y - h / 2, w * f, h, 32); E.src(c, "#27ae60"); c.fill()
    E.text(c, f"{int(round(f * 250))}", x0 + max(60, w * f - 50), y + 2, 40, "#ffffff")
    E.rrect(c, x0 + w - 300, y - h / 2 - 66, 300, 54, 27); E.src(c, (0.75, 0.1, 0.1, 0.9)); c.fill()
    E.text(c, "250 = HIS FACE", x0 + w - 150, y - h / 2 - 39, 32, "#ffffff")

def with_bar(scene):
    def f(bt, d, tt):
        s = scene(bt, d, tt); prev = s.get('overlay')
        def ov(c, sc, bt_, tt_):
            if prev: prev(c, sc, bt_, tt_)
            progress_bar(c, sc, bt_, tt_)
        s['overlay'] = ov; return s
    return f

def with_comment(scene):
    def f(bt, d, tt):
        s = scene(bt, d, tt); s['overlay'] = comment_box; return s
    return f

def s_stare(bt, d, tt):      # townsfolk stand in a half circle around the stranger and stare; a kid sneaks a step closer
    u = ez(bt / d); F = -0.6                     # F = the way the stranger faces
    s = with_stranger(lambda *_: base(v3((SX - 8.4, 4.6, SZ + 12.6), (SX - 7.0, 3.6, SZ + 10.4), u), (SX, 1.5, SZ)))(bt, d, tt)
    crowd = []
    for i, (a, r, pose, size, col) in enumerate(((1.5, 1.9, 'stand', 1.0, 1), (-1.5, 1.9, 'shrug', 1.0, 5), (2.45, 2.4, 'shrug', 1.0, 2),
                                                 (-2.45, 2.4, 'stand', 1.0, 4), (0.6, 2.9 - 0.6 * u, 'stand', 0.66, 3))):
        x, z = SX + r * math.sin(F + a), SZ + r * math.cos(F + a)
        crowd.append((stick3d(x, z, math.atan2(SX - x, SZ - z), pose, tt + i, s=size), col))
    dx, dz = SX + 2.6 * math.sin(F - 0.6), SZ + 2.6 * math.cos(F - 0.6)
    s['crowd'] = crowd; s['dogs'] = [(dx, dz, math.atan2(SX - dx, SZ - dz), tt * 3)]
    return s

def s_waveback(bt, d, tt):   # one kid waves at the stranger... and he slowly waves back
    u = ez(bt / d); k = ez((bt - 0.35) / 0.55); F = -0.6
    ux, uz = math.sin(F), math.cos(F); rx, rz = math.cos(F), -math.sin(F)      # toward the kid / to the side
    s = with_stranger(lambda *_: base(v3((SX + 7.6 * ux + 1.9 * rx, 2.0, SZ + 7.6 * uz + 1.9 * rz), (SX + 6.4 * ux + 1.4 * rx, 2.0, SZ + 6.4 * uz + 1.4 * rz), u), (SX, 1.75, SZ)))(bt, d, tt)
    a, b = stranger(tt), stranger(tt, pose='wave')
    s['B'] = [None if p is None else np.array(p, float) * (1 - k) + np.array(q, float) * k for p, q in zip(a, b)]
    x, z = SX + 3.0 * ux + 0.05 * rx, SZ + 3.0 * uz + 0.05 * rz
    s['crowd'] = [(stick3d(x, z, F + math.pi, 'wave', tt, s=0.68), 3)]
    return s

def s_watch(bt, d, tt):      # night, over the stranger's shoulder: he is silently watching the whole town
    u = ez(bt / d); F = -0.75                    # toward Henry's house
    r, side = 5.6 - 1.2 * u, 0.65
    cam = (SX - r * math.sin(F) + side * math.cos(F), 4.3 - 0.3 * u, SZ - r * math.cos(F) - side * math.sin(F))
    tgt = (SX + 12 * math.sin(F), 1.2, SZ + 12 * math.cos(F))
    return sc_(cam, tgt, B=stranger(tt, face=F), crack=7.5, glow=0.8, overlay=red_pulse)

def s_behind(bt, d, tt):     # it gets dark; the stranger slides out from behind Henry, who keeps waving at us
    u = ez(bt / d); k = ez((bt - 0.25) / 0.7); hz = HZ + 1.0     # in front of the house, clear of the roof
    cam = v3((HX + 0.5, 1.9, hz + 4.6), (HX + 0.35, 2.0, hz + 3.9), u)
    x, z = HX + 0.1 + 0.8 * k, hz - 0.9
    s = sc_(cam, (HX + 0.35, 1.95, hz - 0.3), n=0.75 * k, A=stick3d(HX, hz, 0.0, 'wave', tt), B=stick3d(x, z, 0.0, 'stand', tt, s=1.3))
    s['glow'] = (x, 2.2, z + 0.4, 0.7 * k)
    return s

def s_dive(bt, d, tt):       # crash zoom: from high over the town straight down onto the stranger on the 250 lot
    u = ez(min(1.0, bt / (0.55 * d)))
    hs = [(x, z, 1.0, 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
    cam = v3((SX - 26, 46, SZ + 40), (SX - 4.6, 3.2, SZ + 7.2), u)
    tgt = v3((SX - 4, 0, SZ + 2), (SX, 2.0, SZ), u)
    return base(cam, tgt, A=henry('stand', tt), hs=hs, fog=FAR)

def s_hood(bt, d, tt):       # close on the stranger: his hand goes up to the hood... and stops there
    u = ez(bt / d); k = ez((bt - 0.1) / 0.7)
    J = [None if j is None else np.array(j, float) for j in stranger(tt)]
    head, sh = J[0], J[6]
    out = (sh - J[3]) / np.linalg.norm(sh - J[3])     # away from the body, on the side of the raised arm
    hand = J[8] * (1 - k) + (head + out * 0.36 + np.array([0, 0.12 + 0.015 * math.sin(tt * 9), 0])) * k
    J[7] = J[7] * (1 - k) + ((sh + hand) / 2 + out * 0.34 + np.array([0, -0.06, 0])) * k
    J[8] = hand
    s = base(v3((SX - 4.2, 2.5, SZ + 6.0), (SX - 2.9, 2.6, SZ + 4.1), u), (SX, 2.25, SZ))
    s['B'] = J; s['bdark'] = 1.0; s['crack'] = (SX, 0.0, SZ, 9.0)
    return s

def s_newhouse(bt, d, tt):   # the next empty lot: a new house springs up, neighbors cheer
    lots = list(RES_LOTS); new = FREE[0] if FREE else lots.pop()   # full grid: the newest house springs up again
    lx, lz = new
    u = ez(bt / d)
    hs = [(x, z, 1.0, 1 + i) for i, (x, z) in enumerate(lots)] + [(lx, lz, pop(bt, 0.25, 0.45), 1 + len(lots))]
    s = base(v3((lx + 7.0, 10.5, lz + 13.0), (lx + 5.0, 8.0, lz + 10.0), u), (lx, 1.4, lz + 0.8))
    s['houses'] = s['houses'] + hs
    hop = bt > 0.35
    s['crowd'] = [(stick3d(lx - 2.6, lz + 3.4, math.atan2(2.6, -3.4), 'cheer' if hop else 'stand', tt), 2),
                  (stick3d(lx + 2.4, lz + 3.0, math.atan2(-2.4, -3.0), 'cheer' if hop else 'shrug', tt + 1), 4),
                  (stick3d(lx - 0.6, lz + 4.4 , math.pi, 'cheer' if hop else 'stand', tt + 2, s=0.66), 3)]
    s['dogs'] = [(lx + 1.0, lz + 4.8, math.pi + 0.4 * math.sin(tt * 3), tt * 3)]
    return s

def s_note(bt, d, tt):       # the note: the camera circles half way around the stranger and pushes in, glow grows
    u = ez(bt / d)
    a = -0.95 + 0.75 * u                         # orbit angle (from his left side toward his front)
    r = 11.0 - 4.0 * u
    cam = (SX + r * math.sin(a), 3.8 - 0.9 * u, SZ + r * math.cos(a))
    return sc_(cam, (SX, 1.9, SZ), B=stranger(tt), crack=7.5, glow=0.8 + 0.6 * u, overlay=note250)

def s_yourhouse(bt, d, tt):  # payoff of the comment: your own house springs up, sign over the roof, neighbors cheer
    s = s_newhouse(bt, d, tt)
    lx, lz = FREE[0] if FREE else RES_LOTS[-1]
    u = ez(bt / d)                               # look below the house so it stays above the comment box
    s.update(base(v3((lx + 7.5, 11.5, lz + 20.0), (lx + 5.5, 10.0, lz + 17.0), u), (lx, 2.0, lz + 0.8)) | dict(houses=s['houses'], crowd=s['crowd'], dogs=s['dogs']))
    if bt > 0.45:
        s['labels'] = [((lx, 4.6, lz), "YOUR NAME", dict(bg="#27ae60", size=44, s=2.2))]
    return s

COLD = 0.7
def s_open(bt, d, tt):       # cold open: the stranger's eyes rush at us, then a hard cut to sunny Henry
    if bt < COLD: return e7(bt, COLD, tt)
    t = bt - COLD; s = s1(t, d - COLD, tt)
    u = ez(t / (d - COLD)); s['cam'] = v3((HX + 0.35, 1.9, HZ + 4.8), (HX + 0.1, 2.2, HZ + 8.2), u); s['tgt'] = (HX + 0.05, 1.75, HZ)   # pull back to make room
    k1, k2 = pop(t, 0.35, 0.35), pop(t, 0.6, 0.35)     # neighbors jump in on both sides, the dog last
    s['crowd'] = [(stick3d(HX + x, HZ - 0.35, 0.0, 'cheer' if t > t0 + 0.5 else 'wave', tt + i, s=max(0.01, k)), col)
                  for i, (x, k, t0, col) in enumerate(((-1.05, k1, 0.35, 2), (1.1, k2, 0.6, 5))) if k > 0.02]
    if t > 0.8: s['dogs'] = [(HX + 0.75, HZ + 1.0, 0.5, tt * 8)]
    return s

NEWLOTS = [(i, p) for i, (p, r) in enumerate(zip(RES_LOTS, RES)) if r.get('joined_day') == DAY]
ARRIVED = len(NEWLOTS)
def shown(r): return r.get('say_as') or r['name']
NEW = [(RES_LOTS[i], shown(r)) for i, r in enumerate(RES) if r.get('name') and DAY in (r.get('named_day'), r.get('joined_day'))]
COLS = ["#2f7cf6", "#e67e22", "#8e44ad", "#16a085", "#c0392b"]

def signs(cam, tgt, near, s=2.0):
    """Name signs of the named houses in front of the camera; nearest first, signs that would overlap are skipped."""
    out, boxes = [], []
    sc = dict(cam=cam, tgt=tgt)
    for i, ((x, z), q) in enumerate(zip(RES_LOTS, RES)):
        if not q.get('name'): continue
        pr = project(sc, (x, 3.6, z))
        if pr and pr[2] < near: out.append((pr[2], pr[0], pr[1], (x, 3.6, z), i, q))
    labs = []
    for dep, px, py, P, i, q in sorted(out, key=lambda t: t[0]):
        k = max(0.55, min(1.4, 9.0 / dep)) * s; w = (len(shown(q)) * 19 + 50) * k / 2 + 8; h = 36 * k + 6
        if px < 20 or px > 1060: continue
        px = min(max(px, w + 16), 1064 - w)            # the sign is kept inside the frame, like tag() does
        if py < 470 or py > 1500: continue
        if any(abs(px - x2) < w + w2 and abs(py - y2) < h + h2 for x2, y2, w2, h2 in boxes): continue
        boxes.append((px, py, w, h)); labs.append((P, shown(q), dict(bg=COLS[i % 5], size=32, s=s)))
    return labs[::-1]

def s_fly(bt, d, tt):        # flight over the named streets
    u = bt / d
    cam = v3((-3.0, 31.0, 46.0), (0.0, 26.0, 33.0), u); tgt = (cam[0], 0.0, cam[2] - 26.0)
    hs = [(x, z, 1.0, 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
    return base(cam, tgt, A=henry('wave', tt), hs=hs, labels=signs(cam, tgt, 60), fog=FAR)

def s_arrive(bt, d, tt):     # every house that joined today pops up, one after the other
    new = {i: k for k, (i, _) in enumerate(NEWLOTS)}; gap = (d * 0.65) / max(1, ARRIVED)
    hs = [(x, z, pop(bt, 0.15 + gap * new[i], 0.35) if i in new else 1.0, 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
    streets = [round(p[0] / 14) for _, p in NEWLOTS]; st = max(set(streets), key=streets.count)      # the street with most newcomers
    zs = [p[1] for _, p in NEWLOTS if round(p[0] / 14) == st]; cx, z0, z1 = st * 14, max(zs), min(zs)
    u = ez(bt / d); cam = v3((cx + 3.0, 27.0, z0 + 27.0), (cx, 23.0, z0 + 20.0), u)
    labs = [((x, 4.2, z), "NEW", dict(bg="#27ae60", size=32, s=1.9)) for i, (x, z) in NEWLOTS if round(x / 14) == st and bt > 0.3 + gap * new[i]]
    return base(cam, (cx, 0.0, (z0 * 0.6 + z1 * 0.4)), hs=hs, labels=labs, fog=FAR)

def s_meet(lot, name, k):    # one new neighbor: waves in front of the house with the name sign on it
    lx, lz = lot; side = 1 if k % 2 == 0 else -1
    def f(bt, d, tt):
        u = ez(bt / d)
        hs = [(x, z, 1.0, 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
        back = (lz + 2.5) % 14 == 0                # back row: look over the roof of the house in front
        cy, cz = (12.5, 9.5) if back else (7.5, 11.5)
        s = base(v3((lx + side * 3.0, cy, lz + cz), (lx + side * 1.6, cy - 1.0, lz + cz - 1.5), u), (lx, 2.2, lz), hs=hs)
        s['crowd'] = [(stick3d(lx - side * 1.0, lz + 2.2, 0.15 * side, 'cheer' if k % 2 else 'wave', tt + k), (k + 1) % 6)]
        p = E.ease_out_back(min(1, max(0.01, bt / 0.22)))
        s['labels'] = [((lx, 3.9, lz), name, dict(bg=COLS[k % 5], size=44, s=2.2 * p))]
        return s
    return f

meet = []
if ARRIVED:
    meet.append(dict(say=f"{ARRIVED} new {'house' if ARRIVED == 1 else 'houses'} since yesterday!", title=f"+{ARRIVED} NEW {'HOUSE' if ARRIVED == 1 else 'HOUSES'}", scene=s_arrive,
                     sfx=[("pop", 0.2 + 0.25 * i, 0.35) for i in range(min(ARRIVED, 7))], tension=1, min=2.2))
for k, (lot, name) in enumerate(NEW[:8]):
    last = k == len(NEW[:8]) - 1
    meet.append(dict(say=("Say hi to " if k == 0 else "And " if last else "") + name + "!", title="NEW NEIGHBOR!", scene=s_meet(lot, name, k),
                     sfx=[("whoosh", 0.0, 0.35), ("ding", 0.12, 0.4)], tension=1, min=0.9))

_r = np.random.default_rng(24)
FLAKES = [(_r.uniform(0, E.W), _r.uniform(0, E.H), k, _r.uniform(0, 6.28)) for k in _r.uniform(0.25, 1.0, 150) ** 1.6]      # x, y, nearness, phase
def snow(scene):             # snowflakes in front of the 3D picture, below the comment box and the bar; near flakes are bigger and faster
    def f(bt, d, tt):
        s = scene(bt, d, tt); prev = s.get('overlay')
        if getattr(scene, 'cold', False) and bt < COLD: return s     # the cold open stays dark
        def ov(c, sc, bt_, tt_):
            for x, y, k, ph in FLAKES:
                E.circle(c, (x + 26 * math.sin(tt * 1.3 + ph) + 45 * k * tt) % E.W, (y + (120 + 420 * k) * tt) % E.H, 2.5 + 7.5 * k, (1, 1, 1, 0.55 + 0.4 * k))
            if prev: prev(c, sc, bt_, tt_)
        s['overlay'] = ov; return s
    return f

def santa(scene, keys):      # Santa hats (2D, glued to the 3D heads); keys: which figures get one, farthest first ('B', 'crowd', 'A')
    def f(bt, d, tt):
        s = scene(bt, d, tt); prev = s.get('overlay')
        if scene is s_open and bt < COLD: return s
        J = [j for k in keys for j in (s.get(k) and ([q[0] for q in s['crowd']] if k == 'crowd' else [s[k]]) or [])]
        def ov(c, sc, bt_, tt_):
            for j in J:
                a, n = project(sc, j[0]), project(sc, j[1])
                if not a or not n: continue
                r = math.hypot(a[0] - n[0], a[1] - n[1]) * 0.80; ang = math.atan2(a[0] - n[0], n[1] - a[1])
                if r < 6: continue
                w = 0.12 * math.sin(tt_ * 6 + a[0] * 0.01)
                c.save(); c.translate(a[0], a[1]); c.rotate(ang); c.scale(r, r)
                c.move_to(-0.92, -0.62); c.curve_to(-0.8, -1.5, -0.2, -2.0, 0.25, -1.95); c.curve_to(0.9, -1.9, 1.25, -1.5, 1.38 + w, -0.95); c.curve_to(1.1, -1.25, 0.95, -1.2, 0.92, -0.62); c.close_path()
                E.src(c, (0.86, 0.07, 0.09)); c.fill_preserve(); E.src(c, (0.08, 0.02, 0.03)); c.set_line_width(0.06); c.stroke()
                for x, y, q in ((1.38 + w, -0.85, 0.24),): E.circle(c, x, y, q + 0.05, (0.08, 0.02, 0.03)); E.circle(c, x, y, q, (1, 1, 1))
                E.rrect(c, -1.1, -0.86, 2.2, 0.42, 0.21); E.src(c, (1, 1, 1)); c.fill_preserve(); E.src(c, (0.08, 0.02, 0.03)); c.set_line_width(0.06); c.stroke()
                c.restore()
            if prev: prev(c, sc, bt_, tt_)
        s['overlay'] = ov; return s
    f.cold = scene is s_open; return f

STREET = alive(s_street, 'street')
PARKS = alive(s_park, 'park')
SCHOOLS = alive(s_school, 'school')

beats = [
    dict(say=f"In this town, every new {FOL1} adds a house!", title=f"1 {FOL1.upper()} = 1 HOUSE", scene=cut(snow(santa(s_open, ('crowd', 'A'))), snow(s_newhouse)),
         sfx=[("boom", 0.0, 0.6), ("pop", 0.75, 0.4), ("pop", 2.2, 0.6)], tension=1, min=3.9),
    dict(say="Here's what happened so far. It all started with one little house.", title="THE STORY SO FAR",
         scene=snow(cut(STREET, alive(s_park_clue, 'park'))), sfx=[("whoosh", 0.0, 0.5)], tension=1, min=3.3),
    dict(say="Look how big it's getting! We even built a school!" if any(b['name'] == 'school' for b in BUILT) else
         "Look how big it's getting!", title=f"POPULATION: {PEOPLE}",
         scene=snow(cut(SCHOOLS, alive(s_fly, 'street', 'park'))), sfx=[("ding", 0.2, 0.5)], tension=1, min=3.0),
    *meet,
    dict(say="But a few days ago... someone strange moved in.", title="SOMEONE STRANGE MOVED IN", scene=cut(s_watch, e7),
         sfx=[("boom", 0.2, 0.6), ("heartbeat", 0.8, 0.7), ("boom", 1.9, 0.5)], tension=2, pre=0.3, min=3.2),
    dict(say="Nobody knows who he is!", title="WHO IS HE?", scene=cut(s_stare, s_waveback),
         sfx=[("hiss", 0.2, 0.5), ("boom", 1.4, 0.5)], tension=2, min=2.8),
    dict(say=f"He left one note. At 250 {FOL}... we see his face!", title="250 = WE SEE HIS FACE", scene=s_note,
         sfx=[("scratch", 0.3, 0.5)], tension=2, min=4.0),
    dict(say=f"We're at {SUBS}. Only {250 - SUBS} to go!", title=f"{SUBS} / 250", scene=with_bar(cut(alive(with_stranger(s_dive), 'park'), s_hood)),
         sfx=[("heartbeat", 1.4, 0.6)], tension=2, min=2.9),
    dict(say=f"{FOLLOW} to get your house... and find out who he is!", title=f"{FOLLOW.upper()} + SEE WHO HE IS",
         scene=cut(santa(s_behind, ('B', 'A')), alive(with_stranger(s_end), 'street', 'park')),
         sfx=[("whoosh", 0.2, 0.5), ("boom", 0.6, 0.6)], tension=1, min=3.4),
    dict(say="Then write your name in the comments, and we'll put it on your house!", title="WRITE YOUR NAME IN THE COMMENTS",
         scene=with_comment(snow(cut(alive(s_fly, 'street', 'park'), s_yourhouse))), sfx=[("pop", 0.3, 0.4), ("ding", 2.4, 0.5), ("pop", 3.1, 0.5)],
         tension=1, post=1.4, min=4.2),
]
if SUBS >= 250:
    raise SystemExit("250 reached: the stranger reveal is a milestone video, not this script")

STORY = dict(D.STORY, slug=f"henry_video_{TODAY['date']}", tag="STICKY TOWN", population=PEOPLE, beats=beats,
             voices={'n': os.environ.get('HENRY_VOICE', 'am_adam')}, speed=float(os.environ.get('HENRY_SPEED', '1.08')))
