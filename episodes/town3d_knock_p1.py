# "Three knocks", part 1 (YouTube town, 2026-12-31): every night at midnight somebody knocks and nobody is there. Henry hides: it is Not Henry.
# He does not run, he looks at the lit window and whispers good night. Henry follows him through the portal: one dark house, and the name on it is Henry.
# Run: STICKY_STATE=../state/town3d.json FPS=30 python town3d.py town3d_knock_p1 out.mp4 [frame list]     (no screen: GL_EGL=1)
import os
os.environ['NARRATION'] = 'knock_p1'
from knock_kit import *
CROUCH_ = CROUCH; KS = KN(); T1 = at('somebody knocks'); K0 = [T1 + 0.5 + 0.28 * i for i in range(3)]; TX, TZ = 5.15, 5.15        # the tree he hides behind
def nh(t, m=0.0, sm=0.0, br=-0.5, eye=1.0, look=(0, 0)): return disguise(t, m, sm, br, eye, look)

def a_house(u, b, t): return home(lerp((3.4, 1.5, 14.5), (1.9, 1.55, 11.6), u), (0.1, 1.9, 3.0), t, fl=0.86)
def a_door(u, b, t):                     # the door shakes, nobody is there
    return home(lerp((0.9, 1.25, 7.6), (0.55, 1.2, 6.7), u), (0.0, 1.25, 3.6), t, fl=0.9, shake=jolt(t, K0, 0.06))
def a_look(u, b, t):                     # Henry on the doorstep, left, right
    y = 0.8 * math.sin(b * 3.4); s = home(lerp((0.9, 1.5, 9.2), (0.5, 1.6, 8.4), u), (0.0, 1.62, 5.1), t, fl=0.92); A(s, stick3d(0.0, 5.0, y, dict(pose('stand', t), lean=0.08), t), henry(t, talk(t), -0.3, -0.6, 1.2, (0.7 * math.sin(b * 3.4), 0))); return s
def a_empty(u, b, t):                    # over his shoulder: an empty street
    s = home(lerp((0.9, 2.1, 2.9), (1.1, 2.2, 3.5), u), (-0.7, 1.35, 12.0), t, fl=0.8); s['houses'] = [h for h in s['houses'] if not near_house(h, HH, 1)]; s['glow'] = (0.6, 2.4, 4.4, -1.6); A(s, stick3d(0.0, 5.4, 0.0, pose('shrug', t), t), henry(t)); return s
def a_wind(u, b, t):
    s = home(lerp((-1.6, 1.5, 9.4), (-0.9, 1.6, 8.6), u), (0.0, 1.6, 5.3), t, fl=0.95); A(s, stick3d(0.0, 5.3, -0.15, dict(pose('hips', t), tilt=0.08 * math.sin(t * 5)), t), henry(t, talk(t), 0.5, 0.0, 0.95, (0.4, 0.3)))
    def f(c):
        for i in range(14):
            v = (t * (0.9 + 0.05 * (i % 5)) + i * 0.137) % 1; y = 200 + (i * 397) % 1300 + 40 * math.sin(v * 7 + i); x = -200 + 1500 * v; E.line(c, [(x, y), (x + 200, y + 8 * math.sin(i))], (0.8, 0.88, 1, 0.35), 5)
            if i % 3 == 0: c.save(); c.translate(x + 60, y + 70); c.rotate(t * 7 + i); c.scale(1, 0.5); E.circle(c, 0, 0, 18, (0.75, 0.45, 0.12, 0.9)); c.restore()
    return h_over(s, f)
def a_second(u, b, t):                   # his face, closer and closer
    e = ez((t - at("doesn't knock")) / 0.4); s = home(lerp((0.35, 1.7, 7.9), (0.15, 1.78, 6.95), u), (0.0, 1.78, 5.0), t, fl=1.0); A(s, stick3d(0.0, 5.0, 0.0, mix(pose('stand', t), pose('shock', t), e), t), henry(t, talk(t), -0.2 - 0.5 * e, -0.2 - 0.7 * e, 1.0 + 0.3 * e)); return s
