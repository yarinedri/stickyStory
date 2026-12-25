# The house style of the Sticky Town videos since 2026-12-21 (approved by the user: "this is our format from now on").
# Characters with faces, clothes, outline and lip sync; about 20-26 MOVING shots, whip-pans, one expressive voice take without gaps.
# An episode = a narration (narration/<name>.wav + .json) + shot functions + SHOTS. See town3d_story.py and town3d_upgrade.py.
# Shot function: f(u 0..1 inside the shot, b seconds inside the shot, t seconds in the video) -> scene from sc(...), actors with A / B / C.
# Final render: SSAA=2 FPS=60. Previews: neither.
import os, json, math, wave
import numpy as np
import engine as E
import town3d as T
import town3d_daily as D
from town3d import stick3d, ez, project
from town3d_daily import base, RES, RES_LOTS, FAR, NEAR, TODAY, STATE, DAY
import town3d_henry_parts as PARTS

E.FPS = int(os.environ.get('FPS', 30))
HERE = os.path.dirname(os.path.abspath(__file__)); NAME = os.environ['NARRATION'].replace('{day}', str(DAY))     # the episode sets NARRATION before importing the kit
LEAD = 0.12
NARR = dict(wav=os.path.join(HERE, '..', 'narration', NAME + '.wav'), json=os.path.join(HERE, '..', 'narration', NAME + '.json'), lead=LEAD, tail=0.75)
WORDS = [(a + LEAD, z + LEAD, w) for ch in json.load(open(NARR['json'], encoding='utf-8')) for a, z, w in ch]
TEXT = [w.lower().strip('.,!?:') for _, _, w in WORDS]; END = WORDS[-1][1] + NARR['tail']
def at(ph, n=0):
    p = ph.lower().split(); hit = [i for i in range(len(TEXT)) if TEXT[i:i + len(p)] == p]
    if len(hit) <= n: raise SystemExit(f"narration has no '{ph}'")
    return WORDS[hit[n]][0]
with wave.open(NARR['wav'], 'rb') as _w: _y = np.abs(np.frombuffer(_w.readframes(_w.getnframes()), np.int16) / 32768.0); _sr = _w.getframerate()
_k = _sr // 100; _e = _y[:len(_y) // _k * _k].reshape(-1, _k).mean(1); _e = np.convolve(_e, np.ones(5) / 5, 'same'); _e = np.clip(_e / np.percentile(_e, 92), 0, 1.1)
IG_LINES = []                            # [(start, end)] when Instagram Henry speaks (his mouth moves instead of Henry's)
def talk(t, who='h'):                    # mouth opening from the loudness of the voice
    ig = any(a <= t < b for a, b in IG_LINES)
    return float(np.interp((t - LEAD) * 100, np.arange(len(_e)), _e)) if ig == (who == 'ig') else 0.0

# ---------------------------------------------------------------- cast
def L(*c): return [tuple(x) for x in c]
WHITE = (0.95, 0.95, 0.97)
HEN = L((1.0, 0.74, 0.54), (0.88, 0.08, 0.08), (0.14, 0.24, 0.5), (1.0, 0.7, 0.04), WHITE)
INS = L((1.0, 0.74, 0.54), (0.8, 0.2, 0.6), (0.1, 0.08, 0.16), (1.0, 0.16, 0.52), WHITE)
FOLK = [(L((0.5, 0.31, 0.2), (0.12, 0.66, 0.42), (0.74, 0.58, 0.38), (0.05, 0.035, 0.035), WHITE), 1), (L((1.0, 0.76, 0.6), (0.98, 0.5, 0.7), (0.26, 0.32, 0.6), (0.8, 0.4, 0.08), WHITE), 2),
        (L((0.86, 0.6, 0.42), (0.2, 0.45, 0.95), (0.18, 0.18, 0.24), (0.14, 0.07, 0.04), (0.9, 0.2, 0.15)), 3), (L((0.95, 0.7, 0.52), (0.98, 0.62, 0.1), (0.2, 0.3, 0.25), (0.3, 0.14, 0.05), WHITE), 1)]
def blink(t, k=0): return 0.08 if ((t + k * 1.37) % 3.1) < 0.11 else 1.0
def henry(t, mouth=0.0, smile=0.3, brow=0.0, eye=1.0, look=(0, 0)): return dict(cols=HEN, badge=1, ex=(mouth, smile, brow, eye * blink(t)), look=look)
def insta(t, mouth=0.0, smile=0.6, brow=0.5, eye=0.9, look=(0, 0)): return dict(cols=INS, badge=2, ex=(mouth, smile, brow, eye * blink(t, 1)), look=look)
def hooded(eye=0.8): return dict(cols=INS, hair=4, ex=(0, 0, 0, eye))
def folk(i, t, mouth=0.0, smile=0.6, brow=0.0, eye=1.0): c, h = FOLK[i % 4]; return dict(cols=c, hair=h, ex=(mouth, smile, brow, eye * blink(t, i + 2)))

