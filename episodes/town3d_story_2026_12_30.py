# "Do not press" (YouTube town, 2026-12-30): a big red button in the middle of the street. Henry presses it and every house shrinks: he is a giant.
# Instagram Henry comes and picks up a tiny house like a strawberry; Henry presses again, and the house gets big in his hand.
# Last shot: the houses are normal, the trees are normal... and Henry is as tall as the doorstep.
# New props in town3d.py: 7 = red button (open = pressed 0..1), 8 = laptop. No new names in the YouTube comments today.
# Run: STICKY_STATE=../state/town3d.json SSAA=2 FPS=60 python town3d.py town3d_story_2026_12_30 out.mp4 [frame list]
import os
os.environ['NARRATION'] = 'story_2026-12-30'
from rivalry_hook import *
assert (YT, IG) == (391, 340), 'the narration says 391 to 340'
T_O = at('ooh'); IG_LINES += [(T_O - 0.05, at('and he just') - 0.05)]
BX, BZ, BS = 7.0, -6.9, 1.15; K = 0.17; HP = H_ALL[3]             # the button; scale of a tiny house; the house he picks up
def town_(cam, tgt, t, **k): return h_town(sc(cam, tgt, t=t, **k), YT)
def tiny(cam, tgt, t, k=K, skip=(), **kw):   # the whole town, shrunk
    s = town_(cam, tgt, t, **kw); s['houses'] = [(x, z, k, i) for x, z, _, i in s['houses'] if i not in skip]; s['build'] = dict(park=1.0, school=0.0, townhall=0.0); return s
def button(s, press=0.0): s['props'] = [(BX, 0.0, BZ, 7, 0.0, BS, press)]; return s
def plank(c, s, P, txt, w=1.0, rot=0.0):
    p, g = project(s, P), project(s, (P[0], 0.0, P[2])); u = E.H * s['fl'] / p[2]; k = u * w / 480
    for col, r in (("#3a210f", 0.10), ("#b98549", 0.07)): E.line(c, [p[:2], g[:2]], col, r * u)
    L_ = txt.split('\n'); h = 60 + 120 * len(L_); c.save(); c.translate(p[0], p[1]); c.rotate(rot); c.scale(k, k); E.rrect(c, -250, -h / 2 - 10, 500, h + 20, 16); E.src(c, "#3a210f"); c.fill(); E.rrect(c, -240, -h / 2, 480, h, 12); E.src(c, "#f4e3bd"); c.fill()
    for i, q in enumerate(L_): E.text(c, q, 0, (i - (len(L_) - 1) / 2) * 118, 118 if len(q) < 6 else 104, "#c4120c")
    c.restore()
def signed(s, z=-7.55, x=7.85): return h_over(s, lambda c: plank(c, s, (x, 1.45, z), 'DO NOT\nPRESS', 0.92, 0.04))
REACH = dict(aR=(1.15, 0.12, 0.95, 0.0)); PUSH = dict(aR=(0.62, 0.05, 0.62, 0.0), lean=0.22)

def n_find(u, b, t):                     # from behind the button: Henry walks up to it
    z = -13.0 + 2.6 * b; s = button(town_(lerp((7.45, 0.9, -4.3), (7.35, 1.15, -4.5), u), (7.05, 1.2, -8.5), t, fl=0.82)); A(s, stick3d(7.0, min(z, -8.3), 0.0, walk(2.6 * b, pose('stand', t), 1.8), t), henry(t, talk(t), 0.2, -0.6, 1.2, (0, -0.6))); return s
def n_btn(u, b, t):                      # the button, very close
    s = button(town_(lerp((7.7, 1.25, -4.2), (7.3, 1.15, -4.7), u), (7.0, 1.25, -7.2), t, fl=0.90)); A(s, stick3d(7.0, -8.6, 0.0, dict(pose('stand', t), lean=0.2), t), henry(t, talk(t), 0.0, -0.6, 1.3, (0, -0.9))); return s