def a_hide(u, b, t):                     # a head behind the tree
    x = TX + 0.2 + 0.65 * out(b / 0.7); s = home(lerp((5.0, 0.5, 8.6), (5.3, 0.5, 8.0), u), (5.55, 1.05, 4.6), t, fl=0.92); s['glow'] = (3.4, 2.2, 6.6, -1.5); A(s, stick3d(x, TZ - 0.75, -0.25, dict(pose('fists', t), **CROUCH_), t), henry(t, talk(t), 0.6, 0.4, 1.05, (-0.7, 0))); return s
T12 = at('midnight', 1)
def a_clock(u, b, t):                    # 11:59 ... 12:00
    s = home(lerp((5.8, 1.2, 15.0), (5.0, 1.8, 14.0), u), (0.6, 3.1, 2.0), t, fl=0.84); w = t >= T12; k = 1 + 0.18 * math.exp(-max(0, t - (T12 if w else t - b)) * 7)
    return h_over(s, lambda c: E.text(c, '12:00' if w else ('11:59' if (t * 2) % 1 < 0.75 else '11 59'), 540, 520, 270 * k, "#ff5a4a" if w else "#ffffff", stroke="#000000", sw=26))
def nhz(t): return 13.6 - 1.35 * (t - S['a_walk'])
def a_walk(u, b, t):                     # from behind: a hat, a long shadow, the lit house in front of him
    z = nhz(t); s = home(lerp((1.5, 0.55, z + 3.6), (1.2, 0.9, z + 3.3), u), (0.0, 1.75, z - 1.5), t, fl=0.86); B(s, stick3d(0.0, z, math.pi, walk(1.35 * b, pose('stand', t), 1.3), t), nh(t)); return s
NZ = 7.6
def facing(cam, tgt, t, J, c, **k): s = home(cam, tgt, t, **k); s['glow'] = (0.9, 2.1, NZ + 2.0, -1.7); B(s, J, c); return stache(s, J)
def a_hat(u, b, t): J = stick3d(0.0, NZ, 0.35, pose('stand', t), t); return facing(lerp((1.0, 2.75, NZ + 1.75), (0.85, 2.6, NZ + 1.6), u), (0.0, 2.0, NZ), t, J, nh(t), fl=1.0)
def a_swe(u, b, t): J = stick3d(0.0, NZ, 0.2, pose('stand', t), t); return facing(lerp((-0.7, 1.2, NZ + 1.9), (-0.5, 1.45, NZ + 1.75), u), (0.0, 1.35, NZ), t, J, nh(t), fl=0.95)
def a_sta(u, b, t): J = stick3d(0.0, NZ, 0.0, pose('stand', t), t); return facing(lerp((0.2, 1.75, NZ + 2.0), (0.05, 1.85, NZ + 1.45), out(u)), (0.0, 1.88, NZ), t, J, nh(t, eye=0.95), fl=0.95)
def a_him(u, b, t):
    J = stick3d(0.0, NZ, 0.0, pose('stand', t), t); s = facing(lerp((-0.7, 1.45, NZ + 3.1), (-0.3, 1.65, NZ + 2.6), out(b / 0.35)), (0.0, 1.78, NZ), t, J, nh(t), fl=0.95, shake=0.06 * math.exp(-b * 6)); return h_over(s, lambda c: pill(c, 540, 330, 'NOT HENRY', '#1f7a4d', 74, E.ease_out_back(min(1, max(0.01, b / 0.22)))))
def a_guy(u, b, t):                      # Henry, very angry leaves
    s = home(lerp((5.0, 1.05, 7.9), (5.35, 1.1, 7.3), u), (5.7, 1.25, 4.4), t, fl=0.98); s['glow'] = (3.9, 2.2, 6.4, -1.7); A(s, stick3d(5.9, TZ - 0.75, -0.3, dict(pose('fists', t), **dict(CROUCH_, bob=-0.74 + 0.02 * abs(math.sin(t * 15)))), t), henry(t, talk(t), -0.7, 1.0, 0.95, (-0.6, 0))); return s
