# "Three knocks", part 2 (YouTube town, 2026-12-31): the dark house belongs to the other Henry. He built a house for everybody and nobody ever knocks on his.
# Henry knocks three times, the light goes on. Now he comes every midnight... but tonight he stands next to Henry, and the knocks come from inside.
# Run: STICKY_STATE=../state/town3d.json FPS=30 python town3d.py town3d_knock_p2 out.mp4 [frame list]     (no screen: GL_EGL=1)
import os
os.environ['NARRATION'] = 'knock_p2'
from knock_kit import *
KS, KI = KN(), KN('knock2'); T_OFF = at('falls off') - 0.05; T_ON = at('turns on'); HZ_ = -10.45
def dplate(s): return h_over(s, lambda c: plate(c, s, (0.0, 1.62, DH[1] + 1.8), 'HENRY'))
def nh(t, m=0.0, sm=-0.2, br=-0.6, eye=1.0, look=(0, 0)): return disguise(t, m, sm, br, eye, look)

def b_dark(u, b, t):
    s = dplate(far_side(lerp((2.4, 1.5, -2.6), (1.1, 1.5, -6.2), ez(u)), (-0.2, 1.8, -12.8), t, gate=1.0, night=0.76, fl=0.76)); A(s, stick3d(-0.8, -10.2, math.pi - 0.25, pose('stand', t), t), henry(t)); return s
def b_name(u, b, t): return dplate(far_side(lerp((0.55, 1.4, -8.3), (0.1, 1.52, -10.0), out(u)), (0.0, 1.55, -12.0), t, gate=1.0, night=0.7, fl=0.88))
def hface(u, b, t, x=0.0, z=-9.6, m=None, **k):        # Henry in front of the house, soft light on his face
    s = far_side(lerp((x + 0.6, 1.62, z + 3.1), (x + 0.25, 1.72, z + 2.5), u), (x, 1.74, z), t, fl=0.97, **k); s['glow'] = (x + 0.9, 2.1, z + 2.3, -1.35); s['portal'] = (9.0, -2.5, 1.6, 1.0); return s
def b_never(u, b, t): s = hface(u, b, t); A(s, stick3d(0.0, -9.6, 0.0, pose('shrug', t), t), henry(t, talk(t), -0.4, -0.5, 1.2, (0.5 * math.sin(b * 4), 0))); return s
def b_then(u, b, t):
    k = ez((t - at('remember')) / 0.3); s = hface(u, b, t); A(s, stick3d(0.0, -9.6, 0.1, mix(pose('stand', t), dict(pose('stand', t), aR=(0.5, 1.0, 1.0, 2.6)), k), t), henry(t, talk(t), 0.0, -0.3 - 0.5 * k, 1.0 + 0.25 * k, (0, 0.6 * k))); return s
def b_too(u, b, t):                      # and there he is, behind Henry
    s = far_side(lerp((1.6, 1.55, -5.3), (1.0, 1.65, -5.9), u), (0.25, 1.62, -9.2), t, fl=0.74); s['glow'] = (1.2, 2.2, -6.9, -1.7); A(s, stick3d(-0.45, -8.7, 0.15, dict(pose('stand', t)), t), henry(t, talk(t), -0.2, -0.6, 1.2, (0.9, 0))); J = stick3d(1.0, -10.1, -0.1, pose('sad', t), t); B(s, J, nh(t)); return stache(s, J)
def b_his(u, b, t): s = dplate(far_side(lerp((1.9, 1.0, -6.4), (1.5, 1.1, -7.1), u), (0.0, 2.0, -13.0), t, night=0.76, fl=0.84)); return s
def b_around(u, b, t):                   # the whole town shines
    a = -0.9 + 1.5 * u; return far_side((0.0, 4.6, 10.0), (12 * math.sin(a), 2.4, 10.0 - 12 * math.cos(a)), t, fl=0.72, fog=FAR)
