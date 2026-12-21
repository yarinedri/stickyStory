# After the 250 reveal (YouTube town): the portal story in ONE UNCUT SHOT - one camera, one walk, one voice take (user, 2026-12-21:
# "the videos are not smooth, too many cuts, robotic"). No titles, no jumps. Everything is timed to the words of the narration.
# Narration: narration/<name>.wav + .json (word times), text like a person telling a story. Henry tells it himself.
# Run: STICKY_STATE=../state/town3d.json python town3d.py town3d_invasion out.mp4 [frame list]     (frames are 60 per second)
import os, json, math
import numpy as np
import engine as E
import town3d as T
import town3d_daily as D
from town3d import stick3d, ez
from town3d_daily import base, RES, RES_LOTS, FAR, NEAR, TODAY, STATE, DAY
from town_life import cars, park

E.FPS = int(os.environ.get('FPS', 60))
HERE = os.path.dirname(os.path.abspath(__file__))
NAME = os.environ.get('NARRATION', f'portal_day{DAY}')
NARR = dict(wav=os.path.join(HERE, '..', 'narration', NAME + '.wav'), json=os.path.join(HERE, '..', 'narration', NAME + '.json'), lead=0.15, tail=0.7)
WORDS = [(a + NARR['lead'], z + NARR['lead'], w) for ch in json.load(open(NARR['json'], encoding='utf-8')) for a, z, w in ch]
TEXT = [w.lower().strip('.,!?') for _, _, w in WORDS]
END = WORDS[-1][1] + NARR['tail']

def at(phrase, last=False):              # time when a phrase of the narration starts (last=True: when it ends)
    p = [w.strip('.,!?') for w in phrase.lower().split()]
    for i in range(len(TEXT)):
        if TEXT[i:i + len(p)] == p: return WORDS[i + len(p) - 1][1] if last else WORDS[i][0]
    raise SystemExit(f"narration has no '{phrase}'")

T_HOUSE, T_DAVID, T_HUM, T_KEN = at('a new house'), at("that one's"), at("that's humayon"), at("that's ken")
T_HEY, T_GREAT, T_250, T_THING = at('hey ken'), at('and it was'), at('two fifty'), at('and this thing')
T_YEAH, T_NIGHT, T_WALK, T_HEAR = at('yeah'), at('but last night'), at('walking past'), at('and i hear')
T_CLOSER, T_EYES, T_LOT = at('so i get closer'), at('eyes in there'), at('a lot of eyes')
T_C1, T_C2, T_C3 = at('two fifty five'), at('two fifty six'), at('two fifty seven')
T_HITS, T_500, T_NEED, T_IF = at("and that's when"), at("they're waiting"), at('gonna need'), at('if you want')
T_SO = at('so yeah') - 0.1
T_SUB, T_DOOR, T_JUST = at('subscribe and tell'), at('and i\'ll put'), at('just')

def lot(name): return next(p for p, r in zip(RES_LOTS, RES) if r['name'] == name)
DAVID, HUM, KEN = lot('DavidWeber-d2o'), lot('HumayonHabibzada'), lot('Ken-4cast')
PX, PZ, PR = 0.0, -14.0, 2.5             # the portal, on the empty lot next to the town hall
GAG = (3.2, -10.9)                       # the last free house: right next to the portal

# ---------------------------------------------------------------- smooth paths: keyframes -> splines -> a little extra smoothing
def pchip(t, y):
    h = np.diff(t); d = np.diff(y) / h; m = np.zeros(len(t)); m[0], m[-1] = d[0], d[-1]
    for i in range(1, len(t) - 1):
        if d[i - 1] * d[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]; m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    return h, m
class Path:
    def __init__(self, keys, soft=0.45):
        t = np.array([k[0] for k in keys], float); P = np.array([k[1] for k in keys], float)
        self.g = np.arange(-1.5, END + 3, 1 / 120); G = np.clip(self.g, t[0], t[-1]); out = []
        for c in range(P.shape[1]):
            h, m = pchip(t, P[:, c]); i = np.clip(np.searchsorted(t, G, 'right') - 1, 0, len(h) - 1); u = (G - t[i]) / h[i]
            out.append((1 + 2 * u) * (1 - u) ** 2 * P[i, c] + u * (1 - u) ** 2 * h[i] * m[i] + u * u * (3 - 2 * u) * P[i + 1, c] + u * u * (u - 1) * h[i] * m[i + 1])
        k = np.exp(-0.5 * (np.arange(-150, 151) / 120 / soft) ** 2); k /= k.sum()
        self.v = np.stack([np.convolve(np.pad(o, 150, 'edge'), k, 'valid') for o in out], 1)
    def __call__(self, t): return np.array([np.interp(t, self.g, self.v[:, c]) for c in range(self.v.shape[1])])

