# "Not Henry" (YouTube town, 2026-12-26): four new neighbors moved in (285 -> 289, real), but Henry counts five. Number five has a giant mustache,
# asks which houses are empty, the wind takes the mustache: Instagram Henry in disguise. He runs into the portal and drops a map with a red X on
# every empty lot. Last line: Henry counts again and there is still one too many (who that is stays open; nothing came out of the portal).
# Run: STICKY_STATE=../state/town3d.json SSAA=2 FPS=60 python town3d.py town3d_story_2026_12_26 out.mp4 [frame list]
import os
os.environ['NARRATION'] = 'story_2026-12-26'
from rivalry_hook import *
assert (YT, IG) == (289, 189), 'the narration says 289 to 189'
DIS = L((1.0, 0.74, 0.54), (0.16, 0.44, 0.3), (0.32, 0.24, 0.17), (0.2, 0.1, 0.05), WHITE)
def disguise(t, mouth=0.0, smile=0.6, brow=0.0, eye=1.0, look=(0, 0)): return dict(cols=DIS, badge=0, hair=1, ex=(mouth, smile, brow, eye * blink(t, 1)), look=look)
IG_LINES += [(at('not henry') - 0.05, at('okay') - 0.05), (at('so which') - 0.05, at("and i'm like") - 0.05)]
def stache(s, J, k=1.0, off=(0, 0, 0), rot=0.0, col=(0.2, 0.1, 0.05), dk=1.0):     # a giant handlebar mustache, glued to the 3D head
    def f(c):
        up = J[0] - J[1]; up = up / np.linalg.norm(up); F = J[13]; sd = np.cross(up, F); sd = sd / np.linalg.norm(sd); up = np.cross(F, sd); m = float(np.linalg.norm(J[1] - J[2])) / 0.74
        def P(x, y):
            x, y = x * math.cos(rot) - y * math.sin(rot), x * math.sin(rot) + y * math.cos(rot); X, Y = 1.15 * k * x, 1.15 * k * y - 0.085
            z = 0.345 * math.sqrt(max(0.05, 1 - (X / 0.36) ** 2 - (Y / 0.4) ** 2)) + 0.012; q = project(s, tuple(J[0] + m * (sd * X + up * Y + F * z) + np.array(off, float))); return q[:2] if q else (0, 0)
        for g in (1, -1):
            top = [(0.0, 0.02), (0.07, 0.055), (0.16, 0.035), (0.235, -0.015), (0.285, 0.025), (0.275, 0.085)]; bot = [(0.305, 0.075), (0.325, 0.01), (0.255, -0.075), (0.14, -0.065), (0.05, -0.04), (0.0, -0.045)]
            pts = [P(g * x, y) for x, y in top + bot]; n = len(pts); mid = lambda i: tuple((pts[i % n][j] + pts[(i + 1) % n][j]) / 2 for j in (0, 1)); c.move_to(*mid(0))
            for i in range(1, n + 1):
                a, q, b = mid(i - 1), pts[i % n], mid(i); c.curve_to(*[a[j] + (q[j] - a[j]) * 2 / 3 for j in (0, 1)], *[b[j] + (q[j] - b[j]) * 2 / 3 for j in (0, 1)], *b)
            c.close_path(); E.src(c, tuple(v * dk for v in col)); c.fill_preserve(); E.src(c, (0.03, 0.015, 0.01)); c.set_line_width(4); c.stroke()
    return h_over(s, f)
def num(c, s, x, z, n, b, y=2.75, col="#ffffff"):
    q = project(s, (x, y, z))
    if b > 0 and q: E.text(c, str(n), q[0], q[1], 210 * E.ease_out_back(min(1, b / 0.2)) * min(1.5, 3.4 / q[2]), col, stroke="#000000", sw=20)
LX, LZ = (4.4, 5.7, 7.0, 8.3, 9.6), -9.0
_c = at("and i'm counting"); CT = [next(x for (x, _, _), w in zip(WORDS, TEXT) if x > _c and w == n) for n in ('one', 'two', 'three', 'four', 'five')]     # the spoken counting
def line(s, t, n=4, sm=0.8):
    for i in range(n): C(s, stick3d(LX[i], LZ, 0.05 * math.sin(i * 2), pose('stand' if i % 2 else 'wave', t + i * 0.4), t + i * 0.4, s=(1.0, 0.95, 1.04, 0.97)[i]), folk(i, t, 0, sm))
NEW = RES_LOTS[-4:]

