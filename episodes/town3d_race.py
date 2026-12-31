# Sticky Town RACE: Instagram Henry vs YouTube Henry (3D). Same look as the Henry episodes.
# Two towns on one map: Instagram town on the west half (x<0), YouTube town on the east half (x>0).
# 1 follower = 1 house. Numbers come from env IG_FOLLOWERS / YT_FOLLOWERS (defaults below).
# Run: python town3d.py town3d_race out.mp4 [frame list]
import os, json, math
from town3d import stick3d, ez, _lerp
import engine as E
from town3d_ep1 import FAR, NEAR, v3, pop, fogmix, logy

STATE = json.load(open(os.environ.get('STICKY_STATE', os.path.join(os.path.dirname(__file__), '..', 'state', 'town3d.json')), encoding='utf-8'))
IG = int(os.environ.get('IG_FOLLOWERS', 54))
YT = int(os.environ.get('YT_FOLLOWERS', 22))
GOALS = STATE['goals']
DATE = os.environ.get('RACE_DATE', '2026-12-03')

IG_COL, YT_COL = "#d6246e", "#e62117"

def built(n): return [g for g in GOALS if n >= g['followers']]
def nxt(n): return next((g for g in GOALS if n < g['followers']), GOALS[-1])

# ---------------------------------------------------------------- the two towns
HALL_BLOCK = (14, -14)                # where the renderer draws the real 3D town hall (YouTube side)
IG_HALL_BLOCK = (-14, -14)            # Instagram's own hall: drawn when townhall = 2
HALL_AT = next(g['followers'] for g in GOALS if g['name'] == 'townhall')
YT_HALL, IG_HALL = YT >= HALL_AT, IG >= HALL_AT
assert YT_HALL or not IG_HALL, 'the renderer cannot draw only an Instagram hall'

def make_town(home_block, side, n, park_block, hall_block=None):
    hx, hz = home_block
    house0 = (hx - 2.5, hz + 2.5)
    henry_at = (house0[0], house0[1] + 2.05)
    cols = [-42, -28, -14] if side < 0 else [14, 28, 42]
    blocks = [(x, z) for x in cols for z in (-42, -28, -14, 0, 14, 28) if (x, z) not in (park_block, hall_block)]
    blocks.sort(key=lambda b: (abs(b[0] - hx) + abs(b[1] - hz), -b[1]))
    four = ((-2.5, 2.5), (2.5, 2.5), (-2.5, -2.5), (2.5, -2.5))
    nine = [(ox, oz) for oz in (3.2, 0.0, -3.2) for ox in (-3.2, 0.0, 3.2)]
    sixteen = [(ox, oz) for oz in (3.6, 1.2, -1.2, -3.6) for ox in (-3.6, -1.2, 1.2, 3.6)]
    pack = n > len(blocks) * 4 - 1          # big town: 9 smaller houses per block (home block stays 4 big lots)
    dense = n > 3 + (len(blocks) - 1) * 9   # very big town: 16 tiny houses per block
    huge = n > 3 + (len(blocks) - 1) * 16   # 25 mini houses per block
    twentyfive = [(ox, oz) for oz in (3.8, 1.9, 0.0, -1.9, -3.8) for ox in (-3.8, -1.9, 0.0, 1.9, 3.8)]
    giant = n > 3 + (len(blocks) - 1) * 25  # 36 mini houses per block
    thirtysix = [(ox, oz) for oz in (3.9, 2.34, 0.78, -0.78, -2.34, -3.9) for ox in (-3.9, -2.34, -0.78, 0.78, 2.34, 3.9)]
    small_lay, small_sc = (thirtysix, 0.3) if giant else (twentyfive, 0.36) if huge else (sixteen, 0.45) if dense else (nine, 0.6)
    lots = []
    for bx, bz in blocks:
        small = pack and (bx, bz) != home_block
        for ox, oz in (small_lay if small else four):
            lots.append((bx + ox, bz + oz, small_sc if small else 1.0))
    lots.remove((house0[0], house0[1], 1.0))
    assert n <= len(lots), f'no room for {n} houses'
    return dict(house0=house0, henry=henry_at, lots=lots[:n], free=[l[:2] for l in lots[n:n + 6]], park=park_block, n=n)

IGT = make_town((-28, 0), -1, IG, (-14, 0), IG_HALL_BLOCK if IG_HALL else None)
YTT = make_town((28, 0), 1, YT, (14, 0), HALL_BLOCK if YT_HALL else None)

