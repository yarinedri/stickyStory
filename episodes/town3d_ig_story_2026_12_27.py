# "Five hoods" (Instagram town, 2026-12-27): the guy in the hood comes every night, so Henry gives himself and four neighbors the same black hood.
# The stranger finds five more of him, they copy every move he makes, he disappears... and when the hoods come off there are six people.
# Stands alone (nothing of the new style was published on Instagram yet). Who he is stays a secret until 250: never hint it.
# Renderer extra: hair style 5 = the same hood and cloak with a normal, friendly face inside (4 = the stranger, red eyes).
# Run: STICKY_STATE=../state/town3d_ig.json SSAA=2 FPS=60 python town3d.py town3d_ig_story_2026_12_27 out.mp4 [frame list]
import os
os.environ['NARRATION'] = 'ig_story_2026-12-27'
from ig_hook import *
assert (IG, YT) == (189, 332), 'the narration says 189 to 332'
CLOTH = (0.05, 0.045, 0.075)
def robe(c): x = [tuple(v) for v in c['cols']]; return dict(c, cols=[x[0], CLOTH, CLOTH, CLOTH, x[4]], hair=5, badge=0)     # the same person under a home-made hood
def meh(t, *a, **k): return robe(me(t, *a, **k))
def fk(i, t, *a, **k): return robe(folk(i, t, *a, **k))
RZ = -9.4; LX = (4.0, 5.2, 6.4, 7.6, 8.8, 10.0)      # the row; he is always number six at the right end, Henry is number five
WX = [7.0 + 0.94 * (i - 2.5) for i in range(6)]          # the same row closer together, for the wide shots
def put(s, i, J, c):                     # A is free here: 0-3 neighbors, 4 Henry (B, his mouth moves), 5 the stranger
    if i == 4: B(s, J, c)
    else: C(s, J, c)
def row(s, t, p, sm=0.6, eye=1.0, brow=0.0, hoods=True, he=True, face_=0.0, k=1.0, look=(0, 0)):   # p(i) = pose of number i
    for i in range(4): put(s, i, stick3d(WX[i], RZ, face_, p(i), t + i * 0.3), (fk if hoods else folk)(i, t, 0, sm, brow, eye) | dict(look=look))
    put(s, 4, stick3d(WX[4], RZ, face_, p(4), t), (meh if hoods else me)(t, None, sm, brow, eye, look))
    if he: put(s, 5, stick3d(WX[5], RZ, face_, p(5), t, s=1.1), hooded(0.9)); s['glow'] = (WX[5], 0.6, RZ + 1.1, 0.35 * k)
    return s
def num(c, s, x, z, n, b, y=2.85, col="#ffffff"):
    q = project(s, (x, y, z))
    if b > 0 and q: E.text(c, str(n), q[0], q[1], 200 * E.ease_out_back(min(1, b / 0.2)) * min(1.4, 3.6 / q[2]), col, stroke="#000000", sw=20)

def j_worse(u, b, t):                    # the sun goes down behind him
    s = town(sc(lerp((7.6, 1.6, -5.1), (7.2, 1.72, -5.8), u), (7.0, 1.76, -8.0), night=0.8 * ez(b / 0.8), t=t, fl=1.0)); B(s, stick3d(7.0, -8.0, 0.0, mix(pose('stand', t), pose('cover', t), 0.5 * ez(b / 0.6)), t), me(t, None, -0.6, -0.9, 1.25, (0.8 * math.sin(t * 4), 0))); return s
def j_guy(u, b, t):                      # he stands in the middle of the road
    s = town(sc(lerp((8.6, 0.5, -4.8), (7.8, 0.8, -6.2), u), (7.0, 1.7, -10.5), night=0.93, t=t, fl=0.95)); B(s, stick3d(7.0, -10.5, 0.1, pose('stand', t), t, s=1.15), hooded(0.9)); s['glow'] = (7.0, 0.4, -9.3, 0.5); return s
def j_counts(u, b, t):                   # from above, a number on every house he points at
    s = town(sc(lerp((0.8, 4.0, 13.4), (0.6, 3.5, 12.3), u), (0.0, 2.1, 1.0), night=0.86, t=t, fl=0.9)); B(s, stick3d(0.1, 7.4, math.pi - 0.2, pose('point', t), t, s=1.15), hooded()); s['glow'] = (0.1, 0.5, 6.5, 0.45)
    def f(c): [num(c, s, x, z, IG - 2 + i, b - 0.25 * i - 0.05, 4.1) for i, (x, z) in enumerate(((-2.2, 2.5), (2.3, 2.5), (0.0, -2.5)))]
    return over(s, f)