def y_four(u, b, t):                     # four new houses spring up (the lots around them step aside, so all four are seen)
    xs, zs = [p[0] for p in NEW], [p[1] for p in NEW]; cx, cz, w = (min(xs) + max(xs)) / 2, (min(zs) + max(zs)) / 2, max(xs) - min(xs); pop = {p: grow(b, 0.25 + 0.28 * i, 0.7) for i, p in enumerate(NEW)}
    pop.update({p: 0.0 for p in RES_LOTS if p not in NEW and max(zs) < p[1] < max(zs) + 12 and abs(p[0] - cx) < w / 2 + 5}); d = 13 + 1.1 * w
    return sc((cx + 2.0 - 1.5 * u, d * 0.62 - 0.8 * u, cz + d - 1.2 * u), (cx, 0.9, cz), t=t, fl=1.0, pop=pop)
def y_line(u, b, t):                     # he counts them
    s = sc(lerp((7.3, 2.3, 2.6), (7.0, 2.0, 1.6), u), (7.0, 1.35, -9.0), t=t, fl=0.92); line(s, t); J = stick3d(LX[4], LZ, 0, pose('stand', t), t); B(s, J, disguise(t)); stache(s, J)
    return s
def y_count(u, b, t):                    # along the line, one face after the other
    x = LX[0]
    for i in range(1, 4): x += (LX[i] - LX[i - 1]) * ez((t - CT[i] + 0.16) / 0.26)
    s = sc((x + 0.15, 1.65, -5.75 - 0.15 * u), (x, 1.85, LZ), t=t, fl=0.95); line(s, t)
    def f(c): [num(c, s, LX[i], LZ, i + 1, t - CT[i]) for i in range(4)]
    return h_over(s, f)
def y_five(u, b, t):                     # number five
    s = sc(lerp((9.2, 1.6, -5.9), (9.5, 1.72, -6.75), out(b / 0.9)), (9.6, 1.82, LZ), t=t, fl=0.97); J = stick3d(LX[4], LZ, 0, pose('hips', t), t); B(s, J, disguise(t, 0, 0.9, 0.3 * math.sin(t * 5), 1.1, (0.5 * math.sin(t * 3), 0))); C(s, stick3d(LX[3], LZ, 0, pose('stand', t), t), folk(3, t, 0, 0.2)); stache(s, J, 1 + 0.03 * math.sin(t * 11))
    return h_over(s, lambda c: num(c, s, LX[4], LZ, '5?', b, 2.62, "#ffe14d"))
def y_hey(u, b, t):
    s = sc(lerp((7.7, 1.6, -5.2), (7.2, 1.72, -5.8), u), (7.0, 1.74, -8.0), t=t, fl=1.0); A(s, stick3d(7.0, -8.0, 0.1, pose('talk', t), t), henry(t, talk(t), 0.2, 0.5, 0.9, (0.4, 0))); return s
def y_not(u, b, t):                      # "Not Henry."
    s = sc(lerp((6.4, 1.35, -5.3), (6.9, 1.66, -5.95), out(u)), (7.0, 1.76, -8.0), t=t, fl=1.0); J = stick3d(7.0, -8.0, 0.0, pose('hips', t), t); tk = talk(t, 'ig'); B(s, J, disguise(t, tk, 0.8, 0.6, 0.85, (0.7 * math.sin(t * 4), 0))); stache(s, J, 1 + 0.07 * tk); k = (t - at('not henry')) / 0.25
    return h_over(s, lambda c: h_tag(c, 540, 260, 'NOT HENRY', '#1f7a4d', 70, E.ease_out_back(min(1, max(0.01, k)))) if k > 0 else None)
def y_okay(u, b, t):
    s = sc(lerp((6.6, 1.72, -5.5), (6.95, 1.76, -6.1), u), (7.0, 1.78, -8.0), t=t, fl=1.02); A(s, stick3d(7.0, -8.0, 0.0, mix(pose('stand', t), pose('shrug', t), ez((t - at('weird name')) / 0.25)), t), henry(t, talk(t), -0.1, 0.7 - 1.2 * ez((t - at('weird name')) / 0.2), 0.8, (0.6, 0))); return s
def y_nice(u, b, t):                     # he waves at everybody
    x = 5.6 + 0.9 * b; s = sc((x + 1.6 - 0.7 * u, 1.5, -4.0), (x + 0.2, 1.55, -8.6), t=t, fl=0.92); J = stick3d(x, -8.0, 0.6 * math.sin(t * 2.2), walk(0.9 * b, pose('cheer', t), 0.9), t); B(s, J, disguise(t, 0.6, 1.0, -0.2, 1.1))
    for i, q in enumerate((4.3, 6.4, 8.4, 10.2)): C(s, stick3d(q, -10.6, 0.0, pose('wave', t + 0.3 * i), t), folk(i, t, 0.5, 1.0))
    return stache(s, J)