def houses_for(T, k0, popfrom=None, bt=0.0, step=0.04):
    out = [(T['house0'][0], T['house0'][1], 1.0, k0)]
    for i, (x, z, sc) in enumerate(T['lots']):
        s = 1.0 if popfrom is None else pop(bt, popfrom + step * i)
        out.append((x, z, s * sc, k0 + 1 + i))
    return out

def park_ghost(T, n):
    is_built = n >= GOALS[0]['followers']
    g = dict(kind='park', x=T['park'][0], z=T['park'][1], sc=0.6, ly=6, p=1.0, a=1.0 if is_built else 0.4)
    lab = ((g['x'], g['ly'] * g['sc'], g['z']), "PARK BUILT!" if is_built else "PARK · 50",
           dict(bg="#27ae60" if is_built else "#0b6fa8", size=32, s=2.0))
    return g, lab

def henryA(pose, t): return stick3d(IGT['henry'][0], IGT['henry'][1], 0.0, pose, t)
def henryB(pose, t): return stick3d(YTT['henry'][0], YTT['henry'][1], 0.0, pose, t)

def tagA(a=1.0, s=1.6): return ((IGT['henry'][0], 2.7, IGT['henry'][1]), "INSTAGRAM HENRY", dict(bg=IG_COL, size=34, s=s, a=a))
def tagB(a=1.0, s=1.6): return ((YTT['henry'][0], 2.7, YTT['henry'][1]), "YOUTUBE HENRY", dict(bg=YT_COL, size=34, s=s, a=a))

def scene(cam, tgt, A=None, B=None, hs=None, labels=None, gh=None, fog=FAR, lots=None, arrow=None):
    return dict(cam=cam, tgt=tgt, A=B, B=A,   # the renderer puts the yellow cap on A: that is YouTube Henry, like in the daily videos
                houses=hs or [], lots=lots or [], labels=labels or [],
                build=dict(townhall=2.0 if IG_HALL else 1.0 if YT_HALL else 0.0), ghosts=gh or [], fog=fog, arrow=arrow, tmax=420.0)

def all_houses(): return houses_for(IGT, 0) + houses_for(YTT, 3)

def both_ghosts():
    g1, l1 = park_ghost(IGT, IG); g2, l2 = park_ghost(YTT, YT)
    return [g1, g2], [l1, l2]

def close(T):
    hx, hz = T['henry']
    return (hx + 0.4, 1.75, hz + 4.2), (hx, 1.8, hz - 0.3)

# wide shot: camera west of the map looking almost straight down -> Instagram bottom, YouTube top
WIDE_CAM, WIDE_TGT = (-14, 175, 0), (0, 0, 0)
WFOG = 0.000004
def town_cam(T):
    cx = sum(p[0] for p in T['lots'] + [T['house0']]) / (len(T['lots']) + 1)
    cz = sum(p[1] for p in T['lots'] + [T['house0']]) / (len(T['lots']) + 1)
    sp = 30 + 4 * math.sqrt(max(1, T['n']))
    return (cx, sp, cz + sp * 0.75), (cx, 0, cz - 2)

# ---------------------------------------------------------------- scenes
def s_ig_hi(bt, d, tt):
    c, g = close(IGT); u = ez(bt / d)
    return scene(v3((c[0], 1.8, c[2] + 0.8), c, u), g, A=henryA('wave', tt), B=henryB('stand', tt),
                 hs=all_houses(), labels=[tagA(min(1, bt * 3), 1.4)], fog=NEAR)

def s_yt_hi(bt, d, tt):
    c, g = close(YTT); u = ez(bt / d)
    return scene(v3((c[0], 1.8, c[2] + 0.8), c, u), g, A=henryA('stand', tt), B=henryB('wave', tt),
                 hs=all_houses(), labels=[tagB(min(1, bt * 3), 1.4)], fog=NEAR)

def s_race(bt, d, tt):     # rise from YouTube Henry to the wide view of both towns
    u = ez(min(1, bt / (d * 0.8)))
    c0, t0 = close(YTT)
    cam = (_lerp(c0[0], WIDE_CAM[0], u), logy(c0[1], WIDE_CAM[1], u), _lerp(c0[2], WIDE_CAM[2], u))
    gh, gl = both_ghosts()
    labs = [((-28, 6, 0), "INSTAGRAM TOWN", dict(bg=IG_COL, size=40, s=2.6, a=max(0, u * 2 - 1))),
            ((20, 6, 0), "YOUTUBE TOWN", dict(bg=YT_COL, size=40, s=2.6, a=max(0, u * 2 - 1)))]
    return scene(cam, v3(t0, WIDE_TGT, u), A=henryA('wave', tt), B=henryB('wave', tt), hs=all_houses(),
                 gh=[dict(g, a=g['a'] * max(0, u * 2 - 1)) for g in gh], labels=labs,
                 fog=math.exp(_lerp(math.log(NEAR), math.log(WFOG), u)))