def j_okay(u, b, t):                     # an idea
    k = ez((t - at('okay')) / 0.25); s = town(sc(lerp((6.4, 1.6, -5.2), (6.85, 1.74, -5.9), u), (7.0, 1.76, -8.0), night=0.1, t=t, fl=1.0)); B(s, stick3d(7.0, -8.0, 0.0, mix(pose('talk', t), pose('hips', t), k), t), me(t, None, 0.2 + 0.6 * k, 0.9 * k, 0.85)); return s
def j_like(u, b, t):                     # he pulls a hood on
    k = ez((b - 0.35) / 0.12); s = town(sc(lerp((7.1, 1.7, -5.6), (7.0, 1.86, -6.4), out(u)), (7.0, 1.9, -8.0), night=0.1, t=t, fl=1.0)); c = me(t, None, 1.0, 0.9, 0.85); B(s, stick3d(7.0, -8.0, 0.0, mix(pose('hood', t), pose('fists', t), ez((b - 0.4) / 0.3)), t), robe(c) if k > 0.5 else c); return s
T5 = at('five black')
def j_make(u, b, t):                     # five hoods, one after the other
    s = town(sc(lerp((6.0, 1.5, -2.0), (6.7, 1.6, -2.6), u), (6.55, 1.45, RZ), t=t, fl=0.86)); on = [t > T5 - 0.1 + 0.16 * i for i in range(5)]
    for i in range(5): c = me(t, None, 1.0, 0.3) if i == 4 else folk(i, t, 0, 0.9); put(s, i, stick3d(WX[i], RZ, 0.0, pose('hood' if not on[i] and t > T5 - 0.4 + 0.16 * i else 'cheer' if on[i] else 'stand', t + 0.2 * i), t + 0.2 * i), robe(c) if on[i] else c)
    return s
def j_one(u, b, t):                      # one for me
    s = town(sc(lerp((8.3, 1.5, -6.0), (8.6, 1.65, -6.6), u), (8.8, 1.7, RZ), t=t, fl=0.98)); put(s, 4, stick3d(8.8, RZ, 0.0, dict(pose('hips', t), tilt=0.12 * math.sin(t * 6)), t), meh(t, None, 1.0, 0.2, 1.0)); return s
def j_four(u, b, t):                     # four for my neighbors: they pose
    s = town(sc(lerp((5.6, 1.2, -3.0), (6.3, 1.3, -3.4), u), (6.05, 1.45, RZ), t=t, fl=0.9)); [put(s, i, stick3d(WX[i], RZ, 0.15 * math.sin(i * 3), pose(('hips', 'fists', 'arms', 'wave')[i], t + i), t + i), fk(i, t, 0.3, 1.0, 0.3, 1.1)) for i in range(4)]; return s
def j_dark(u, b, t):                     # dark: he comes up the road
    z = -15.8 + 1.7 * b; s = town(sc(lerp((8.6, 1.0, -9.2), (8.2, 1.2, -9.6), u), (7.0, 1.7, -15.0), night=0.55 + 0.37 * ez(b / 0.4), t=t, fl=0.95)); B(s, stick3d(7.0, z, 0.15, walk(1.7 * b, pose('stand', t), 1.7), t, s=1.15), hooded(0.9)); s['glow'] = (7.0, 0.4, z + 1.0, 0.5); return s
def j_more(u, b, t):                     # five more of him
    s = town(sc(lerp((9.1, 1.9, -5.6), (7.0, 1.9, -1.4), ez(b / 0.9)), lerp((9.2, 1.7, RZ), (7.0, 1.5, RZ), ez(b / 0.9)), night=0.8, t=t, fl=0.8)); return row(s, t, lambda i: pose('stand', t + i), 0.0, 0.9)
def turn(s, t, side, sm):
    F = side * 1.0; B(s, stick3d(7.0, -8.6, 0.55 * F, pose('stand', t), t, s=1.1), hooded(0.9)); return s