def n_sign(u, b, t):                     # do not press
    s = button(town_(lerp((7.2, 1.45, -3.8), (7.3, 1.5, -4.3), u), (7.25, 1.3, -7.6), t, fl=0.78)); A(s, stick3d(6.55, -8.3, 0.45, dict(pose('stand', t), tilt=0.12), t), henry(t, talk(t), -0.2, 0.3, 1.0, (0.8, -0.2))); return signed(s)
def n_okay(u, b, t):
    s = button(town_(lerp((6.4, 1.6, -4.9), (6.7, 1.7, -5.5), u), (6.9, 1.72, -8.2), t, fl=0.98)); A(s, stick3d(6.9, -8.2, 0.0, dict(pose('hips', t), tilt=0.1 * math.sin(t * 9)), t), henry(t, talk(t), 0.5, -0.1, 1.0)); return s
def n_wont(u, b, t):                     # he turns away... and his eyes come back
    s = button(town_(lerp((7.2, 1.45, -4.0), (7.2, 1.5, -4.5), u), (7.2, 1.45, -8.0), t, fl=0.80)); A(s, stick3d(6.5, -8.0, -0.75, pose('hips', t), t), henry(t, talk(t), -0.2, 0.4, 0.95, (0.95 * ez((b - 0.35) / 0.25), -0.3))); return signed(s)
T_P = at('i pressed')
def n_press(u, b, t):                    # guilty
    k = ez((b - 0.02) / 0.16); s = button(town_(lerp((6.0, 1.5, -4.6), (6.3, 1.6, -5.0), u), (7.0, 1.4, -7.7), t, fl=0.95, shake=0.05 * math.exp(-b * 6)), k); A(s, stick3d(7.0, -7.75, 0.0, mix(dict(pose('stand', t), **REACH), dict(pose('stand', t), **PUSH), k), t), henry(t, talk(t), 1.0, -0.9, 1.25, (0, 0.2))); return s
def n_shr(u, b, t):                      # the whole town, wave after wave
    a = 0.35 - 0.15 * u; s = town_((1 + (27 - 11 * u) * math.sin(a), 19 - 9.5 * u, 2 + (27 - 11 * u) * math.cos(a)), (0, 0.4, 0), t, fl=0.86, fog=FAR); t1 = at('shrinks') - S['n_shr']
    def f(x, z): v = b - t1 + 0.35 - 0.022 * math.hypot(x, z - 2); return 1.0 if v < 0 else K + (1 - K) * math.exp(-7 * v) * (1 + 0.6 * math.sin(16 * v))
    s['houses'] = [(x, z, max(0.08, f(x, z)), i) for x, z, _, i in s['houses']]; d_ = 1 - ez((b - t1 + 0.1) / 0.6); s['build'] = dict(park=1.0, school=d_, townhall=d_); return s
def n_row(u, b, t):                      # tiny houses, big shoes
    x = -1.75 + 0.8 * u; s = tiny(lerp((-2.3, 0.45, 6.6), (-1.7, 0.5, 6.2), u), (-1.75, 1.1, 2.5), t, fl=0.76); A(s, stick3d(x, 2.6, math.pi / 2 - 0.6, walk(0.8 * u, pose('arms', t), 0.8), t), henry(t, talk(t), 0.8, -0.5, 1.2)); return s
def n_giant(u, b, t):
    s = tiny(lerp((-1.6, 0.22, 6.3), (-1.8, 0.28, 5.7), u), (-1.85, 1.4, 2.5), t, fl=0.78, shake=0.03 * math.exp(-b * 4)); A(s, stick3d(-1.55, 2.6, 0.0, pose('hips', t), t), henry(t, talk(t), 1.0, 0.7, 0.95)); return s