def b_every(u, b, t): a = -0.35 + 0.35 * u; return far_side((40 * math.sin(a), 22 - 3 * u, -8 + 38 * math.cos(a)), (0, 0.5, -9), t, fl=0.88, fog=FAR)
def b_except(u, b, t): return far_side(lerp((3.4, 5.4, -0.8), (2.0, 3.0, -4.6), ez(u)), (0.0, 1.6, -13.4), t, fl=0.84)
def two(cam, tgt, t, Ja, ca, Jb, cb, **k): s = far_side(cam, tgt, t, **k); s['glow'] = (0.9, 2.3, -7.0, -1.8); A(s, Ja, ca); B(s, Jb, cb); return s
def b_why(u, b, t):
    Jb = stick3d(0.85, -9.5, -0.95, pose('sad', t), t); s = two(lerp((-0.5, 1.6, -5.0), (-0.1, 1.65, -5.6), u), (0.05, 1.62, -9.4), t, stick3d(-0.75, -9.4, 0.95, pose('talk', t), t), henry(t, talk(t), -0.2, 0.4, 1.0, (0.7, 0)), Jb, nh(t, look=(-0.7, 0)), fl=0.92); return stache(s, Jb)
def b_off(u, b, t):                      # the mustache slides down, slowly
    g = max(0.0, t - T_OFF); p = ez(g / 0.4); J = stick3d(0.0, -9.6, 0.0, pose('stand', t), t); s = far_side(lerp((0.4, 1.66, -6.7), (0.15, 1.72, -7.2), u), (0.0, 1.74 - 0.1 * p, -9.6), t, fl=0.97); s['glow'] = (0.9, 2.1, -7.2, -1.6); B(s, J, nh(t, 0.15 * p, -0.2 - 0.4 * p, -0.8, 1.0 + 0.2 * p, (0, -0.5 * p)))
    return stache(s, J, 1.0, (0.05 * g, -2.2 * g * g, 0.12 * g), 0.5 * g) if g < 1.0 else s
def b_shoes(u, b, t):                    # white shoes, a mustache on the ground
    s = far_side(lerp((0.9, 1.5, -7.2), (0.7, 1.2, -7.5), u), lerp((0.0, 1.5, -9.6), (0.0, 0.5, -9.5), ez(u * 1.2)), t, fl=0.92); s['glow'] = (0.9, 2.1, -7.2, -1.7); B(s, stick3d(0.0, -9.6, 0.1, dict(pose('sad', t), tilt=0.5), t), nh(t, 0, -0.6, -1.0, 0.75, (0, -1.0)))
    return s
def b_built(u, b, t):                    # his line, one long quiet shot
    k = ez((t - at('nobody ever')) / 0.5); s = far_side(lerp((0.75, 1.6, -6.6), (0.2, 1.72, -7.35), u), (0.0, 1.70, -9.6), t, fl=0.97); s['glow'] = (0.9, 2.1, -7.2, -1.75); B(s, stick3d(0.0, -9.6, 0.05, dict(pose('sad', t), tilt=0.26 - 0.1 * k), t), nh(t, talk(t, 'ig'), -0.5 - 0.3 * k, -1.0, 0.95, (0.3 * math.sin(b * 0.9), -0.7 + 0.8 * k))); return s
def b_oh(u, b, t): s = hface(u, b, t); A(s, stick3d(0.0, -9.6, -0.1, dict(pose('stand', t), tilt=0.12), t), henry(t, talk(t), -0.5, -1.0, 1.1, (-0.4, 0))); return s
def b_mad(u, b, t): s = hface(u, b, t); A(s, stick3d(0.0, -9.6, 0.1, dict(pose('fists', t), bob=0.03 * abs(math.sin(t * 9))), t), henry(t, talk(t), -0.3, 0.9 - 1.6 * ez((b - 1.0) / 0.5), 1.0, (0.4, 0))); return s
def b_walk(u, b, t):
    d = 1.5 * b; z = max(HZ_, -7.6 - d); s = dplate(far_side(lerp((2.6, 1.3, -4.6), (2.1, 1.45, -6.0), u), (0.0, 1.6, -11.0), t, night=0.74, fl=0.86)); A(s, stick3d(0.0, z, math.pi, walk(d, pose('stand', t), 1.5) if z > HZ_ else pose('stand', t), t), henry(t)); return s
def b_knock(u, b, t):
    s = far_side(lerp((4.4, 1.45, -8.6), (3.8, 1.5, -8.9), u), (0.1, 1.5, -11.0), t, night=0.74, fl=0.9, shake=jolt(t, KS)); s['glow'] = (1.8, 2.3, -9.0, -0.9); A(s, stick3d(0.12, HZ_, math.pi, knockpose(t, KS), t), henry(t, 0, 0.3)); return s