def j_left(u, b, t):                     # he looks left (our right)
    k = ez(b / 0.35); s = town(sc(lerp((7.2, 1.75, -5.3), (7.1, 1.85, -5.8), u), (7.0, 1.95, -8.6), night=0.8, t=t, fl=0.95)); B(s, stick3d(7.0, -8.6, 0.9 * k, pose('stand', t), t, s=1.1), hooded(0.9)); s['glow'] = (7.0, 0.8, -7.4, 0.35); return s
def j_hood1(u, b, t):                    # hood
    s = town(sc(lerp((8.2, 1.7, -6.6), (8.3, 1.75, -7.1), u), (8.9, 1.75, RZ), night=0.62, t=t, fl=1.0)); C(s, stick3d(8.9, RZ, -0.2, pose('stand', t), t), fk(0, t, 0, 0.0, 0.0, 1.2) | dict(look=(-0.5, 0))); return s
def j_right(u, b, t):
    k = ez(b / 0.35); s = town(sc(lerp((6.8, 1.75, -5.3), (6.9, 1.85, -5.8), u), (7.0, 1.95, -8.6), night=0.8, t=t, fl=0.95)); B(s, stick3d(7.0, -8.6, 0.9 - 1.8 * k, pose('stand', t), t, s=1.1), hooded(0.9)); s['glow'] = (7.0, 0.8, -7.4, 0.35); return s
def j_hood2(u, b, t):                    # hood!
    s = town(sc(lerp((5.9, 1.7, -6.6), (5.7, 1.75, -7.1), u), (5.0, 1.75, RZ), night=0.62, t=t, fl=1.0)); C(s, stick3d(5.0, RZ, 0.2, dict(pose('stand', t), tilt=0.1), t), fk(1, t, 0, 0.9, -0.4, 1.25) | dict(look=(0.5, 0))); return s
def lift(t, k): return mix(pose('stand', t), dict(pose('stand', t), aR=(0.25, 2.3, 0.15, 2.85)), k)
T_H, T_W = at('he lifts one'), at('and we all')
def j_lift(u, b, t):                     # he lifts one hand
    s = town(sc(lerp((10.9, 1.4, -5.3), (10.5, 1.6, -5.9), u), (10.0, 1.95, RZ), night=0.8, t=t, fl=0.88)); J = stick3d(LX[5], RZ, 0.0, lift(t, ez((b - 0.25) / 0.4)), t, s=1.1); C(s, J, hooded(0.9)); s['glow'] = (LX[5], 0.6, RZ + 1.1, 0.4); B(s, stick3d(LX[4], RZ, 0.0, pose('stand', t), t), meh(t, 0, 0.2, 0.0, 1.1, (0.95, 0.2))); return s
def j_all(u, b, t):                      # and we all lift one hand
    s = town(sc(lerp((6.4, 1.5, -1.0), (7.0, 1.6, -1.5), u), (7.05, 1.55, RZ), night=0.72, t=t, fl=0.78)); return row(s, t, lambda i: lift(t, 1.0 if i == 5 else ez((t - T_W - 0.12 - 0.07 * (4 - i)) / 0.25)), 0.3, 1.0, look=(0.7, 0))
def j_laugh(u, b, t):                    # trying not to laugh
    w = 0.03 * math.sin(t * 36); s = town(sc(lerp((9.2, 1.65, -6.3), (9.0, 1.78, -6.9), u), (8.8, 1.8, RZ), night=0.6, t=t, fl=1.0)); B(s, stick3d(LX[4], RZ, 0.0, dict(lift(t, 1.0), bob=w, aL=(0.9, 0.05, 2.7, -0.45)), t), meh(t, 0.3 * talk(t), 1.0, -0.5, 0.5 + 0.5 * (math.sin(t * 4) > 0), (0.8 * math.sin(t * 2), 0))); C(s, stick3d(LX[5], RZ - 0.2, 0.0, lift(t, 1.0), t, s=1.1), hooded(0.9)); return s
T_OUT = at('out') - 0.02
def black(s, k): return over(s, lambda c: E.rect(c, 0, 0, E.W, E.H, (0, 0, 0.01, k)))
def j_out(u, b, t):                      # flicker... dark
    s = town(sc(lerp((6.4, 1.7, -1.2), (6.8, 1.8, -1.6), u), (7.05, 1.55, RZ), night=0.8, t=t, fl=0.78)); row(s, t, lambda i: pose('stand', t + i), -0.2, 1.3, -0.6, look=(0.6 * math.sin(t * 5), 0)); k = 0.96 if t > T_OUT else 0.75 * (math.sin(t * 31) > 0.45) * (b > 0.2); return black(s, k)