def s_ig_town(bt, d, tt):  # Instagram houses pop in, park built
    c, g = town_cam(IGT)
    gh, gl = both_ghosts()
    hs = houses_for(IGT, 0, popfrom=0.2, bt=bt, step=min(0.04, (d * 0.6) / max(1, IG))) + houses_for(YTT, 3)
    hall = ((IG_HALL_BLOCK[0], 9.5, IG_HALL_BLOCK[1] - 1.6), "TOWN HALL BUILT!", dict(bg="#27ae60", size=32, s=2.0))
    return scene(c, g, A=henryA('cheer', tt), B=henryB('stand', tt), hs=hs, gh=gh,
                 labels=[hall if IG_HALL else gl[0], tagA(s=1.5)] if bt > d * 0.55 else [tagA(s=1.5)])

def s_yt_town(bt, d, tt):
    c, g = town_cam(YTT)
    gh, gl = both_ghosts()
    hs = houses_for(IGT, 0) + houses_for(YTT, 3, popfrom=0.2, bt=bt, step=min(0.06, (d * 0.6) / max(1, YT)))
    lots = [(x, z, 1.0, 0.0) for (x, z) in YTT['free']] if YT < 68 else []
    hall = ((HALL_BLOCK[0], 9.5, HALL_BLOCK[1] - 1.6), "TOWN HALL BUILT!", dict(bg="#27ae60", size=32, s=2.0))
    return scene(c, g, A=henryA('stand', tt), B=henryB('shrug' if bt > d * 0.6 else 'stand', tt), hs=hs, gh=gh,
                 labels=[hall if YT_HALL and bt > d * 0.45 else gl[1], tagB(s=1.5)], lots=lots)

def s_wide(bt, d, tt, poseA='cheer', poseB='stand', zoom=0.0):
    u = ez(bt / d)
    gh, gl = both_ghosts()
    cam = (WIDE_CAM[0], WIDE_CAM[1] * (1 - zoom * 0.25 * u), WIDE_CAM[2])
    labs = gl + [((-28, 6, 0), f"INSTAGRAM · {IG}", dict(bg=IG_COL, size=40, s=2.6)),
                 ((28, 6, 0), f"YOUTUBE · {YT}", dict(bg=YT_COL, size=40, s=2.6))]
    return scene(cam, WIDE_TGT, A=henryA(poseA, tt), B=henryB(poseB, tt), hs=all_houses(), gh=gh, labels=labs, fog=WFOG)

def s_lead(bt, d, tt):
    return s_wide(bt, d, tt, 'cheer' if IG >= YT else 'sad', 'cheer' if YT > IG else 'sad', zoom=0.25)

def s_best(bt, d, tt):     # slow drift over both towns, next goals as holograms
    u = ez(bt / d)
    gh, gl = both_ghosts()
    cam = v3((-40, 120, 70), (-60, 95, 40), u)
    return scene(cam, (0, 0, 0), A=henryA('wave', tt), B=henryB('wave', tt), hs=all_houses(), gh=gh, labels=gl, fog=WFOG)

def s_team(bt, d, tt):     # Instagram Henry then YouTube Henry, both waving
    half = False                                   # YouTube-only post: stay on YouTube Henry
    T = YTT
    c, g = town_cam(T)
    c = (c[0], c[1] * 0.55, T['henry'][1] + c[1] * 0.45)
    g = (T['henry'][0], 1.5, T['henry'][1] - 3)
    return scene(c, g, A=henryA('cheer', tt), B=henryB('cheer', tt), hs=all_houses(),
                 labels=[tagA(s=1.8) if half else tagB(s=1.8)], fog=FAR)