# Henry's walk: along the road past the new houses -> around the corner to the portal -> close -> backs off -> runs to the front
HP = Path([(0.0, (-31.8, -22.3)), (T_DAVID, (-29.6, -22.3)), (T_HUM, (-26.4, -22.4)), (T_KEN, (-21.2, -22.4)), (T_GREAT, (-15.6, -21.9)), (T_250, (-9.6, -21.3)), (T_THING, (-6.2, -20.6)),
           (T_YEAH, (-3.2, -18.9)), (T_NIGHT, (-2.6, -19.0)), (T_HEAR, (-0.4, -18.7)), (T_CLOSER, (0.0, -18.2)), (T_EYES, (0.1, -16.9)), (T_LOT, (0.1, -16.8)),
           (T_HITS, (0.0, -17.0)), (T_500, (-0.4, -17.9)), (T_SO + 0.3, (-1.4, -18.2)), (T_SO + 1.3, (-4.3, -16.6)), (T_SO + 2.6, (-4.0, -11.4)), (T_SUB, (0.9, -9.7)), (END + 1, (1.25, -9.6))], 0.35)
_v = np.gradient(HP.v, HP.g, axis=0); _sp = np.hypot(_v[:, 0], _v[:, 1]); _dist = np.cumsum(_sp) / 120
# where he looks: 1 = the way he walks, 0 = at the given point
CAM = 'cam'; PORTAL = (PX, PZ)
LOOK = [(0.0, CAM), (T_DAVID - 0.2, DAVID), (T_HUM - 0.1, HUM), (T_KEN - 0.1, KEN), (T_GREAT, CAM), (T_THING + 0.15, PORTAL), (T_YEAH - 0.1, CAM), (T_NIGHT + 0.2, None), (T_HEAR, PORTAL), (T_HITS, CAM), (T_SO + 0.3, None), (T_SUB - 0.2, CAM), (END, CAM)]

# the camera: starts above the new street, comes down to Henry, walks with him, swings around him to the portal, pulls back and up
CP = Path([(0.0, (-28.6, 11.5, -14.6)), (T_HOUSE, (-28.4, 11.0, -14.8)), (T_DAVID, (-29.4, 9.6, -15.8)), (T_HUM + 0.35, (-27.6, 7.6, -17.0)), (T_KEN + 0.25, (-23.4, 4.6, -18.9)), (T_GREAT, (-19.6, 3.2, -20.1)),
           (T_250, (-13.4, 2.9, -21.3)), (T_THING, (-10.0, 3.2, -21.9)), (T_YEAH, (-6.6, 2.9, -21.9)), (T_NIGHT, (-5.6, 2.9, -22.2)), (T_HEAR, (-2.9, 2.9, -22.6)),
           (T_CLOSER, (-1.7, 2.8, -21.9)), (T_EYES, (-0.9, 2.8, -20.3)), (T_C1, (-0.7, 2.9, -19.7)), (T_C3, (-0.6, 3.0, -19.1)), (T_HITS, (-0.7, 2.6, -20.4)),
           (T_500, (-1.0, 2.5, -21.9)), (T_SO, (-2.4, 3.2, -23.0)), (T_NEED + 0.3, (-8.6, 7.6, -21.5)), (T_IF - 0.1, (-10.6, 10.4, -12.5)), (T_SUB + 0.2, (-3.6, 7.0, -4.8)), (T_DOOR, (1.4, 4.0, -4.7)), (T_JUST, (2.4, 3.2, -4.75)), (END, (2.4, 3.05, -4.9))], 0.5)