def n_best(u, b, t):                     # he dances
    a = -0.6 + 1.2 * u; s = tiny((-1.9 + 4.6 * math.sin(a), 1.0, 2.5 + 4.6 * math.cos(a)), (-1.8, 1.25, 2.5), t, fl=0.76); A(s, stick3d(-1.45, 2.6, 0.5 * math.sin(t * 6), dict(pose('cheer', t), lean=0.1 * math.sin(t * 12)), t), henry(t, max(0.4, talk(t)), 1.0, -0.4, 1.1)); return s
def n_dark(u, b, t):                     # he comes out of the portal
    z = -12.4 + 1.9 * b; s = tiny(lerp((2.6, 1.0, -5.4), (1.8, 1.25, -5.0), u), (0.2, 1.8, z), t, night=0.6, portal=1.0, fl=0.9); B(s, stick3d(0.2, z, 0.15, walk(1.9 * b, pose('stand', t), 1.7), t), insta(t, 0, 0.8, 1.0, 0.8, (0.7 * math.sin(t * 3), -0.5))); return s
IX, IZ = 3.7, -2.0
def hold(s, J, k=K, yaw=0.3): q = J[8]; s['fly'] = (q[0], q[1] + 1.7 * k + 0.02, q[2], k); s['fly_rot'] = (yaw, 0.0, 0.0, 3); return s
def n_ooh(u, b, t):                      # tiny houses!
    s = tiny(lerp((2.9, 0.4, 1.6), (3.1, 0.55, 1.0), u), (3.3, 1.2, -2.2), t, night=0.25, fl=0.86); B(s, stick3d(IX, IZ - 0.3, -0.25, dict(pose('shock', t), lean=0.3), t), insta(t, talk(t, 'ig'), 1.0, -0.6, 1.33, (-0.3, -0.9))); return s
P0 = dict(aR=(0.75, 0.25, 0.7, 0.2), lean=0.75, lL=(0.35, 0.1, -0.6, 0.06), lR=(-0.2, 0.1, -0.7, 0.06), bob=-0.12); P1 = dict(aR=(0.3, 0.6, 0.6, 1.1), lean=0.0)
def n_pick(u, b, t):                     # up it goes
    k = ez((b - 0.25) / 0.5); s = tiny(lerp((3.4, 0.7, 2.0), (3.3, 1.1, 1.6), u), lerp((3.1, 0.8, -2.0), (3.3, 1.5, -2.0), ez(u)), t, night=0.2, fl=0.86, skip=(3,)); J = stick3d(IX - 0.35 * (1 - k), IZ, -0.55 * (1 - k), mix(dict(pose('stand', t), **P0), dict(pose('stand', t), **P1), k), t); B(s, J, insta(t, 0, 1.0, 0.2, 1.1, (-0.7, -0.7 + 0.4 * k)))
    if b < 0.25: s['houses'] = s['houses'] + [(HP[0], HP[1], K, 3)]; return s
    q = np.array(J[8]); c0 = np.array((HP[0], 0.0, HP[1])); w = ez((b - 0.25) / 0.3); m = c0 + (q - c0) * w; s['fly'] = (m[0], m[1] + 1.7 * K, m[2], K); s['fly_rot'] = (0.3 * w, 0, 0, 3); return s
def n_straw(u, b, t):                    # right in front of his mouth
    s = tiny(lerp((3.1, 1.6, 0.9), (3.3, 1.7, 0.4), u), (3.42, 1.68, IZ), t, night=0.2, fl=0.86, skip=(3,)); J = stick3d(IX, IZ, 0.0, dict(pose('stand', t), aR=(0.35, 0.65, 0.7, 1.5), tilt=0.06 * math.sin(t * 6)), t); B(s, J, insta(t, 0.75 * ez((b - 0.2) / 0.3), 1.0, 0.1, 1.1, (-0.95, -0.3))); return hold(s, J, yaw=1.2 * b)