def s_cta(bt, d, tt):
    u = ez(max(0, bt - 0.3) / (d - 0.6))
    gh, gl = both_ghosts()
    cam = (WIDE_CAM[0] - 30 * u, WIDE_CAM[1] + 40 * u, WIDE_CAM[2] + 60 * u)
    labs = gl + [((-28, 6, 0), f"INSTAGRAM · {IG}", dict(bg=IG_COL, size=40, s=2.6)),
                 ((28, 6, 0), f"YOUTUBE · {YT}", dict(bg=YT_COL, size=40, s=2.6))]
    return scene(cam, WIDE_TGT, A=henryA('wave', tt), B=henryB('wave', tt), hs=all_houses(), gh=gh, labels=labs, fog=WFOG)

# ---------------------------------------------------------------- scoreboard (replaces POPULATION hud)
def scoreboard(c, story):
    for x, txt, col in ((540 - 215, f"INSTAGRAM {IG}", IG_COL), (540 + 215, f"YOUTUBE {YT}", YT_COL)):
        E.rrect(c, x - 195, 150, 390, 64, 18); E.src(c, col); c.fill_preserve()
        E.src(c, (1, 1, 1, 0.9)); c.set_line_width(4); c.stroke()
        E.text(c, txt, x, 182, 34, "#ffffff")
    E.rrect(c, 540 - 34, 158, 68, 48, 12); E.src(c, (0.05, 0.05, 0.07, 0.95)); c.fill()
    E.text(c, "VS", 540, 182, 28, "#ffe600")

# ---------------------------------------------------------------- script
lead = abs(IG - YT)
leader, trailer = ("Instagram", "YouTube") if IG >= YT else ("YouTube", "Instagram")
ig_built = built(IG); yt_built = built(YT)

def bl(b): return b[-1]['label'].lower()
yt_line = f"I have {YT} houses" + (f"... and a {bl(yt_built)}!" if yt_built else "!")
ig_line = f"He has {IG} houses" + (f"... and a {bl(ig_built)}!" if ig_built else "!")
reaction = "It's a tie!" if not lead else f"I'm winning by {lead}!" if YT > IG else f"He's winning by {lead}!"

# Opening (user, 2026-12-25): the rivalry in the first seconds, then the rule, then the real score. YouTube Henry tells it.
beats = [
    dict(say="Hey, I'm Henry.", scene=s_yt_hi, sfx=[("pop", 0.1, 0.4)], tension=0, min=1.2),
    dict(say="And that guy? That's also Henry.", scene=s_ig_hi, sfx=[("pop", 0.1, 0.4)], tension=0, min=1.8),
    dict(say="And we're at war! Every subscriber builds me a house. Every Instagram follower builds him one.",
         title="1 FOLLOWER = 1 HOUSE", title_size=62, scene=s_race, sfx=[("whoosh", 0.0, 0.6)], tension=1, min=3.4),
    dict(say=f"And right now? {YT} to {IG}. {reaction}",
         title=f"{leader.upper()} LEADS BY {lead}" if lead else "IT'S A TIE!", title_size=66, scene=s_lead,
         sfx=[("ding", 0.2, 0.5)], tension=2, drop=True, min=2.4),
    dict(say=yt_line, title=f"YOUTUBE: {YT}", title_col="#ffffff", title_box=YT_COL, scene=s_yt_town,
         sfx=[("pop", 0.3, 0.5)], tension=1, min=2.8),
    dict(say=ig_line, title=f"INSTAGRAM: {IG}", title_col="#ffffff", title_box=IG_COL, scene=s_ig_town,
         sfx=[("pop", 0.3, 0.5), ("ding", 2.4, 0.5)], tension=1, min=3.2),
    dict(say="So... who will build the most beautiful town?", title="WHO BUILDS THE BEST TOWN?", scene=s_best,
         tension=2, min=2.8),
    # posted on YouTube only: the audience is Team YouTube
    dict(say="Come on, help me catch up!" if IG > YT else "Help me stay ahead!" if YT > IG else "Help me take the lead!",
         title="TEAM YOUTUBE!", title_col="#ffffff", title_box=YT_COL, scene=s_team, tension=1, min=2.6),
    dict(say="Subscribe, and write your name in the comments to get your own house!", title="SUBSCRIBE + COMMENT!",
         scene=s_cta, sfx=[("whoosh", 0.4, 0.6)], tension=1, post=1.2, min=4.0),
]

STORY = dict(slug=f"henry_race_{DATE}", mood="warm", tag="STICKY TOWN · RACE", speed=1.25, music_gain=0.5,
             population=IG + YT, voices={'n': 'am_fenrir'}, beats=beats, hud_fn=scoreboard, pron={})