def hp3(t, y=1.75): p = HP(t); return (p[0], y, p[1])
CT = Path([(0.0, (-28.4, 0.0, -29.4)), (T_DAVID, (-29.8, 0.9, -29.4)), (T_HUM + 0.45, (-26.4, 1.3, -29.0)), (T_KEN + 0.25, (-18.6, 1.7, -23.9)), (T_GREAT, hp3(T_GREAT, 1.8)), (T_250, hp3(T_250, 1.8)),
           (T_THING, (-3.6, 2.2, -18.6)), (T_YEAH, (-1.4, 2.3, -16.2)), (T_NIGHT, (-1.0, 2.3, -16.2)), (T_HEAR, (-0.2, 2.4, -16.2)), (T_CLOSER, (0.0, 2.5, -15.6)),
           (T_EYES, (0.0, 2.8, -14.0)), (T_C3, (0.0, 2.85, -14.0)), (T_HITS, (0.0, 2.3, -15.6)), (T_500, (-0.3, 2.1, -16.4)), (T_SO, (-0.5, 2.2, -15.6)), (T_NEED + 0.3, (-0.6, 1.9, -13.8)),
           (T_IF - 0.1, (0.4, 1.4, -13.0)), (T_SUB + 0.2, (1.4, 1.6, -11.6)), (T_JUST, (2.15, 2.2, -11.0)), (END, (2.15, 2.25, -11.0))], 0.5)

def clearance():                         # the lens must never touch a house, a tree or a building
    H = [(x, z, 1.75, 1.6, 3.6) for x, z in RES_LOTS + [D.HOUSE0]] + [(-14, -15.2, 4.6, 2.7, 6.5), (GAG[0], GAG[1], 1.4, 1.3, 2.9), (14, -15.6, 4.5, 3.4, 10)]
    TR = [(5.15, 5.15), (-5.15, 5.15), (8.85, 5.15), (-8.85, -8.85), (19.15, -8.85), (-19.15, 5.15), (5.15, -19.15), (-8.85, -19.15)]
    bad = []
    for t in np.arange(0, END, 0.05):
        c = CP(t)
        for x, z, a, b, h in H:
            if abs(c[0] - x) < a + 0.4 and abs(c[2] - z) < b + 0.4 and c[1] < h + 0.3: bad.append((round(t, 2), 'house', (x, z)))
        for x, z in TR:
            if math.dist((c[0], c[1], c[2]), (x, 2.5, z)) < 2.0: bad.append((round(t, 2), 'tree', (x, z)))
    v = np.linalg.norm(np.diff(CP.v, axis=0), axis=1) * 120; print('camera: max speed %.1f m/s, touches: %s' % (v.max(), bad[:6]))
    return bad

# ---------------------------------------------------------------- body language: poses melt into each other
_POSE = T.POSE
def _pose(name, t): return name if isinstance(name, dict) else _POSE(name, t)
T.POSE = _pose
stick3d.__globals__['POSE'] = _pose
def mix(a, b, u):
    return {k: tuple(x + (y - x) * u for x, y in zip(a[k], b[k])) if isinstance(a[k], tuple) else a[k] + (b[k] - a[k]) * u for k in a}
ACT = [(0.0, 'talk'), (T_DAVID - 0.1, 'point'), (T_HUM - 0.1, 'point2'), (T_HEY - 0.15, 'wave'), (T_GREAT, 'talk'), (T_THING + 0.3, 'shock'), (T_YEAH, 'shrug'), (T_NIGHT + 0.2, 'talk'),
       (T_HEAR, 'lean'), (T_LOT, 'shock'), (T_C1, 'lean'), (T_HITS + 0.2, 'shock'), (T_500, 'talk2'), (T_SO + 0.3, 'stand'), (T_SUB - 0.2, 'talk'), (T_DOOR, 'point'), (T_JUST, 'shrug'), (END + 9, 'shrug')]