def j_gone(u, b, t):                     # and he is gone: an empty spot of light on the road
    s = town(sc(lerp((8.7, 1.6, -4.4), (9.1, 1.6, -4.9), u), (9.5, 1.5, RZ), night=0.45, t=t, fl=0.85)); B(s, stick3d(LX[4], RZ, 0.5, mix(pose('stand', t), pose('arms', t), ez((b - 0.3) / 0.2)), t), meh(t, None, 0.3, -0.7, 1.3, (0.9, 0))); return s
def j_did(u, b, t):                      # party
    s = town(sc(lerp((6.9, 0.8, -2.0), (6.4, 1.0, -2.5), u), (6.53, 1.6, RZ), night=0.3, t=t, fl=0.8)); return row(s, t, lambda i: pose('cheer', t + i * 0.21), 1.0, 1.05, he=False)
def j_away(u, b, t):                     # so proud
    s = town(sc(lerp((9.4, 1.5, -6.0), (9.0, 1.7, -6.5), u), (8.8, 1.74, RZ), night=0.3, t=t, fl=1.0)); B(s, stick3d(LX[4], RZ, 0.0, pose('hips', t), t), meh(t, None, 1.0, 0.7, 0.85)); C(s, stick3d(LX[3], RZ - 0.5, 0.0, pose('cheer', t), t), fk(3, t, 0.6, 1.0)); return s
T_OFF = at('hoods off')
WN = ('one', 'two', 'three', 'four', 'five', 'six')
CT = [next(a for (a, _, _), w in zip(WORDS, TEXT) if a > T_OFF and w == n) for n in WN]
def who(s, t, i, off):                   # number i with or without the hood
    p = pose('cheer' if off and t - CT[i] < 0.6 else 'stand', t + i)
    if i == 4: put(s, 4, stick3d(LX[4], RZ, 0.0, p, t), (me if off else meh)(t, None, 0.9, 0.0, 1.05))
    elif i == 5: put(s, 5, stick3d(LX[5], RZ, 0.0, pose('stand', t), t, s=1.1), hooded(0.0))
    else: put(s, i, stick3d(LX[i], RZ, 0.0, p, t), (folk if off else fk)(i, t, 0, 0.9))
def j_off(u, b, t):                      # everybody, hoods off (number six is not in the picture yet)
    s = town(sc(lerp((6.4, 1.5, -2.0), (6.2, 1.6, -3.0), u), (6.53, 1.5, RZ), night=0.25, t=t, fl=0.85)); return row(s, t, lambda i: pose('talk' if i == 4 else 'stand', t + i), 0.9, he=False)
def j_count(u, b, t):                    # one, two, three, four, five
    x = LX[0]
    for i in range(1, 5): x += (LX[i] - LX[i - 1]) * ez((t - CT[i] + 0.18) / 0.26)
    s = town(sc((x + 0.1, 1.65, -6.0 - 0.15 * u), (x, 1.85, RZ), night=0.25, t=t, fl=0.92)); [who(s, t, i, t > CT[i] - 0.03) for i in range(5)]
    return over(s, lambda c: [num(c, s, LX[i], RZ, i + 1, t - CT[i]) for i in range(5)] and None)
def j_six(u, b, t):                      # six?
    s = town(sc(lerp((8.8, 1.65, -6.0), (9.9, 1.75, -6.2), out(b / 0.35)), lerp((8.8, 1.85, RZ), (9.95, 1.95, RZ), out(b / 0.35)), night=0.3 + 0.4 * u, t=t, fl=0.92)); who(s, t, 4, True); who(s, t, 5, False); return over(s, lambda c: num(c, s, LX[5], RZ, '6?', b - 0.15, 2.95, "#ffe14d"))
def j_wait(u, b, t):                     # his smile dies
    s = town(sc(lerp((8.5, 1.65, -6.2), (8.65, 1.75, -6.9), u), (8.8, 1.78, RZ), night=0.6, t=t, fl=1.0)); B(s, stick3d(LX[4], RZ, 0.0, pose('stand', t), t), me(t, None, -0.5, -0.8, 1.3, (0.9, 0))); return s