_POSE = T.POSE
T.POSE = stick3d.__globals__['POSE'] = lambda n, t: n if isinstance(n, dict) else _POSE(n, t)
def mix(a, b, u):
    u = max(0.0, min(1.0, u)); return {k: tuple(x + (y - x) * u for x, y in zip(a[k], b[k])) if isinstance(a[k], tuple) else a[k] + (b[k] - a[k]) * u for k in a}
def pose(n, t):
    s = _POSE('stand', t)
    if n == 'talk': s.update(aL=(0.35 + 0.2 * math.sin(t * 3.1), 0.3, 1.1 + 0.4 * math.sin(t * 4.3 + 1), 0.35), aR=(0.3 + 0.22 * math.sin(t * 2.7 + 2), 0.3, 1.0 + 0.45 * math.sin(t * 3.7), 0.35), tilt=0.07 * math.sin(t * 2.3))
    elif n == 'shock': s.update(lean=-0.14, aL=(0.7, 0.75, 1.7, 1.2), aR=(0.7, 0.75, 1.7, 1.2), bob=0.015 * abs(math.sin(t * 17)))
    elif n == 'hold': s.update(aR=(1.15, 0.12, 1.45, 0.05))
    elif n == 'arms': s.update(aL=(0.2, 1.9, 0.1, 2.2), aR=(0.2, 1.9, 0.1, 2.2), lean=-0.1)
    elif n == 'hips': s.update(aL=(-0.25, 0.75, 0.55, -0.45), aR=(-0.25, 0.75, 0.55, -0.45), lean=-0.04)
    elif n == 'fists': s.update(aL=(0.15, 0.35, 1.5, 0.05), aR=(0.15, 0.35, 1.5, 0.05), lean=0.08, lL=(0.12, 0.16, 0.1, 0.12), lR=(-0.12, 0.16, -0.14, 0.12))
    elif n == 'present': s.update(aL=(0.5, 1.0, 0.7, 1.3), aR=(0.15, 0.2, 0.3, 0.2))
    elif n == 'cover': s.update(aL=(0.9, 0.25, 2.3, -0.2), aR=(0.9, 0.25, 2.3, -0.2), lean=-0.16)
    elif n == 'hood': s.update(aR=(0.55, 1.25, 1.0, 2.75))
    else: s = _POSE(n, t)
    return s
def walk(dist, body, speed=1.6):         # legs driven by the distance walked: no sliding feet
    s, c = math.sin(dist * 3.55), math.cos(dist * 3.55); p = dict(body); a = min(1.3, 0.5 + speed * 0.2)
    p.update(lL=(-0.5 * s * a, 0.05, (-0.5 * s - 0.75 * max(0, c)) * a, 0.04), lR=(0.5 * s * a, 0.05, (0.5 * s - 0.75 * max(0, -c)) * a, 0.04), bob=0.045 * abs(c), lean=p['lean'] + min(0.22, 0.03 * speed))
    if speed > 2.5: p.update(aL=(0.9 * s, 0.2, 0.9 * s + 1.4, 0.1), aR=(-0.9 * s, 0.2, -0.9 * s + 1.4, 0.1))
    return p
def face(a, b): return math.atan2(b[0] - a[0], b[1] - a[1])