def arms(name, t):
    s = _POSE('stand', t)
    if name in ('talk', 'talk2'):       # hands move while he talks
        a = 1.4 if name == 'talk2' else 1.0
        s.update(aL=(0.35 + 0.18 * math.sin(t * 3.1), 0.3, (1.05 + 0.32 * math.sin(t * 4.3 + 1)) * a, 0.35), aR=(0.3 + 0.2 * math.sin(t * 2.7 + 2), 0.3, (0.95 + 0.4 * math.sin(t * 3.7)) * a, 0.35), tilt=0.05 * math.sin(t * 2.3))
    elif name == 'point': s.update(aR=(1.3, 0.35, 1.42 + 0.06 * math.sin(t * 5), 0.25), aL=(0.2, 0.2, 0.5, 0.2))
    elif name == 'point2': s.update(aL=(1.3, 0.35, 1.42 + 0.06 * math.sin(t * 5), 0.25), aR=(0.2, 0.2, 0.5, 0.2))
    elif name == 'lean': s.update(lean=0.22, tilt=0.1, aL=(0.1, 0.25, 0.5, 0.2), aR=(0.1, 0.25, 0.5, 0.2))
    elif name == 'shock': s.update(lean=-0.12, aL=(0.7, 0.75, 1.7, 1.2), aR=(0.7, 0.75, 1.7, 1.2), bob=0.02 * abs(math.sin(t * 16)))
    else: s = _POSE(name, t)
    return s
def blend(tab, t, f, d=0.4):
    i = max(k for k, x in enumerate(tab) if x[0] <= t); cur = f(tab[i][1])
    if i and t < tab[i][0] + d: return f(tab[i - 1][1]), cur, ez((t - tab[i][0]) / d)
    return cur, cur, 1.0
def figure(path_xz, dist, speed, face, t, body):
    s, c = math.sin(dist * 3.55), math.cos(dist * 3.55); k = min(1.0, speed / 1.6)      # feet follow the ground: no sliding
    p = dict(body); amp = min(1.25, 0.55 + speed * 0.17)
    legs = dict(lL=(-0.5 * s * amp, 0.05, (-0.5 * s - 0.75 * max(0, c)) * amp, 0.04), lR=(0.5 * s * amp, 0.05, (0.5 * s - 0.75 * max(0, -c)) * amp, 0.04))
    for q in legs: p[q] = tuple(a + (b - a) * k for a, b in zip(p[q], legs[q]))
    p['bob'] = p['bob'] + 0.045 * abs(c) * k; p['lean'] = p['lean'] + min(0.2, 0.035 * speed) * k
    return stick3d(path_xz[0], path_xz[1], face, p, t)
def ang(a, b, u): return a + ((b - a + math.pi) % (2 * math.pi) - math.pi) * u

_faces = None
def faces():                             # heading for every 1/120 s, smoothed so he never snaps around
    global _faces
    if _faces is None:
        raw = []
        for i, t in enumerate(HP.g):
            tt = min(max(t, 0), END); k = max(j for j, x in enumerate(LOOK) if x[0] <= tt); L = LOOK[k][1]; h = HP.v[i]
            if L is None: a = math.atan2(_v[i, 0], _v[i, 1]) if _sp[i] > 0.3 or not raw else raw[-1]
            else:
                q = CP(tt)[[0, 2]] if L == CAM else np.array(L); a = math.atan2(q[0] - h[0], q[1] - h[1])
            raw.append(a if not raw else ang(raw[-1], a, 1.0))
        k = np.exp(-0.5 * (np.arange(-60, 61) / 120 / 0.16) ** 2); _faces = np.convolve(np.pad(np.array(raw), 60, 'edge'), k / k.sum(), 'valid')
    return _faces

def grow(t, a, d=0.7):                   # a house springs up softly
    if t <= a: return 0.0
    u = min(1.0, (t - a) / d); return 1 - math.exp(-6 * u) * math.cos(9 * u) * (1 - u)
def sign(p, y, txt, col, t, a, z=1e9, s=1.9):
    u = min(ez((t - a) / 0.3), 1 - ez((t - z) / 0.4))
    return [((p[0], y, p[1]), txt, dict(bg=col, size=44, s=s, a=u))] if u > 0.01 else []