KZ = 5.25
def a_knock(u, b, t):                    # side view, three knocks
    s = home(lerp((4.6, 1.45, 7.2), (4.0, 1.5, 6.9), u), (0.1, 1.5, 4.75), t, fl=0.9, shake=jolt(t, KS)); J = stick3d(0.12, KZ, math.pi, knockpose(t, KS), t); B(s, J, nh(t)); return stache(s, J) if False else s
def a_run(u, b, t):                      # why does he not run?
    s = home(lerp((5.2, 1.05, 7.7), (5.45, 1.1, 7.3), u), (5.75, 1.25, 4.4), t, fl=0.98); s['glow'] = (3.9, 2.2, 6.4, -1.7); A(s, stick3d(5.95, TZ - 0.75, -0.3, dict(pose('stand', t), **dict(CROUCH_, tilt=0.22 * ez(b / 0.6))), t), henry(t, talk(t), -0.1, 0.5 - 1.0 * ez(b / 0.6), 1.15, (-0.7, 0))); return s
def a_stand(u, b, t):                    # small, in front of the light
    s = home(lerp((0.9, 1.2, 12.6), (0.6, 1.4, 11.0), u), (-0.3, 1.9, 4.0), t, fl=0.84, lamp=1.25); B(s, stick3d(-0.3, 6.6, math.pi, dict(pose('sad', t), tilt=-0.05), t), nh(t)); return s
def gaze(u, b, t, m=0.0, cl=0.0):       # the warm light on his face
    J = stick3d(-0.3, 6.6, 0.0, dict(pose('stand', t), tilt=0.16, lean=0.03), t); s = home(lerp((0.5, 1.72, 9.6 - cl), (0.2, 1.78, 9.0 - cl), u), (-0.3, 1.78, 6.6), t, fl=1.0); s['glow'] = (0.5, 1.9, 8.6, -2.2); B(s, J, nh(t, m, -0.35, -0.9, 0.9, (0.25, 0.1))); return stache(s, J, 1 + 0.05 * m)
def a_light(u, b, t): return gaze(u, b, t)
def a_whis(u, b, t): return gaze(u, b, t, talk(t, 'ig'), 0.45)
def a_away(u, b, t):                     # alone in the middle of a big street
    x = 0.8 + 1.15 * b; s = home(lerp((9.6, 2.2, 13.8), (10.4, 2.6, 14.6), u), (1.8, 1.0, 5.6), t, fl=0.86); B(s, stick3d(x, 7.0, math.pi / 2, dict(walk(1.15 * b, pose('sad', t), 1.0)), t), nh(t)); return s
def a_follow(u, b, t):                   # on tiptoe
    d = 1.7 * b; s = home((7.0 + 1.7 - 0.5 * u, 1.3, 1.2 - d), (7.0, 1.45, -3.4 - d), t, fl=0.86); s['glow'] = (8.2, 2.4, -0.6 - d, -1.0); s['portal'] = (PX, PZ, PR, 1.0)
    A(s, stick3d(7.0, -2.8 - d, math.pi, dict(walk(d, pose('hold', t), 1.7), lean=0.24, aL=(0.9, 0.2, 1.7, 0.1), aR=(0.9, 0.2, 1.7, 0.1)), t), henry(t)); B(s, stick3d(5.6 - 0.35 * d, -7.6 - d, math.pi + 0.35, walk(d, pose('sad', t), 1.7), t), nh(t)); return s
def a_port(u, b, t):                     # and in
    z = -9.6 - 2.6 * b; s = h_town(sc(lerp((1.9, 1.3, -5.2), (1.1, 1.6, -7.4), u), (0.0, 2.3, -14.0), night=0.85, portal=1.0, t=t, fl=0.86), YT); s.update(post=1, win=1.5)
    if z > PZ + 0.1: A(s, stick3d(0.1, z, math.pi, walk(2.6 * b, pose('arms', t), 2.6), t), henry(t))
    return s
def a_side(u, b, t):                     # hundreds of lights
    a = 0.3 - 0.2 * u; return far_side((26 * math.sin(a), 15 - 4 * u, -10 + 25 * math.cos(a)), (0, 0.8, -13.6), t, fl=0.86, fog=FAR)