def y_ask(u, b, t):                      # arm in arm, very innocent
    s = sc(lerp((7.7, 1.5, -3.9), (7.2, 1.6, -4.5), u), (7.05, 1.6, -8.2), night=0.12, t=t, fl=0.95); tk = talk(t, 'ig'); J = stick3d(6.42, -8.2, 0.55, dict(pose('talk', t), tilt=0.12), t); B(s, J, disguise(t, tk, 0.6, 0.8, 0.8, (0.8, 0))); A(s, stick3d(7.65, -8.2, -0.35, pose('stand', t), t), henry(t, talk(t), 0.6, -0.3, 1.0, (-0.8, 0))); return stache(s, J, 1 + 0.07 * tk)
def y_empty(u, b, t):                    # closer: shifty eyes
    s = sc(lerp((6.6, 1.5, -5.9), (6.9, 1.7, -6.5), u), (7.0, 1.84, -8.0), night=0.3, t=t, fl=1.02); tk = talk(t, 'ig'); J = stick3d(7.0, -8.0, 0.0, dict(pose('fists', t), lean=0.03), t); B(s, J, disguise(t, tk, 1.0, 1.0, 0.75, (0.9 * math.sin(t * 5), 0))); return stache(s, J, 1 + 0.07 * tk)
def y_why(u, b, t):
    s = sc(lerp((7.3, 1.7, -5.7), (7.1, 1.76, -6.2), u), (7.0, 1.78, -8.0), night=0.3, t=t, fl=1.02); A(s, stick3d(7.0, -8.0, 0.0, pose('stand', t), t), henry(t, talk(t), -0.3, 0.9 * math.sin(b * 6), 0.9, (-0.6, 0))); return s
def wind(s, t, k=1.0):
    def f(c):
        for i in range(16):
            v = (t * (1.1 + 0.05 * (i % 5)) + i * 0.137) % 1; y = 180 + (i * 397) % 1500 + 50 * math.sin(v * 7 + i); x = -200 + 1500 * v; E.line(c, [(x, y), (x + 210, y + 10 * math.sin(i))], (1, 1, 1, 0.5 * k), 6)
            if i % 3 == 0: c.save(); c.translate(x + 60, y + 70); c.rotate(t * 9 + i); c.scale(1, 0.5); E.circle(c, 0, 0, 20, (0.85, 0.5, 0.1, k)); c.restore()
    return h_over(s, f)
T_OFF = at('falls off') - 0.08
def y_wind(u, b, t):                     # the mustache flaps... and it is gone
    s = sc(lerp((7.5, 1.6, -5.6), (7.1, 1.74, -6.3), out(u)), (7.0, 1.82, -8.0), night=0.3, t=t, fl=1.0, shake=0.012); g = max(0.0, t - T_OFF); p = ez(g / 0.3)
    J = stick3d(7.0, -8.0, 0.0, mix(dict(pose('stand', t), lean=0.1), pose('shock', t), p), t); B(s, J, disguise(t, 0.35 * p, 0.6 - 1.3 * p, -0.8 * p, 0.95 + 0.35 * p, (0.7 * p, 0)))
    wind(s, t); return stache(s, J, 1 + 0.06 * math.sin(t * 40), (1.1 * g + 1.0 * g * g, 0.55 * g - 0.5 * g * g, 0.5 * g), 0.12 * math.sin(t * 34) + 5.5 * g)
def y_him(u, b, t):                      # it's HIM
    s = sc(lerp((6.5, 1.5, -5.0), (6.95, 1.7, -5.75), out(b / 0.3)), (7.0, 1.76, -8.0), night=0.3, t=t, fl=1.0, shake=0.07 * math.exp(-b * 5)); B(s, stick3d(7.0, -8.0, 0.0, pose('shrug', t), t), insta(t, 0.3, 0.9, -0.7, 1.2)); return h_over(s, lambda c: h_tag(c, 540, 260, 'HENRY FROM INSTAGRAM', IGC, 46, E.ease_out_back(min(1, max(0.01, b / 0.22)))))