def n_back(u, b, t):                     # run!
    d = 5.6 * b; z = -0.8 - d; s = tiny(lerp((8.2, 1.3, -7.6), (8.0, 1.35, -8.4), u), (7.0, 1.4, z), t, fl=0.80, shake=0.02); A(s, stick3d(7.0, z, math.pi, walk(d, pose('stand', t), 4.0), t), henry(t, talk(t), -0.7, 0.8, 1.25)); return button(s)
T_P2 = at('press it again')
def n_press2(u, b, t):                   # the big swing
    k = ez((t - T_P2) / 0.14); s = button(tiny(lerp((8.3, 0.7, -4.6), (8.0, 0.9, -4.9), u), (7.0, 1.35, -7.5), t, fl=0.86, shake=0.10 * math.exp(-max(0, t - T_P2) * 5) * (k > 0)), k); A(s, stick3d(7.0, -7.75, 0.0, mix(dict(pose('stand', t), aR=(0.4, 0.3, 2.6, 0.2), aL=(0.4, 0.3, 2.6, 0.2), lean=-0.15), dict(pose('stand', t), aR=(0.62, 0.05, 0.62, 0.0), aL=(0.62, 0.05, 0.62, 0.0), lean=0.3), k), t), henry(t, talk(t), -0.2, 1.0, 1.15)); return s
def n_hand(u, b, t):                     # it wiggles
    s = tiny(lerp((3.0, 1.5, 1.4), (3.2, 1.6, 0.9), u), (3.42, 1.70, IZ), t, night=0.1, fl=0.84, skip=(3,)); J = stick3d(IX, IZ, 0.0, dict(pose('stand', t), aR=(0.35, 0.65, 0.7, 1.3)), t); w = 0.25 * u * math.sin(t * 30); B(s, J, insta(t, 0, 0.2 - 0.6 * u, -0.6, 1.3, (-0.95, -0.2))); return hold(s, J, K * (1 + 0.35 * u + 0.12 * math.sin(t * 26) * u), 0.3 + w)
T_G = at('gets big')
UPP = dict(aL=(0.15, 2.5, 0.1, 2.75), aR=(0.15, 2.5, 0.1, 2.75))
def n_big(u, b, t):                      # both hands, over his head
    k = 0.28 + 0.85 * ez(b / max(0.5, at('really') - T_G)); s = town_(lerp((3.1, 0.7, 3.4), (2.9, 0.6, 4.6), u), lerp((IX, 2.1, IZ), (IX, 2.9, IZ), u), t, fl=0.78, shake=0.03 + 0.03 * u); s['houses'] = [h for h in s['houses'] if h[3] not in (1, 3)]; j = 0.05 * math.sin(t * 31)
    B(s, stick3d(IX, IZ, 0.0, dict(pose('fists', t), **UPP, bob=-0.16 * u), t), insta(t, 0.8, -0.8, -1.0, 1.33, (0, 0.9))); s['fly'] = (IX + j, 2.35 - 0.16 * u + 1.7 * k, IZ, k); s['fly_rot'] = (0.0, 0.0, j, 3); return s
def n_fast(u, b, t):                     # he wobbles, and it comes down
    d = at('and he runs home') - at('really'); q = max(0.0, (b - 0.55 * d) / (0.45 * d)); w = 0.35 * math.sin(b * 9) * (1 - min(1, q)); x = IX + w; s = town_(lerp((2.0, 1.0, 5.8), (2.6, 1.0, 6.2), u), (IX, 2.7 - 0.7 * ez(q), IZ), t, fl=0.74, shake=0.02 + 0.16 * math.exp(-max(0, q - 0.55) * 8) * (q > 0.55)); s['houses'] = [h for h in s['houses'] if h[3] not in (1, 3)]
    y = max(1.95, 2.2 + 1.92 - 9 * max(0.0, q - 0.1) ** 2); down = y < 3.9
    B(s, stick3d(IX + 0.3 if down else x, IZ + 2.6 * ez((q - 0.2) / 0.25) if down else IZ, 0.0, dict(pose('shock', t), lean=0.35) if down else dict(pose('fists', t), **UPP), t), insta(t, 0.8, -0.8, -1.0, 1.33, (0, 0 if down else 0.9))); s['fly'] = (x, y, IZ, 1.13); s['fly_rot'] = (0, 0, -0.3 * w, 3); return s