def b_on(u, b, t):                       # click
    k = 0.0 if t < T_ON else (1.0 if t > T_ON + 0.16 or t < T_ON + 0.07 else 0.4); s = far_side(lerp((2.3, 1.25, -5.4), (1.9, 1.35, -5.0), u), (0.0, 1.9, -12.6), t, lit=k, lamp=1.25, night=0.8, fl=0.84); A(s, stick3d(-0.7, -10.0, math.pi - 0.3, pose('stand', t), t), henry(t)); B(s, stick3d(0.9, -9.5, math.pi + 0.3, pose('stand', t), t), nh(t)); return s
def b_smile(u, b, t):                    # and he smiles
    k = ez((b - 0.2) / 0.7); s = far_side(lerp((0.6, 1.62, -6.6), (0.2, 1.72, -7.3), u), (0.0, 1.74, -9.6), t, lit=1.0, fl=0.97); s['glow'] = (0.9, 2.1, -7.2, -2.3); B(s, stick3d(0.0, -9.6, 0.0, dict(pose('stand', t), tilt=0.1 - 0.12 * k), t), nh(t, 0.12 * k, -0.4 + 1.4 * k, -0.7 + 0.5 * k, 1.05, (0, 0.2))); return s
def b_real(u, b, t):
    s = two(lerp((0.3, 1.5, -4.7), (0.0, 1.6, -5.2), u), (0.0, 1.6, -9.5), t, stick3d(-0.62, -9.5, 0.35, dict(pose('stand', t), aL=(0.35, 1.2, 0.25, 1.35)), t), henry(t, talk(t), 1.0, -0.4, 1.05, (0.5, 0)), stick3d(0.62, -9.5, -0.3, pose('stand', t), t), nh(t, 0.2, 1.0, -0.4, 1.0, (-0.5, 0)), lit=1.0, fl=0.92); s['glow'] = (0.6, 2.4, -7.0, -2.3); return s
KZ = 5.25; K3 = [at('he knocks') + 0.1 + 0.24 * i for i in range(3)]
def b_now(u, b, t):
    s = home(lerp((4.6, 1.5, 8.2), (4.0, 1.55, 7.6), u), (0.1, 1.55, 4.7), t, fl=0.88, shake=jolt(t, K3, 0.015)); B(s, stick3d(0.12, KZ, math.pi, knockpose(t, K3), t), nh(t, 0, 0.9)); return s
def b_say(u, b, t):                      # both of them at the door
    s = home(lerp((0.5, 1.55, 10.4), (0.2, 1.62, 9.8), u), (0.0, 1.62, 5.4), t, lamp=1.2, fl=0.92); s['glow'] = (0.6, 2.4, 7.9, -2.0); A(s, stick3d(-0.65, 5.3, 0.4, pose('wave', t), t), henry(t, talk(t), 1.0, -0.3, 1.05, (0.5, 0))); B(s, stick3d(0.75, 5.6, -0.3, pose('wave', t + 0.4), t), nh(t, 0.2, 1.0, -0.4, 1.0, (-0.4, 0))); return s
def b_name2(u, b, t):
    s = home(lerp((0.6, 1.55, 9.4), (0.3, 1.66, 8.7), u), (0.0, 1.72, 5.6), t, fl=0.95); s['glow'] = (0.8, 2.3, 7.9, -1.9); A(s, stick3d(0.0, 5.6, 0.0, mix(pose('talk', t), dict(pose('stand', t), aR=(1.3, 0.1, 1.4, 0.05)), ez((t - at('leave')) / 0.3)), t), henry(t, talk(t), 0.8, -0.3, 1.08)); k = E.ease_out_back(min(1, max(0.01, (t - at('leave')) / 0.25))) if t > at('leave') else 0
    return h_over(s, lambda c: pill(c, 540, 330, 'COMMENT YOUR NAME', '#27ae60', 60, k) if k else None)
def pair(cam, tgt, t, sm, br, eye, lk=(0, 0), m=0.0, shake=0.0, p='stand', fl=0.92, w=1.6):
    s = home(cam, tgt, t, fl=fl, shake=shake); s['glow'] = (0.5, 2.3, 9.3, -w); A(s, stick3d(-0.55, 7.0, 0.05, pose(p, t), t), henry(t, talk(t), sm, br, eye, lk)); B(s, stick3d(0.6, 7.0, -0.05, pose(p, t + 0.3), t), nh(t, m, sm, br, eye, (-lk[0], lk[1]))); return s