def y_run(u, b, t):                      # straight back into the portal, the map flutters behind him
    z = -7.6 - 5.2 * b; s = sc(lerp((-1.9, 1.3, -4.0), (-1.1, 1.7, -6.0), u), (0.1, 2.0, -14.0), night=0.55, portal=1.0, eyes=0.25, t=t, fl=0.92)
    if z > PZ - 0.7: B(s, stick3d(0.35, z, math.pi, walk(5.2 * b, pose('stand', t), 5.0), t), insta(t))
    v = b - 0.45
    def f(c):
        q = project(s, (0.6 + 0.3 * math.sin(b * 7), max(0.05, 1.5 - 1.1 * max(0, v)), -9.6))
        if v > 0 and q: w = 1500 / q[2] * 0.12; c.save(); c.translate(q[0], q[1]); c.rotate(math.sin(b * 6)); E.rrect(c, -w, -0.7 * w, 2 * w, 1.4 * w, 5); E.src(c, "#f1e7cd"); c.fill(); E.text(c, "x", 0, 0, w, "#c0140c"); c.restore()
    return h_over(s, f)
def y_map(u, b, t):                      # Henry holds it up
    s = sc(lerp((7.5, 1.6, -5.0), (7.1, 1.7, -5.6), u), (7.0, 1.7, -8.0), night=0.4, t=t, fl=1.0); J = stick3d(7.0, -8.0, 0.0, dict(pose('hold', t), aL=(1.15, 0.12, 1.45, 0.05)), t); A(s, J, henry(t, talk(t), -0.3, -0.8, 1.25, (0, -0.8)))
    def f(c):
        a, d = project(s, tuple(J[8])), project(s, tuple(J[5])); x0, x1 = sorted((a[0], d[0])); y = (a[1] + d[1]) / 2; w = max(170, x1 - x0 + 60); xm = (x0 + x1) / 2; E.rrect(c, xm - w / 2, y - 60, w, 200, 8); E.src(c, "#d9cba6"); c.fill_preserve(); E.src(c, (0.2, 0.14, 0.08)); c.set_line_width(4); c.stroke()
    return h_over(s, f)
T_X = at('with a red') - 0.05
def y_plan(u, b, t):                     # the real map: every house, and a red X on every free lot
    s = sc(lerp((7.5, 1.6, -5.0), (7.1, 1.7, -5.6), u), (7.0, 1.7, -8.0), night=0.75, t=t, fl=1.0); z = 1 + 0.12 * u
    def f(c):
        c.save(); c.translate(540, 860 + 900 * (1 - out(b / 0.25))); c.rotate(-0.05 + 0.03 * u); c.scale(z, z); E.rrect(c, -488, -390, 1000, 800, 16); E.src(c, (0, 0, 0, 0.4)); c.fill(); E.rrect(c, -500, -400, 1000, 800, 16); E.src(c, "#f1e7cd"); c.fill(); E.text(c, "HENRY'S TOWN", 0, -325, 70, "#3a2a18")
        kx, kz = 3.75, 7.4; M = lambda x, y: (x * kx, (y + 7) * kz + 45)
        for x, y in H_ALL[:YT]: p = M(x, y); E.rrect(c, p[0] - 8, p[1] - 12, 16, 24, 3); E.src(c, (0.36, 0.42, 0.55)); c.fill()
        for (x, y), col in (((14, 0), (0.25, 0.6, 0.3)), ((-14, -14), (0.8, 0.55, 0.2)), ((14, -14), (0.85, 0.7, 0.15))): p = M(x, y); E.rrect(c, p[0] - 22, p[1] - 36, 44, 72, 6); E.src(c, col); c.fill()
        for i, (x, y) in enumerate(sorted(H_ALL[YT:], key=lambda q: (abs(q[0]), q[1])) + [SPOT]):
            if t > T_X + 0.012 * i: p = M(x, y); r = 13 if (x, y) != SPOT else 26; E.line(c, [(p[0] - r, p[1] - r), (p[0] + r, p[1] + r)], (0.82, 0.05, 0.05), 6 if r < 20 else 10); E.line(c, [(p[0] + r, p[1] - r), (p[0] - r, p[1] + r)], (0.82, 0.05, 0.05), 6 if r < 20 else 10)
        c.restore()
    return h_over(s, f)