# ---------------------------------------------------------------- places
def lot(n): return next(p for p, r in zip(RES_LOTS, RES) if r['name'] == n)
KEN, YUI = (lot('Ken-4cast'), lot('yuikidz7906')) if STATE.get('platform') != 'instagram' else ((-16.5, -25.5), (-11.5, -25.5))     # the Instagram town has other people
PX, PZ, PR = 0.0, -14.0, 2.6
PLZ = (14.0, -9.9)                       # the plaza in front of the town hall
HS = [((x, z), 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
def grow(t, a, d=0.75):
    if t <= a: return 0.0
    u = min(1.0, (t - a) / d); return 1 - math.exp(-6 * u) * math.cos(9 * u) * (1 - u)
def sc(cam, tgt, night=0.0, hall=1.0, portal=0.0, eyes=0.0, pop=None, fl=1.1, fog=NEAR * 0.5, shake=0.0, t=0.0, extra=None, pr=PR, **k):
    cam = np.array(cam, float) + np.array([0.018 * math.sin(t * 1.9) + shake * math.sin(t * 53), 0.018 * math.sin(t * 2.3 + 1) + shake * math.sin(t * 47), 0.0])
    s = base(tuple(cam), tuple(tgt), hs=[(x, z, (pop or {}).get((x, z), 1.0), i) for (x, z), i in HS] + (extra or []), fog=fog)
    s['lots'] = []; s['build'] = dict(s['build'], townhall=hall); s['night'] = night; s['fl'] = fl; s['bdark'] = 0.0
    if portal > 0: s['portal'] = (PX, PZ, pr, portal); s['portal_eyes'] = eyes
    s['cast'] = [None] * 8; s['crowd'] = []; s.update(k); return s
def A(s, J, c): s['A'] = J; s['cast'][0] = c
def B(s, J, c, dark=0.0): s['B'] = J; s['cast'][1] = c; s['bdark'] = dark
def C(s, J, c): s['cast'][2 + len(s['crowd'])] = c; s['crowd'].append((J, 0))
def lerp(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b))
def sign(P, txt, col, a=1.0, s=1.6): return ((P[0], P[1], P[2]), txt, dict(bg=col, size=44, s=s, a=max(0.0, min(1.0, a))))
def out(u): return 1 - (1 - max(0.0, min(1.0, u))) ** 3

def crowd5(s, t, z, xs, pz, sm=0.9, mouth=0.7, brow=0.0, fc=0.0):
    for i, x in enumerate(xs): C(s, stick3d(x, z + 0.25 * (i % 2), fc + 0.1 * math.sin(i * 2.1), pose(pz, t + i * 0.23), t + i * 0.23, s=(1.0, 0.96, 1.03, 0.98)[i % 4]), folk(i, t, mouth * (0.6 + 0.4 * math.sin(t * 9 + i)), sm, brow))
def blur_x(c, w):                        # whip-pan motion blur (horizontal box blur of the finished 3D picture)
    q = c.get_target(); q.flush(); a = np.ndarray((E.H, q.get_stride() // 4, 4), np.uint8, buffer=q.get_data()); x = a[:, ::2, :3].astype(np.float32); w = max(1, int(w) // 2)
    p = np.pad(x, ((0, 0), (w + 1, w), (0, 0)), 'edge').cumsum(1); a[:, :, :3] = np.repeat((p[:, 2 * w + 1:] - p[:, :-2 * w - 1]) / (2 * w + 1), 2, axis=1)[:, :a.shape[1]].astype(np.uint8); q.mark_dirty()

WH, WO = 0.13, 0.2                        # whip-pan: seconds before / after the cut
class hud:                               # small counter in the corner: list of (from second, number or None)
    steps = []; t = 0.0
def _hud(c, story):
    n = None
    for a, v in hud.steps:
        if hud.t >= a: n = v
    if n is None: return
    E.rrect(c, 690, 92, 350, 56, 14); E.src(c, (0.05, 0.05, 0.07, 0.85)); c.fill(); E.text(c, f"{n} / 500", 865, 120, 32, "#ff5fd2")
def story(SHOTS, fx, slug, tens=lambda x: 2, mood='thriller', gain=0.5, end=END, **k):
    """SHOTS = [(start second, shot function, whip-pan into it 0/1)]"""
    BND = [s[0] for s in SHOTS] + [end + 0.05]; assert BND == sorted(BND), 'shots out of order'
    def shot(bt, d, t):
        hud.t = t; i = max(k for k in range(len(SHOTS)) if BND[k] <= t + 1e-6); a, z = BND[i], BND[i + 1]
        s = SHOTS[i][1](min(1.0, (t - a) / (z - a)), t - a, t); yaw = 0.0
        if i + 1 < len(SHOTS) and SHOTS[i + 1][2] and z - t < WH: v = 1 - (z - t) / WH; yaw = 0.75 * v * v
        if SHOTS[i][2] and t - a < WO: v = 1 - (t - a) / WO; yaw = -0.7 * v * v * v
        if yaw:
            cx, cy, cz = s['cam']; dx, dy, dz = (s['tgt'][k] - s['cam'][k] for k in range(3)); co, si = math.cos(yaw), math.sin(yaw); s['tgt'] = (cx + dx * co - dz * si, cy + dy, cz + dx * si + dz * co)
            prev = s.get('overlay'); s['labels'] = []
            def ov(c, q, b_, t_):
                if prev: prev(c, q, b_, t_)
                blur_x(c, 420 * abs(yaw))
            s['overlay'] = ov
        return s
    fx = list(fx) + [("whoosh", max(0, BND[i] - 0.22), 0.45) for i, s in enumerate(SHOTS) if s[2]]
    return dict(D.STORY, slug=slug, mood=mood, tag='STICKY TOWN', beats=[dict(say=[], scene=shot, tension=2, sfx=fx)], narration=NARR, tail=0.0, hud_fn=_hud, music_gain=gain, tension_at=tens, voices={'n': 'am_adam'}, speed=1.0, **k)