def j_only(u, b, t):                     # he counts on his fingers
    s = town(sc(lerp((8.9, 1.6, -5.9), (8.8, 1.75, -6.4), u), (8.8, 1.74, RZ), night=0.65, t=t, fl=1.0)); B(s, stick3d(LX[4], RZ, 0.0, mix(pose('hold', t), pose('shrug', t), ez((t - at('hoods', 3)) / 0.3)), t), me(t, None, -0.4, -0.9, 1.2, (0, -0.6))); return s
T6 = at('and number six')
def j_num6(u, b, t):                     # shoulder to shoulder: the red eyes open
    k = ez((b - 0.35) / 0.15); s = town(sc(lerp((9.2, 1.7, -5.6), (9.45, 1.85, -6.4), u), (9.45, 1.9, RZ), night=0.85, t=t, fl=0.98, shake=0.012)); B(s, stick3d(LX[4], RZ, 0.0, pose('stand', t), t), me(t, None, -0.8, -1.0, 1.33, (0.95, 0.1))); C(s, stick3d(LX[5], RZ, -0.12, pose('stand', t), t, s=1.1), hooded(0.95 * k) if k > 0 else hooded(0.0)); s['glow'] = (LX[5], 0.9, RZ + 1.1, 0.5 * k); return s
def j_isnt(u, b, t):                     # he slowly turns to Henry
    s = town(sc(lerp((9.7, 1.8, -6.6), (9.85, 1.95, -7.3), u), (10.0, 2.05, RZ), night=0.92, t=t, fl=1.0)); C(s, stick3d(LX[5], RZ, -0.7 * ez(b / 0.8), pose('stand', t), t, s=1.1), hooded(0.95)); s['glow'] = (LX[5], 0.9, RZ + 1.2, 0.5); return s
def j_face(u, b, t):                     # the hand on the hood
    s = town(sc(lerp((6.1, 1.6, -6.9), (6.7, 1.95, -7.9), u), (7.0, 2.05, -10.7), night=0.88, t=t, fl=1.05)); B(s, stick3d(7.0, -10.7, -0.05, mix(pose('stand', t), pose('hood', t), ez((b - 0.4) / 0.8)), t, s=1.15), hooded(0.9)); s['glow'] = (7.0, 0.4, -9.4, 0.5); k = pp(t, at('at two fifty')); return over(s, lambda c: tag(c, 540, 300, f'{IG} / 250', IGC, 70, k) if k else None)
def j_need(u, b, t):                     # over the town
    a = 0.5 - 0.35 * u; s = town(sc((30 * math.sin(a), 15 - 2 * u, -10 + 32 * math.cos(a)), (0.5, 0.8, -8), night=0.3, t=t, fl=0.95, fog=FAR * 2)); k = pp(t, at('sixty-one')); return over(s, lambda c: E.text(c, f'{250 - IG} TO GO', 540, 520, 150 * max(0.05, k), "#ffffff", stroke="#000000", sw=20) if k else None)
T_B = at("and i'll build")
def j_you(u, b, t):                      # your house
    s = town(sc(lerp((8.9, 1.7, -3.7), (8.0, 1.75, -4.5), u), lerp((6.2, 1.75, -8.6), (5.7, 1.8, -8.6), u), night=0.1, t=t, fl=0.92)); g = newhouse(s, t, T_B + 0.3, 2); B(s, stick3d(7.0, -7.6, 0.42, mix(pose('talk', t), pose('present', t), ez((t - T_B) / 0.3)), t), me(t, None, 0.8, -0.2, 1.08)); s['labels'] = [sign((SPOT[0], 3.8, SPOT[1]), 'YOUR NAME', '#27ae60', (g - 0.6) * 4, 1.5)]; return s
def hoods6(s, t, red_):                  # six black hoods without a face in the dark
    for i in range(6): (B if i == 0 else C)(s, stick3d(7.0 + (-2.2, -1.3, -0.42, 0.46, 1.34, 2.22)[i], -9.6 - 0.5 * (i % 2), 0.05 * math.sin(i * 2.0), pose('stand', t + i), t + i, s=1.06), hooded(red_(i)))
    return s