T_B = at("and i'll build")
def ground_x(s, a=1.0):
    def f(c):
        for g in (1, -1):
            q = [project(s, (SPOT[0] + u_ * 1.0 + v * 0.2 * g, 0.06, SPOT[1] + g * u_ * 1.0 - v * 0.2)) for u_, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            if all(q): c.move_to(*q[0][:2]); [c.line_to(*p[:2]) for p in q[1:]]; c.close_path(); E.src(c, (0.85, 0.04, 0.04, a)); c.fill()
    return h_over(s, f) if a > 0.01 else s
def y_sub(u, b, t):                      # the X on the ground, he stands next to it
    s = sc(lerp((8.6, 2.6, -3.9), (8.0, 2.4, -4.6), u), lerp((5.2, 1.2, -9.0), (5.0, 1.25, -9.0), u), t=t, fl=0.84); g = grow(t, T_B + 0.55); s['houses'] = s['houses'] + ([(SPOT[0], SPOT[1], 0.95 * g, 5)] if g > 0 else [])
    A(s, stick3d(6.8, -8.2, 0.4, mix(pose('talk', t), pose('present', t), ez((t - T_B) / 0.3)), t), henry(t, talk(t), 0.7, 0.0, 1.08)); s['labels'] = [sign((SPOT[0], 3.8, SPOT[1]), 'YOUR NAME', '#27ae60', (g - 0.6) * 4, 1.5)]; return ground_x(s, 1 - 5 * g)
def y_again(u, b, t):                    # evening, he counts on his fingers
    s = sc(lerp((6.4, 1.65, -5.3), (6.8, 1.75, -6.0), u), (7.0, 1.76, -8.0), night=0.8, t=t, fl=1.02); A(s, stick3d(7.0, -8.0, 0.0, mix(pose('point', t), pose('stand', t), ez((b - 1.0) / 0.3)), t), henry(t, talk(t), -0.5, -0.8, 1.25, (0.7 * math.sin(t * 5), 0))); return s
def y_many(u, b, t):                     # past the four neighbors... to a fifth one in the dark
    k = ez(b / 1.0); x = 6.0 + 3.6 * k; s = sc((x + 0.2, 1.7, -4.6 - 1.4 * out(u)), (x, 1.75, LZ), night=0.92, t=t, fl=0.95, shake=0.01); line(s, t, 4, 0.1); J = stick3d(LX[4], LZ - 0.2, 0, pose('stand', t), t, s=1.08); B(s, J, disguise(t, 0, 0, 0, 1.1), dark=1.0); s['glow'] = (LX[4], 0.5, LZ + 0.9, 0.35 * k); return stache(s, J, 1.0, col=(0.34, 0.2, 0.12))

g_ = 0.04
SHOTS = hook_shots() + [(at('so yesterday') - g_, y_four, 1), (at("and i'm counting") - g_, y_line, 1), (CT[0] - 0.12, y_count, 1), (CT[4] - 0.1, y_five, 0), (at("so i'm like") - g_, y_hey, 1), (at('and he goes') - g_, y_not, 0), (at('okay') - g_, y_okay, 0), (at("but he's so") - g_, y_nice, 1),
         (at('and then he asks') - g_, y_ask, 1), (at('so which') - g_, y_empty, 0), (at("and i'm like") - g_, y_why, 0), (at('and the wind') - g_, y_wind, 0), (at("it's him") - g_, y_him, 0), (at('and he runs') - g_, y_run, 1), (at('but he dropped') - g_, y_map, 1), (at("it's my whole") - g_, y_plan, 0),
         (at('so subscribe') - g_, y_sub, 1), (at('because i just') - g_, y_again, 1), (at("and there's still") - g_, y_many, 0)]
S = {f.__name__: a for a, f, _ in SHOTS}
FX = hook_fx() + [("pop", S['y_four'] + 0.3 + 0.28 * i, 0.5) for i in range(4)] + [("ding", CT[i], 0.35) for i in range(4)] + [("boing", CT[4], 0.6), ("ding", at('not henry'), 0.4), ("boing", at('weird name'), 0.3), ("riser", S['y_empty'] - 0.1, 0.35), ("whoosh", S['y_wind'], 0.7), ("whoosh", S['y_wind'] + 0.8, 0.6), ("pop", T_OFF, 0.7),
      ("boom", S['y_him'], 1.0), ("whoosh", S['y_run'] + 0.9, 0.8), ("boom", T_X, 0.6), ("tick", T_X + 0.1, 0.6), ("pop", T_B + 0.6, 0.6), ("ding", T_B + 1.0, 0.5), ("heartbeat", S['y_again'], 0.7), ("riser", S['y_again'] + 0.6, 0.5), ("boom", at('one too many'), 1.0)]
hud.steps = [(0.0, None)]
STORY = story(SHOTS, FX, 'town3d_story_2026_12_26', lambda x: 1 if x < at('so he snuck') or S['y_four'] <= x < S['y_empty'] or S['y_sub'] <= x < S['y_again'] else 2)
if __name__ == '__main__': print(','.join(str(int(30 * (a + (z - a) * k))) for (a, _, _), z in zip(SHOTS, [s[0] for s in SHOTS[1:]] + [END]) for k in (0.3, 0.85)), END, CT)