def n_flee(u, b, t):
    d = 5.2 * b; z = -8.2 - d; s = town_(lerp((3.6, 1.7, -4.2), (2.7, 1.8, -4.8), u), (0.8, 2.2, -12.5), t, night=0.3, portal=1.0, fl=0.80)
    if z > PZ + 0.1: B(s, stick3d(1.6 - 0.3 * d, z, math.pi + 0.28, dict(walk(d, pose('stand', t), 3.6), aL=(0.2, 2.5, 0.1, 2.8 + 0.3 * math.sin(t * 20)), aR=(0.2, 2.5, 0.1, 2.8 - 0.3 * math.sin(t * 20))), t), insta(t, 0.8, -0.8, -1.0, 1.33))
    return s
T_B = at("and i'll build")
def n_sub(u, b, t):                      # your house
    s = town_(lerp((8.9, 1.7, -3.7), (8.0, 1.75, -4.5), u), lerp((6.3, 1.6, -8.4), (5.9, 1.55, -8.4), u), t, fl=0.78); g = grow(t, T_B + 0.2); s['houses'] = s['houses'] + ([(SPOT[0], SPOT[1], 0.30 * g, 5)] if g > 0 else [])
    A(s, stick3d(7.0, -7.6, 0.42, mix(pose('talk', t), pose('present', t), ez((t - T_B) / 0.3)), t), henry(t, talk(t), 0.8, -0.1, 1.08)); s['labels'] = [sign((SPOT[0], 1.9, SPOT[1]), 'YOUR NAME', '#27ae60', (g - 0.6) * 4, 1.5)]; return s
def n_bigone(u, b, t):                   # a big one
    g = 0.30 + 0.85 * grow(b, 0.05, 0.6); s = town_(lerp((7.6, 1.1, -2.6), (7.2, 1.2, -2.9), u), (5.2, 2.2, -9.4), t, fl=0.78, shake=0.05 * math.exp(-b * 5)); s['houses'] = s['houses'] + [(SPOT[0], SPOT[1], g, 5)]; A(s, stick3d(6.8, -7.8, 0.1, pose('cheer', t), t), henry(t, talk(t), 1.0, -0.2, 1.15)); s['labels'] = [sign((SPOT[0], 3.7 * g + 0.5, SPOT[1]), 'YOUR NAME', '#27ae60', 1.0, 1.5)]; return s
def n_norm(u, b, t):
    a = 0.5 - 0.35 * u; return town_((3 + 27 * math.sin(a), 13 - 3 * u, 4 + 27 * math.cos(a)), (0, 1.0, -2), t, fl=0.84, fog=FAR)
def n_hs(u, b, t): return town_(lerp((-3.7, 1.4, 7.9), (-1.9, 1.5, 7.7), u), lerp((-2.7, 1.7, 2.5), (-2.4, 1.7, 2.5), u), t, fl=0.80)
def n_tr(u, b, t): return town_(lerp((8.4, 1.4, 12.0), (7.6, 1.5, 10.8), u), lerp((6.2, 2.0, 3.0), (5.2, 2.2, 3.0), u), t, fl=0.80)
DX, DZ = H_ALL[0]; TS = 0.17; T_D = at("why can't")
def n_door(u, b, t):                     # he is as tall as the doorstep
    v = ez((t - T_D + 0.1) / 0.75); jump = 0.10 * abs(math.sin(max(0.0, t - T_D) * 9)); z0 = DZ + 1.75
    cam = lerp((DX + 0.16, 0.30, z0 + 0.95), (DX + 0.85, 0.50, DZ + 4.0), v); tgt = lerp((DX, 0.30, z0), (DX + 0.05, 0.72, DZ + 1.1), v); s = town_(cam, tgt, t, fl=0.95 - 0.15 * v); turn = ez((t - T_D + 0.05) / 0.3)
    J = stick3d(DX, z0, math.pi * turn, mix(pose('talk', t), dict(pose('stand', t), aL=(0.3, 2.5, 0.2, 2.8), aR=(0.3, 2.5, 0.2, 2.8)), turn), t, s=TS); J = [np.array(q) + np.array([0, jump * turn, 0]) for q in J[:13]] + [J[13]]; A(s, J, henry(t, talk(t), 0.2, -0.8, 1.2)); return s