def j_again(u, b, t):                    # dark again: he looks over his shoulder
    s = town(sc(lerp((6.5, 1.7, -5.0), (6.9, 1.78, -5.7), u), (7.0, 1.78, -7.6), night=0.85 * ez(b / 0.4), t=t, fl=1.0)); A(s, stick3d(7.0, -7.6, 0.0, pose('stand', t), t), me(t, None, -0.6, -0.8, 1.3, (0.9 * math.sin(t * 5), 0))); return hoods6(s, t, lambda i: 0.0)
T_L = at('which one')
def j_last(u, b, t):                     # six of them... and one pair of eyes opens
    s = town(sc(lerp((7.0, 1.7, -2.6), (7.03, 1.85, -3.6), u), (7.03, 1.6, -9.8), night=0.93, t=t, fl=0.72, shake=0.012)); k = ez((t - at('is him')) / 0.1); hoods6(s, t, lambda i: 0.95 * k if i == 3 else 0.0); s['glow'] = (7.46, 1.0, -8.6, 0.12 + 0.6 * k); return s

g = 0.04
SHOTS = hook_shots() + [(a - g, f, w) for a, f, w in ((at('and it gets'), j_worse, 0), (at('every night'), j_guy, 1), (at('and counts my'), j_counts, 1), (at("so i'm like"), j_okay, 1), (at('you like hoods'), j_like, 0), (at('so i make'), j_make, 1), (at('one for me'), j_one, 0), (at('four for my'), j_four, 1), (at('and it gets dark'), j_dark, 1), (at("and there's five"), j_more, 0),
         (at('he looks left'), j_left, 1), (at('hood', 1), j_hood1, 0), (at('he looks right'), j_right, 1), (at('hood', 2), j_hood2, 0), (T_H, j_lift, 0), (T_W, j_all, 0), (at("i'm trying"), j_laugh, 0), (at('and then the'), j_out, 0), (at("and he's gone"), j_gone, 0), (at('we did it'), j_did, 1), (at('we scared'), j_away, 0), (at('so everybody'), j_off, 1), (CT[0] - 0.08, j_count, 0),
         (CT[5] - 0.08, j_six, 0), (at('wait'), j_wait, 0), (at('i only made'), j_only, 0), (T6, j_num6, 0), (at("isn't taking"), j_isnt, 0), (at('at two fifty'), j_face, 1), (at("that's sixty-one"), j_need, 1), (at('so follow me'), j_you, 1), (at("because it's dark"), j_again, 1), (at("and i don't"), j_last, 0))]
S = {f.__name__: a for a, f, _ in SHOTS}
FX = hook_fx() + [("heartbeat", S['j_guy'], 0.8), ("tick", S['j_counts'], 0.5), ("ding", at('okay'), 0.4), ("pop", S['j_like'] + 0.38, 0.5)] + [("pop", T5 - 0.1 + 0.16 * i, 0.45) for i in range(5)] + [("heartbeat", S['j_dark'], 0.8), ("boing", S['j_more'] + 0.3, 0.5), ("boing", S['j_hood1'] + 0.1, 0.4), ("boing", S['j_hood2'] + 0.1, 0.5), ("whoosh", T_W + 0.1, 0.5), ("ding", T_W + 0.45, 0.35), ("buzz", S['j_out'] + 0.15, 0.4), ("boom", T_OUT, 0.8), ("ding", S['j_did'], 0.5), ("whoosh", T_OFF, 0.4)] + \
     [("pop", x, 0.5) for x in CT[:5]] + [("boing", CT[5], 0.6), ("riser", S['j_only'], 0.5), ("boom", S['j_num6'] + 0.4, 1.0), ("heartbeat", S['j_isnt'], 0.8), ("riser", S['j_face'], 0.5), ("boom", at('sixty-one'), 0.5), ("pop", T_B + 0.35, 0.6), ("ding", T_B + 0.75, 0.5), ("heartbeat", S['j_again'], 0.8), ("boom", at('is him'), 1.0)]
hud.steps = [(0.0, None)]
STORY = story(SHOTS, FX, 'town3d_ig_story_2026_12_27', lambda x: 1 if x < at('every night') or S['j_okay'] <= x < S['j_dark'] or S['j_did'] <= x < S['j_six'] or S['j_need'] <= x < S['j_again'] else 2)
if __name__ == '__main__': print(','.join(str(int(30 * (a + (z - a) * k))) for (a, _, _), z in zip(SHOTS[8:], [s[0] for s in SHOTS[9:]] + [END]) for k in (0.35, 0.85)), END, len(SHOTS))