def b_next(u, b, t): return pair(lerp((0.5, 1.5, 11.8), (0.2, 1.6, 11.2), u), (0.0, 1.65, 7.0), t, 0.8, -0.3, 1.0, (0.0, 0))
def b_some(u, b, t):                     # the door behind them
    e = ez((t - KI[0]) / 0.15); return pair(lerp((0.2, 1.75, 10.6), (0.05, 1.8, 10.0), u), (0.0, 1.75, 6.0), t, 0.8 - 1.5 * e, -0.3 - 0.7 * e, 1.0 + 0.33 * e, (0.0, 0), shake=jolt(t, KI, 0.05), fl=0.92, w=1.4)
def b_goes(u, b, t):                     # um... that's not me
    s = home(lerp((0.9, 1.65, 9.6), (0.7, 1.74, 9.1), u), (0.6, 1.76, 7.0), t, fl=0.97); s['glow'] = (1.3, 2.1, 9.2, -1.5); B(s, stick3d(0.6, 7.0, 0.05, dict(pose('fists', t), bob=0.012 * math.sin(t * 40)), t), nh(t, talk(t, 'ig'), -0.7, -1.0, 1.3, (0.6 * math.sin(t * 5), 0))); return s
T_IN = at('from the inside')
def b_in(u, b, t):                       # the door, and the light goes out
    off = t > T_IN + 0.75; s = home(lerp((0.7, 1.45, 9.6), (0.15, 1.3, 6.4), ez(u)), (0.0, 1.35, 3.8), t, night=0.88 + 0.07 * off, lamp=0.12 if off else 1.0 - 0.25 * (math.sin(t * 37) > 0.6), fl=0.88, shake=0.01 + 0.03 * math.exp(-max(0, t - T_IN) * 3) * (t > T_IN)); return s

g_ = 0.04
SHOTS = [(0.0, b_dark, 0)] + [(at(p, n) - g_, f, w) for p, n, f, w in (('and my name', 0, b_name, 0), ("but i've", 0, b_never, 0), ('and then i', 0, b_then, 0), ('his name is', 0, b_too, 0), ("it's his", 0, b_his, 0), ('and i look', 0, b_around, 0), ('every single', 0, b_every, 0), ('except his', 0, b_except, 0), ('so i say', 0, b_why, 1), ('and the mustache', 0, b_off, 0), ('and he looks', 0, b_shoes, 0),
         ('i built', 0, b_built, 0), ('oh', 0, b_oh, 0), ("and i'm supposed", 0, b_mad, 0), ('but i walk', 0, b_walk, 1), ('and i knock', 0, b_knock, 0), ('and the light', 0, b_on, 0), ('and he smiles', 0, b_smile, 0), ('a real one', 0, b_real, 0), ('so now', 0, b_now, 1), ('and i say', 0, b_say, 0), ('and if you', 0, b_name2, 0), ('but tonight', 0, b_next, 1), ('and somebody', 0, b_some, 0), ('and he goes', 0, b_goes, 0), ('because', 0, b_in, 0))]
S = {f.__name__: a for a, f, _ in SHOTS}
CUES = [('riser', 0.0, 0.5), ('hit', S['b_name'] + 0.9, 0.5), ('pop', T_OFF, 0.5), ('steps', S['b_walk'], 0.7), ('knock', KS[0], 1.0), ('switch', T_ON - 0.02, 1.0), ('shimmer', T_ON + 0.1, 0.7), ('knock', K3[0], 0.7), ('knock', KI[0], 1.25), ('hit', KI[0] + 0.9, 0.5), ('riser', S['b_in'] - 0.5, 0.7), ('hit', T_IN + 0.75, 1.0)]
MOOD = [(0.0, 'dark'), (S['b_too'], 'warm'), (S['b_some'] - 0.1, 'dark')]
hud.steps = [(0.0, None)]
STORY = story(SHOTS, [], 'town3d_knock_p2', lambda x: 1, gain=0.0)
if __name__ == '__main__': Z_ = [s[0] for s in SHOTS[1:]] + [END]; print(','.join(str(int(30 * (a + (z - a) * 0.6))) for (a, _, _), z in zip(SHOTS, Z_)))