def a_dark(u, b, t): return far_side(lerp((2.6, 1.6, 0.2), (1.2, 1.5, -4.6), ez(u)), (0.0, 1.9, -13.0), t, gate=1.0, fl=0.86)
def dplate(s): return h_over(s, lambda c: plate(c, s, (0.0, 1.62, DH[1] + 1.8), 'HENRY'))
def a_name(u, b, t):                     # the door comes closer
    return dplate(far_side(lerp((0.7, 1.35, -7.8), (0.15, 1.5, -9.7), ez(u)), (0.0, 1.5, -12.0), t, gate=1.0, night=0.72, fl=0.88))
def a_mine(u, b, t):
    s = far_side(lerp((0.5, 1.65, -6.6), (0.2, 1.75, -7.4), out(b / 0.4)), (0.0, 1.76, -9.6), t, fl=0.98, shake=0.05 * math.exp(-b * 5)); s['glow'] = (0.9, 2.1, -7.2, -1.3); s['portal'] = (9.0, -2.5, 1.6, 1.0); A(s, stick3d(0.0, -9.6, 0.0, pose('shock', t), t), henry(t, talk(t), -0.7, -1.0, 1.33)); return s
def a_two(u, b, t):
    s = dplate(far_side(lerp((1.6, 1.5, -6.2), (0.9, 1.6, -7.6), u), (-0.35, 1.8, -12.6), t, gate=1.0, night=0.72, fl=0.70)); A(s, stick3d(-0.95, -10.3, math.pi - 0.3, dict(pose('stand', t), tilt=0.1), t), henry(t)); k = E.ease_out_back(min(1, max(0.01, (b - 0.1) / 0.25)))
    return h_over(s, lambda c: E.text(c, 'PART 2', 540, 400, 200 * k, "#ffe600", stroke="#000000", sw=26))

g_ = 0.04
SHOTS = [(0.0, a_house, 0)] + [(at(p, n) - g_, f, w) for p, n, f, w in (('somebody knocks', 0, a_door, 0), ('and every night', 0, a_look, 0), ("there's nobody", 0, a_empty, 1), ('the first night', 0, a_wind, 0), ('the second night', 0, a_second, 0), ('so tonight', 0, a_hide, 1), ('eleven', 0, a_clock, 0), ('and somebody walks', 0, a_walk, 0),
         ('brown hat', 0, a_hat, 0), ('green sweater', 0, a_swe, 0), ('giant mustache', 0, a_sta, 0), ("it's not henry", 0, a_him, 0), ('the guy who', 0, a_guy, 1), ('and he knocks', 0, a_knock, 1), ('but then', 0, a_run, 1), ('he just stands', 0, a_stand, 0), ('looking at the', 0, a_light, 0), ('and he whispers', 0, a_whis, 0), ('and he walks', 0, a_away, 0),
         ('so i follow', 0, a_follow, 1), ('through the', 0, a_port, 0), ('and on the other', 0, a_side, 0), ('one dark', 0, a_dark, 0), ('and the name', 0, a_name, 0), ("it's mine", 0, a_mine, 0), ('part two', 0, a_two, 0))]
S = {f.__name__: a for a, f, _ in SHOTS}
# sound cues for the mix (tools/knock_mix.py): (name, second, gain)
CUES = [('knock', K0[0], 1.0), ('knock', KS[0], 1.0), ('wind', S['a_wind'], 0.8), ('leaves', S['a_hide'], 0.7), ('boom', T12, 0.8), ('steps', S['a_walk'], 0.8), ('hit', S['a_him'], 0.9), ('steps', S['a_away'], 0.55), ('portal', S['a_port'] - 0.2, 0.9), ('boom', S['a_dark'], 0.6), ('riser', S['a_name'] - 0.2, 0.6), ('hit', S['a_mine'], 1.0)]
MOOD = [(0.0, 'dark'), (S['a_stand'], 'warm'), (S['a_follow'], 'dark')]
hud.steps = [(0.0, None)]
STORY = story(SHOTS, [], 'town3d_knock_p1', lambda x: 1, gain=0.0)
if __name__ == '__main__': Z_ = [s[0] for s in SHOTS[1:]] + [END]; print(','.join(str(int(30 * (a + (z - a) * 0.6))) for (a, _, _), z in zip(SHOTS, Z_)))