g_ = 0.04
SHOTS = hook_shots() + [(a - g_, f, w) for a, f, w in ((at('and this morning'), n_find, 1), (at('red button'), n_btn, 0), (at('and a sign'), n_sign, 1), (at("and i'm like"), n_okay, 0), (at("i won't"), n_wont, 1), (T_P, n_press, 0), (at('and my whole'), n_shr, 1), (at('every single'), n_row, 1), (at("i'm a giant"), n_giant, 0), (at('this is the best'), n_best, 1), (at('and then he comes'), n_dark, 1), (T_O, n_ooh, 1),
         (at('and he just'), n_pick, 0), (at('like a strawberry'), n_straw, 0), (at('so i run'), n_back, 1), (at('and i press'), n_press2, 0), (at('and the house'), n_hand, 1), (T_G, n_big, 0), (at('really'), n_fast, 0), (at('and he runs home'), n_flee, 1), (at('so subscribe'), n_sub, 1), (at('a big one'), n_bigone, 0), (at('because everything'), n_norm, 1), (at('the houses are'), n_hs, 1), (at('the trees are'), n_tr, 1), (at('so why'), n_door, 0))]
S = {f.__name__: a for a, f, _ in SHOTS}
FX = hook_fx() + [("ding", S['n_btn'], 0.5), ("creak", S['n_sign'] + 0.1, 0.4), ("tick", S['n_wont'] + 0.35, 0.5), ("knock", T_P + 0.08, 0.9), ("boing", T_P + 0.3, 0.4), ("riser", S['n_shr'], 0.6)] + [("pop", at('shrinks') + 0.1 * i, 0.5) for i in range(6)] + [("boom", S['n_giant'], 0.8), ("ding", S['n_best'], 0.6), ("heartbeat", S['n_dark'], 0.7), ("boing", S['n_ooh'], 0.35), ("pop", S['n_pick'] + 0.3, 0.6),
      ("whoosh", S['n_back'] + 0.2, 0.5), ("boom", T_P2 + 0.08, 1.0), ("creak", S['n_hand'] + 0.3, 0.6), ("riser", T_G, 0.7), ("boom", at('fast'), 1.0), ("whoosh", S['n_flee'] + 0.7, 0.6), ("pop", T_B + 0.25, 0.6), ("boom", S['n_bigone'] + 0.1, 0.6), ("ding", S['n_norm'], 0.5), ("boing", T_D, 0.7), ("boing", T_D + 0.55, 0.4)]
hud.steps = [(0.0, None)]
STORY = story(SHOTS, FX, 'town3d_story_2026_12_30', lambda x: 1 if x < at('so he snuck') or S['n_find'] <= x < S['n_dark'] or S['n_sub'] <= x else 2)
if __name__ == '__main__': X_ = [x for x in SHOTS if x[1].__name__.startswith('n_')]; Z_ = [min([s[0] for s in SHOTS if s[0] > a] + [END]) for a, _, _ in X_]; print(','.join(str(int(30 * (a + (z - a) * k))) for (a, _, _), z in zip(X_, Z_) for k in (0.35, 0.88)))