HS = [((x, z), 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
assert not clearance() or os.environ.get('DRAFT')
def shot(bt, d, tt):
    t = tt; cam, tgt = CP(t), CT(t)
    # hand-held breathing, a jolt when the portal tears open
    q = 0.35 * math.exp(-(t - T_THING) * 2.2) if t > T_THING else 0
    cam = cam + np.array([0.03 * math.sin(t * 1.3) + q * math.sin(t * 47) * 0.4, 0.03 * math.sin(t * 1.7 + 1) + q * math.sin(t * 41) * 0.4, 0.03 * math.sin(t * 1.1 + 2)])
    pop = {DAVID: T_HOUSE + 0.1, HUM: T_HOUSE + 0.45, KEN: T_HOUSE + 0.8}
    hs = [(x, z, grow(t, pop[(x, z)]) if (x, z) in pop else 1.0, i) for (x, z), i in HS]
    g = grow(t, T_IF + 0.1)
    if g > 0: hs.append((GAG[0], GAG[1], 0.8 * g, 5))
    night = ez((t - T_NIGHT) / 1.6) * (1 - 0.45 * ez((t - T_NEED) / 2.5))
    s = base(tuple(cam), tuple(tgt), hs=hs, fog=NEAR * 0.35)
    s['fl'] = 1.0 - 0.14 * ez((t - T_NEED) / 3.0); s['lots'] = []; s['build'] = dict(s['build'], townhall=1.0); s['night'] = 0.8 * night
    i = int((t + 1.5) * 120); speed = float(np.interp(t, HP.g, _sp)); dist = float(np.interp(t, HP.g, _dist)); face = float(np.interp(t, HP.g, faces()))
    a, b, u = blend(ACT, t, lambda n: arms(n, t)); s['A'] = figure(HP(t), dist, speed, face, t, mix(a, b, u))
    o = max(0.0, (t - T_THING) / 1.1); o = 0 if o <= 0 else 1 - math.exp(-5 * min(o, 1)) * math.cos(8 * min(o, 1)) * (1 - min(o, 1))
    if o > 0:
        s['portal'] = (PX, PZ, PR, o); n = (t > T_EYES) * 0.18 * ez((t - T_EYES) / 0.5) + 0.5 * ez((t - T_LOT) / 0.9); s['portal_eyes'] = n
    # neighbours: Ken waves back, two people and the park are alive
    kx, kz = KEN[0] - 0.7, KEN[1] + 2.4; kf = math.atan2(HP(t)[0] - kx, HP(t)[1] - kz)
    crowd = [(stick3d(kx, kz, kf, mix(_POSE('stand', t), _POSE('wave', t), ez((t - T_KEN) / 0.4)), t), 2)] if t < T_YEAH else []
    if t > T_NIGHT - 1: c2, dg = park(t); crowd += c2; s['dogs'] = dg
    elif True: s['dogs'] = [(KEN[0] + 0.5, KEN[1] + 2.7, kf, t * 5)]
    s['crowd'] = crowd; s['cars'] = [c for c in cars(t) if c[1] > 3]
    s['labels'] = (sign(DAVID, 4.6, 'David', '#2f7cf6', t, T_DAVID, T_HUM - 0.15) + sign(HUM, 4.6, 'Humayon', '#e67e22', t, T_HUM, T_KEN + 0.05) + sign(KEN, 3.9, 'Ken', '#8e44ad', t, T_KEN, T_GREAT - 0.2)
                   + sign(GAG, 3.7, 'YOUR NAME', '#27ae60', t, T_SUB + 0.3, s=1.1))
    return s

def hud(c, story):                       # only a small live counter; the rest of the picture stays clean
    E.rrect(c, 690, 92, 350, 56, 14); E.src(c, (0.05, 0.05, 0.07, 0.85)); c.fill()
    E.text(c, f"{TODAY['subscribers']} / 500", 865, 120, 32, "#ff5fd2")

beats = [dict(say=[], scene=shot, tension=1, sfx=[("pop", T_HOUSE + 0.1, 0.35), ("pop", T_HOUSE + 0.45, 0.35), ("pop", T_HOUSE + 0.8, 0.35), ("boom", T_THING, 0.75), ("whoosh", T_THING - 0.15, 0.6),
              ("heartbeat", T_HEAR, 0.4), ("hiss", T_EYES, 0.3), ("heartbeat", T_C1, 0.6), ("riser", T_C2, 0.35), ("boom", T_HITS, 0.45), ("pop", T_IF + 0.1, 0.4), ("ding", T_SUB + 0.4, 0.35)])]
STORY = dict(D.STORY, slug='town3d_invasion', tag='STICKY TOWN', beats=beats, narration=NARR, tail=0.0, hud_fn=hud, music_gain=0.45, voices={'n': 'am_adam'}, speed=1.0)
