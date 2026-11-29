# Sticky Town: Growing the Town - Episode 1 (3D). An empty city grid; Henry alone; holograms of what the town should have.
import math
from town3d import stick3d, ez, _lerp
import engine as E

# city: 14m blocks centred on multiples of 14, roads between them, lots at block-centre +-2.5
HOUSE0 = (-2.5, 2.5)                       # Henry's house (front row of block (0,0))
HX, HZ = -2.5, 4.55                        # Henry stands in front of it
LOTS = [(2.5, 2.5), (-2.5, -2.5), (2.5, -2.5), (-16.5, 2.5), (-11.5, 2.5), (-16.5, -2.5),
        (-2.5, 16.5), (2.5, 16.5), (-2.5, 11.5), (2.5, 11.5), (-16.5, 16.5), (-11.5, 16.5)]
FAR = 0.000012
NEAR = 0.00016

GHOSTS = [
    dict(kind='park', x=14, z=0, sc=0.6, ly=6, label="PARK · 50 FOLLOWERS"),
    dict(kind='school', x=-14, z=-14, sc=0.55, ly=13, label="SCHOOL · 100 FOLLOWERS"),
    dict(kind='townhall', x=14, z=-14, sc=0.45, ly=13, label="TOWN HALL · 250 FOLLOWERS"),
    dict(kind='downtown', x=0, z=-14, sc=0.5, ly=30, label="DOWNTOWN · 500 FOLLOWERS"),
    dict(kind='stadium', x=0, z=-28, sc=0.42, ly=11, label="STADIUM · 1,000 FOLLOWERS"),
]

def v3(a, b, u): return tuple(_lerp(a[i], b[i], u) for i in range(3))
def pop(bt, at, d=0.3):
    if bt < at: return 0.0
    return max(0.0, E.ease_out_back((bt - at) / d))
def logy(y0, y1, u): return y0 * (y1 / y0) ** u
def fogmix(u): return math.exp(_lerp(math.log(NEAR), math.log(FAR), u))

def lots(built=()):
    return [(x, z, 0.0 if (x, z) in built else 1.0, 0.0) for (x, z) in LOTS]

def ghosts(alpha=1.0, labels=True):
    gs, labs = [], []
    for g in GHOSTS:
        gs.append(dict(g, p=1.0, a=alpha))
        if labels:
            labs.append(((g['x'], g['ly'] * g['sc'], g['z']), g['label'], dict(bg="#0b6fa8", size=32, s=1.9, a=alpha)))
    return gs, labs

def henry_tag(a=1.0, s=2.0):
    return ((HX, 2.7, HZ), "HENRY", dict(bg="#e67e22", size=36, s=s, a=a))

def base(cam, tgt, A=None, houses=None, lots_=None, labels=None, arrow=None, gh=None, fog=NEAR):
    hs = [(HOUSE0[0], HOUSE0[1], 1.0, 0)] + (houses or [])
    return dict(cam=cam, tgt=tgt, A=A, B=None, houses=hs, lots=lots_ if lots_ is not None else lots(),
                labels=labels or [], arrow=arrow, ghosts=gh or [], fog=fog)

def henry(pose, t):
    return stick3d(HX, HZ, 0.0, pose, t)

CLOSE_CAM, CLOSE_TGT = (HX + 0.4, 1.75, HZ + 4.2), (HX, 1.8, HZ - 0.3)
HIGH_CAM, HIGH_TGT = (0, 88, 46), (0, 0, -10)

def rocket(u, c0=CLOSE_CAM, t0=CLOSE_TGT, c1=HIGH_CAM, t1=HIGH_TGT):
    return (_lerp(c0[0], c1[0], u), logy(c0[1], c1[1], u), _lerp(c0[2], c1[2], u)), v3(t0, t1, u)

# ---------------------------------------------------------------- beats (narrator only; Henry just waves)
def s1(bt, d, tt):  # Hey! This is Henry.
    u = ez(bt / d)
    return base(v3((HX + 0.4, 1.8, HZ + 5.0), CLOSE_CAM, u), CLOSE_TGT, A=henry('wave', tt))

def s2(bt, d, tt):  # Right now, he's all alone in Sticky Town. -> rocket up over the empty city
    u = ez(bt / d)
    cam, tgt = rocket(u)
    gh, _ = ghosts(alpha=max(0, (u - 0.6) * 2.5), labels=False)
    return base(cam, tgt, A=henry('wave', tt), gh=gh, labels=[henry_tag(min(1, max(0, u - 0.45) * 3))],
                fog=fogmix(u), arrow=(HX, 3.6, HZ) if u > 0.8 else None)

def s3(bt, d, tt):  # But this town is supposed to have... -> glide over the holograms
    u = ez(bt / d)
    gh, gl = ghosts()
    return base(v3(HIGH_CAM, (1, 76, 36), u), v3(HIGH_TGT, (0, 0, -13), u), A=henry('stand', tt), gh=gh,
                labels=gl + [henry_tag()], fog=FAR)

def s4(bt, d, tt):  # Every new follower moves in, with their own house.
    u = ez(bt / d)
    houses = [(x, z, pop(bt, 0.3 + 0.09 * i), 1 + i) for i, (x, z) in enumerate(LOTS)]
    built = [l for i, l in enumerate(LOTS) if bt > 0.3 + 0.09 * i]
    gh, _ = ghosts(alpha=0.4, labels=False)
    return base(v3((-7, 34, 44), (-7, 38, 48), u), (-7, 0, 5), A=henry('cheer', tt), houses=houses,
                lots_=lots(built=built), gh=gh, labels=[henry_tag(s=1.6)], fog=FAR)

def s5(bt, d, tt):  # Follow, comment your name, and help Henry get there! -> wave, then zoom out
    u = ez(max(0, bt - 0.4) / (d - 0.9))
    cam, tgt = rocket(min(1, u), c1=(0, 95, 52), t1=(0, 0, -12))
    gh, gl = ghosts(alpha=min(1, u * 1.5), labels=u > 0.6)
    return base(cam, tgt, A=henry('wave', tt), gh=gh, labels=gl + [henry_tag(min(1, max(0, u - 0.5) * 3))], fog=fogmix(min(1, u)))

STORY = dict(
    slug="town3d_ep1", mood="warm", tag="STICKY TOWN · EP 1", speed=1.25, music_gain=0.5, population=0,
    voices={'n': 'am_fenrir'},
    beats=[
        dict(say="Hey! This is Henry.", title="THIS IS HENRY", scene=s1, sfx=[("pop", 0.1, 0.4)], tension=0, min=1.6),
        dict(say="Right now, he's all alone in Sticky Town.", title="POPULATION: 0", scene=s2, sfx=[("whoosh", 0.0, 0.6)], tension=0, min=2.9),
        dict(say="But this town is supposed to have a park. A school. A town hall. A whole downtown. Even a stadium!",
             title="BIG PLANS", scene=s3, tension=1, min=4.0),
        dict(say="Every new follower moves in, with their own house.", title="1 FOLLOWER = 1 NEIGHBOR", scene=s4,
             sfx=[("pop", 0.3, 0.4), ("pop", 0.6, 0.4), ("pop", 0.9, 0.4)], tension=1, drop=True, min=2.6),
        dict(say="Follow, comment your name, and help Henry get there!", title="HELP HENRY GET THERE", scene=s5,
             sfx=[("whoosh", 0.4, 0.6)], tension=1, post=1.2, min=4.2),
    ])
