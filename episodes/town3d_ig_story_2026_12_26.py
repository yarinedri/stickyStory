# "Count this" (Instagram town, 2026-12-26): the guy in the hood counts the houses every night, so Henry builds ten fake ones out of cardboard.
# They look amazing... from the front. The stranger pushes one with a finger, all of them fall, and he leaves a note: "Nice try. 61 to go."
# Stands alone (chapter 1, the hood, was not published yet). Who he is stays a secret until 250: never hint it.
# Run: STICKY_STATE=../state/town3d_ig.json SSAA=2 FPS=60 python town3d.py town3d_ig_story_2026_12_26 out.mp4 [frame list]
import os
os.environ['NARRATION'] = 'ig_story_2026-12-26'
from ig_hook import *
assert (IG, YT) == (189, 289), 'the narration says 189 to 289'
N, X0, DX_, CZ = 10, -3.4, 1.85, -12.6     # the cardboard row: x of the first one, step, z
CX = [X0 + DX_ * i for i in range(N)]
def shade(col, k): return tuple(v * k for v in col[:3])
def card(c, s, x, z, g, a, lit, i):       # one cardboard front: g = grown 0..1, a = fall angle (0 stands, pi/2 lies on its back)
    if g <= 0.02: return
    def P(u, v, d=0.0): q = project(s, (x + u * g, v * g * math.cos(a) + d * math.sin(a) + 0.02, z - v * g * math.sin(a) + d * math.cos(a))); return q[:2] if q else None
    def poly(pts, col, line=0):
        q = [P(*p) for p in pts]
        if any(p is None for p in q): return
        c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.close_path(); E.src(c, shade(col, lit)); c.fill_preserve()
        if line: E.src(c, shade((0.16, 0.09, 0.04), lit)); c.set_line_width(line)
        else: c.set_line_width(1)
        c.stroke()
    q0 = project(s, (x, 1.0, z)); 
    if not q0: return
    lw = max(1.5, 26 / q0[2]); cam = s['cam']; front = (cam[2] - z) * math.cos(a) + (cam[1]) * math.sin(a) > 0
    body_ = [(-0.8, 0), (0.8, 0), (0.8, 1.45), (0.98, 1.4), (0.0, 2.45), (-0.98, 1.4), (-0.8, 1.45)]
    if front:
        poly(body_, (0.76, 0.56, 0.34), lw); poly([(-0.98, 1.4), (0.98, 1.4), (0, 2.45)], ((0.85, 0.3, 0.28), (0.3, 0.45, 0.85), (0.9, 0.55, 0.15))[i % 3], lw); poly([(-0.2, 0), (0.2, 0), (0.2, 0.8), (-0.2, 0.8)], (0.45, 0.24, 0.1), lw)
        for sx in (-1, 1): poly([(sx * 0.52 - 0.18, 0.75), (sx * 0.52 + 0.18, 0.75), (sx * 0.52 + 0.18, 1.12), (sx * 0.52 - 0.18, 1.12)], (0.65, 0.85, 1.0), lw)
    else:                                  # the back: bare cardboard, tape and a stick
        poly(body_, (0.66, 0.47, 0.27), lw); poly([(-0.6, 1.0), (0.6, 1.12), (0.6, 1.24), (-0.6, 1.12)], (0.86, 0.8, 0.62))
        if a < 0.1:
            t0, t1, f = P(0, 1.5), P(0.0, 0.0, -1.0), None
            if t0 and t1: E.line(c, [t0, t1], shade((0.4, 0.24, 0.1), lit), lw * 3.5)
def cards(s, g=lambda i: 1.0, a=lambda i: 0.0, keep=None):     # the whole row, far ones first; keep = figure that stands in FRONT of the cardboard ('A' / 'B')
    lit = 1.0 - 0.72 * s['night']
    def f(c):
        m = None
        if keep: m = mask(s); q = c.get_target(); q.flush(); px = np.ndarray((E.H, q.get_stride() // 4, 4), np.uint8, buffer=q.get_data()); was = px[m].copy()
        for i in sorted(range(N), key=lambda i: -math.hypot(CX[i] - s['cam'][0], CZ - s['cam'][2])): card(c, s, CX[i], CZ, max(0.0, g(i)), a(i), lit, i)
        if m is not None: q = c.get_target(); q.flush(); px[m] = was; q.mark_dirty()
    return over(s, f)
def mask(s):                             # the pixels of the figures: the same shot in daylight with them painted magenta
    q = lambda x: dict(cols=[(1.0, 0.0, 1.0)] * 5, hair=0, badge=0, ex=(0, 0, 0, 0)); m = dict(s, night=0.0, glow=(0, 0, 0, 0), bdark=0.0, cast=[q(0) for _ in range(8)]); m.pop('overlay', None)
    a = T.gl().render(m, 0.0)[:, :, :3].astype(np.int16); k = (np.minimum(a[:, :, 0], a[:, :, 2]) - a[:, :, 1]) > 45
    for ax in (0, 1):
        for d in (1, 2, 3): k = k | np.roll(k, d, ax) | np.roll(k, -d, ax)
    o = np.zeros((E.H, E.W), bool); o[:, :k.shape[1]] = k; return o
def fall(t, t0, i, step=0.13): v = max(0.0, t - t0 - step * i) / 0.5; return min(math.pi / 2, math.pi / 2 * v * v) - (0.12 * math.exp(-6 * (v - 1)) * abs(math.sin(9 * (v - 1))) if v > 1 else 0)
def nums(s, pts, t0, step, first=1, y=3.0, col="#ff4a3a", sz=170):
    def f(c):
        for i, (x, z) in enumerate(pts):
            b = hud.t - t0 - step * i; q = project(s, (x, y, z))
            if b > 0 and q: E.text(c, str(first + i), q[0], q[1], sz * E.ease_out_back(min(1, b / 0.18)) * min(1.4, 6 / q[2]), col, stroke="#000000", sw=16)
    return over(s, f)
HXZ = (5.2, -9.6)                        # where he stands and counts
T_P, T_ALL, T_NOTE = at('he pushes it'), at('and they all'), at('nice try')

def j_worse(u, b, t):
    s = town(sc(lerp((6.5, 1.65, -5.2), (6.85, 1.74, -5.9), u), (7.0, 1.76, -8.0), night=0.75 * ez(b / 0.9), t=t, fl=1.0)); B(s, stick3d(7.0, -8.0, 0.0, pose('stand', t), t), me(t, None, -0.5, -0.8, 1.2, (0.7 * math.sin(t * 3), 0))); return s
def j_guy(u, b, t):                      # every night
    s = town(sc(lerp((5.0, 0.6, -5.4), (6.0, 0.9, -6.4), u), (7.0, 1.85, -10.5), night=0.92, t=t, fl=0.95)); B(s, stick3d(7.0, -10.5, -0.1, pose('stand', t), t, s=1.15), hooded(0.9)); s['glow'] = (7.0, 0.4, -9.3, 0.5); return s
def j_mine(u, b, t):                     # over his shoulder: number after number on the real houses
    s = town(sc(lerp((0.1, 3.5, 12.8), (-0.2, 3.1, 11.8), u), (0.0, 2.2, 1.0), night=0.86, t=t, fl=0.9)); B(s, stick3d(0.4, 7.7, math.pi + 0.15, pose('point', t), t, s=1.15), hooded()); s['glow'] = (0.4, 0.5, 6.9, 0.45); return nums(s, [(-2.2, 2.5), (2.3, 2.5), (0.0, -2.5)], t - b + 0.1, 0.22, IG - 2, 4.3, "#ffffff", 150)
def j_fine(u, b, t):
    k = ez((t - at('fine')) / 0.2); s = town(sc(lerp((7.5, 1.6, -5.2), (7.1, 1.72, -5.9), u), (7.0, 1.76, -8.0), night=0.1, t=t, fl=1.0)); B(s, stick3d(7.0, -8.0, 0.0, mix(pose('talk', t), pose('hips', t), k), t), me(t, None, 0.4, 0.9 * k, 0.85)); return s
def j_this(u, b, t):                     # "count this": leaning into the camera
    s = town(sc(lerp((7.0, 1.7, -5.7), (7.0, 1.82, -6.6), out(u)), (7.0, 1.86, -8.0), night=0.1, t=t, fl=1.0)); B(s, stick3d(7.0, -8.0, 0.0, dict(pose('fists', t), lean=0.12), t), me(t, None, 1.0, 1.0, 0.8)); return s
def j_build(u, b, t):                    # pop, pop, pop
    t0 = at('ten more') - 0.05; s = town(sc(lerp((0.5, 1.9, -4.7), (6.2, 2.1, -4.3), ez(u)), lerp((-0.8, 1.2, -12.6), (6.4, 1.2, -12.6), ez(u)), night=0.0, t=t, fl=0.8)); B(s, stick3d(lerp((0.0,), (6.9,), ez(u))[0], -8.6, 0.25 * math.sin(t * 5), walk(6.9 * ez(u), pose('cheer', t), 3.0), t), me(t, None, 1.0, 0.3, 1.1)); return cards(s, lambda i: grow(t, t0 + 0.13 * i, 0.5), keep='B')
def j_day(u, b, t):                      # so proud
    s = town(sc(lerp((3.2, 1.3, -5.6), (3.8, 1.5, -6.2), u), (3.7, 1.55, -9.0), t=t, fl=0.9)); B(s, stick3d(3.7, -9.0, 0.0, pose('hips', t), t), me(t, None, 1.0, -0.2, 0.9 if b < 0.6 else 0.25)); return cards(s, keep='B')
def j_amaz(u, b, t):                     # beautiful... from the front
    s = town(sc((1.6 + 5.5 * u, 1.5, -5.6), (2.4 + 5.0 * u, 1.35, -12.6), t=t, fl=0.85)); return cards(s)
def j_front(u, b, t):                    # and from behind
    k = ez(b / 0.55); s = town(sc(lerp((10.5, 1.7, -8.5), (13.6, 2.3, -18.4), k), lerp((7.0, 1.3, -12.6), (8.0, 1.1, -12.6), k), t=t, fl=0.82)); return cards(s)
def j_dark(u, b, t):                     # night: he walks in
    x = 9.5 - 1.7 * b; s = town(sc(lerp((3.8, 1.0, -4.6), (4.4, 1.2, -5.2), u), (x - 0.8, 1.6, -10.2), night=0.88, t=t, fl=0.85)); B(s, stick3d(x, -9.8, -math.pi / 2 + 0.5, walk(1.7 * b, pose('stand', t), 1.7), t, s=1.1), hooded(0.9)); s['glow'] = (x - 0.4, 0.4, -9.0, 0.5); return cards(s, lambda i: float(i < 4))
def j_count(u, b, t):                    # 1, 2, 3... on cardboard
    s = town(sc(lerp((0.0, 1.8, -6.0), (4.4, 1.8, -6.0), u), lerp((-0.2, 1.75, -12.6), (4.8, 1.75, -12.6), u), night=0.75, t=t, fl=0.85)); cards(s); return nums(s, [(x, CZ) for x in CX], t - b + 0.1, 0.2, IG + 1, 2.75)
def j_hide(u, b, t):                     # behind the cardboard, shaking with laughter
    w = 0.03 * math.sin(t * 34) * (1 if b > 0.5 else 0.3); s = town(sc(lerp((3.0, 1.2, -17.6), (3.3, 1.25, -17.0), u), (3.3, 1.3, -14.6), night=0.72, t=t, fl=1.0)); p = dict(pose('cover', t), bob=-0.42 + w, lean=0.05, aL=(0.75, 0.05, 2.75, -0.35), aR=(0.75, 0.05, 2.75, -0.35), lL=(1.0, 0.15, -0.75, 0.1), lR=(1.0, 0.15, -0.75, 0.1), tilt=0.12)
    B(s, stick3d(3.3, -14.6, math.pi, p, t), me(t, 0.25 * talk(t), 1.0, -0.6, 0.55 + 0.5 * (math.sin(t * 3) > 0), (0.8, 0))); return cards(s, keep='B')
def j_stops(u, b, t):                    # the eyes: he stops
    s = town(sc(lerp((6.0, 1.8, -6.2), (5.5, 1.95, -6.9), out(u)), (HXZ[0], 2.12, HXZ[1]), night=0.93, t=t, fl=1.05)); B(s, stick3d(HXZ[0], HXZ[1], 0.0, dict(pose('stand', t), tilt=0.28 * ez((b - 0.15) / 0.3)), t, s=1.15), hooded(0.9 - 0.4 * ez((b - 0.15) / 0.2))); s['glow'] = (HXZ[0], 0.8, HXZ[1] + 1.2, 0.5); return s
def j_walks(u, b, t):                    # up to the first one, seen from the side
    z = -9.3 - 1.75 * min(1.0, u * 1.1); s = town(sc(lerp((-9.2, 1.3, -10.3), (-8.4, 1.4, -10.7), u), (-3.4, 1.35, -11.2), night=0.82, t=t, fl=0.95)); B(s, stick3d(X0, z, math.pi, walk(1.75 * u * 1.1 if u < 0.91 else 0.0, pose('stand', t), 1.2), t, s=1.1), hooded(0.9)); s['glow'] = (X0 - 0.6, 0.4, z, 0.45); return cards(s)
def j_finger(u, b, t):                   # one finger
    k = ez((t - at('and with one')) / 0.55); p2 = ez((t - T_P + 0.05) / 0.2); J = stick3d(X0, -11.35 - 0.12 * p2, math.pi + 0.12, mix(pose('stand', t), dict(pose('stand', t), aL=(1.45, 0.25, 1.5, 0.1), aR=(0.1, 0.1, 0.2, 0.1)), k), t, s=1.1)
    s = town(sc(lerp((-7.2, 1.6, -11.0), (-6.7, 1.6, -11.3), u), (-3.4, 1.5, -11.8), night=0.75, t=t, fl=0.95)); B(s, J, hooded(0.9)); s['glow'] = (X0 - 0.7, 0.4, -11.0, 0.45); return cards(s, a=lambda i: fall(t, T_P + 0.12, i))
def j_all(u, b, t):                      # and they all go down
    s = town(sc(lerp((-1.5, 3.4, -4.8), (6.0, 3.8, -4.6), u), lerp((0.0, 0.8, -12.8), (6.6, 0.8, -12.8), u), night=0.7, t=t, fl=0.8, shake=0.02)); return cards(s, a=lambda i: fall(t, T_ALL - 0.35, i, 0.11))
def j_every(u, b, t):                    # his face
    s = town(sc(lerp((6.6, 1.6, -5.4), (6.95, 1.74, -6.0), out(b / 0.5)), (7.0, 1.76, -8.0), night=0.7, t=t, fl=1.0)); B(s, stick3d(7.0, -8.0, 0.0, pose('shock', t), t), me(t, None, -0.8, -1.0, 1.33)); return s
def j_note(u, b, t):
    s = town(sc(lerp((8.6, 2.0, -5.9), (8.1, 1.95, -6.6), u), (7.0, 1.75, -10.2), night=0.88, t=t, fl=1.0)); J = stick3d(7.0, -10.7, 0.0, mix(pose('stand', t), pose('hold', t), ez(b / 0.35)), t, s=1.15); C(s, J, hooded(0.85)); s['glow'] = (7.0, 0.5, -9.5, 0.45); q = out((t - T_NOTE + 0.3) / 0.35)
    def paper(c):
        if q <= 0: return
        xy = project(s, tuple(J[8])); x, y, k = xy[0] + (540 - xy[0]) * q, xy[1] + (800 - xy[1]) * q, 0.12 + 0.88 * q; c.save(); c.translate(x, y); c.rotate(0.4 - 0.45 * q + 0.012 * math.sin(t * 3)); c.scale(k, k); E.rrect(c, -372, -192, 760, 420, 14); E.src(c, (0, 0, 0, 0.35)); c.fill(); E.rrect(c, -380, -205, 760, 410, 14); E.src(c, "#f1e7cd"); c.fill()
        for i in range(5): E.line(c, [(-330, -130 + 70 * i), (330, -130 + 70 * i)], (0.55, 0.5, 0.4, 0.25), 3)
        for txt, y0, col, t0 in (("NICE TRY.", -70, "#1c1c1c", T_NOTE - 0.05), (f"{250 - IG} TO GO.", 75, "#8a0f0f", at('sixty-one') - 0.05)):
            if t > t0: E.text(c, txt, 0, y0, 118, col)
        c.restore()
    return over(s, paper)
def j_okay(u, b, t):                     # among the fallen cardboard
    s = town(sc(lerp((4.6, 2.3, -5.4), (4.2, 2.1, -6.0), u), (3.9, 1.25, -9.6), night=0.35, t=t, fl=0.9)); B(s, stick3d(3.9, -9.4, 0.0, mix(pose('sad', t), pose('shrug', t), ez((t - at('no more')) / 0.3)), t), me(t, None, -0.6, -0.8, 1.0)); return cards(s, a=lambda i: math.pi / 2, keep='B')
def j_face(u, b, t):                     # the hand on the hood
    s = town(sc(lerp((6.1, 1.6, -6.9), (6.7, 1.95, -7.9), u), (7.0, 2.05, -10.7), night=0.88, t=t, fl=1.1)); B(s, stick3d(7.0, -10.7, -0.05, mix(pose('stand', t), pose('hood', t), ez((b - 0.3) / 0.7)), t, s=1.15), hooded(0.9)); s['glow'] = (7.0, 0.4, -9.4, 0.5); k = pp(t, at('at two fifty')); return over(s, lambda c: tag(c, 540, 300, f'{IG} / 250', IGC, 70, k) if k else None)
def j_real(u, b, t):                     # the street of real names
    col = sorted((p for p in RES_LOTS if abs(p[0] + 28) < 4), key=lambda p: -p[1]); nm = {p: r for p, r in zip(RES_LOTS, RES)}; z = 34 - 6 * u; s = town(sc((-28.0 + 1.5 * u, 10.5 - 1.5 * u, z), (-28.0, 0.8, z - 17), night=0.15, t=t, fl=0.95))
    s['labels'] = [sign((p[0], 4.0, p[1]), nm[p].get('say_as') or nm[p]['name'], ["#d6246e", "#8e44ad", "#e67e22", "#2f7cf6"][i % 4], 1, 1.9) for i, p in enumerate(col) if nm[p].get('name') and z - 24 < p[1] < z - 8]; return s
T_H = at("and i'll build")
def j_you(u, b, t):
    s = town(sc(lerp((8.9, 1.7, -3.7), (8.0, 1.75, -4.5), u), lerp((6.2, 1.75, -8.6), (5.7, 1.8, -8.6), u), night=0.15, t=t, fl=0.92)); g = newhouse(s, t, T_H + 0.35, 2); B(s, stick3d(7.0, -7.6, 0.42, mix(pose('talk', t), pose('present', t), ez((t - T_H) / 0.3)), t), me(t, None, 0.8, -0.2, 1.08)); s['labels'] = [sign((SPOT[0], 3.8, SPOT[1]), 'YOUR NAME', '#27ae60', (g - 0.6) * 4, 1.5)]; return s
def j_knock(u, b, t):                    # a real one: he leans on it, it holds
    s = town(sc(lerp((6.7, 1.4, -4.9), (6.2, 1.5, -5.4), u), (4.6, 1.5, -9.2), night=0.2, t=t, fl=0.95)); s['houses'] = s['houses'] + [(SPOT[0], SPOT[1], 0.95, 2)]; B(s, stick3d(5.25, -9.0, 0.25, dict(pose('hips', t), aR=(0.25, 1.25, 0.25, 1.35 + 0.15 * math.sin(t * 18)), tilt=0.1), t), me(t, None, 1.0, 0.2, 0.95)); return s
def j_again(u, b, t):
    s = town(sc(lerp((6.5, 1.7, -5.3), (6.9, 1.78, -6.2), u), (7.0, 1.78, -8.0), night=0.85 * ez(b / 0.6), t=t, fl=1.02)); B(s, stick3d(7.0, -8.0, 0.0, pose('stand', t), t), me(t, None, -0.6, -0.8, 1.25, (0.8 * ez((b - 0.4) / 0.2), 0))); C(s, stick3d(8.75, -12.6, -0.25, pose('stand', t), t, s=1.15), hooded(0.9)); return s
def j_last(u, b, t):
    s = town(sc(lerp((7.3, 1.9, -7.4), (7.0, 2.15, -8.5), out(u)), (7.0, 2.2, -10.7), night=0.96, t=t, fl=1.05, shake=0.015)); B(s, stick3d(7.0, -10.7, 0.0, pose('point', t), t, s=1.15), hooded(0.8 + 0.5 * u)); s['glow'] = (7.0, 1.0, -9.5, 0.6); return s

g = 0.04
SHOTS = hook_shots() + [(at(a) - g, f, w) for a, f, w in (('and it gets worse', j_worse, 0), ('every night', j_guy, 1), ('and counts my', j_mine, 1), ("so i'm like", j_fine, 1), ('count this', j_this, 0), ('so i build', j_build, 1), ('in one day', j_day, 0), ('they look', j_amaz, 0), ('from the front', j_front, 0), ('and it gets dark', j_dark, 1), ('and he starts', j_count, 0),
         ("and i'm hiding", j_hide, 1), ('and then he stops', j_stops, 1), ('he walks right', j_walks, 0), ('and with one', j_finger, 0), ('and they all', j_all, 0), ('every single', j_every, 1), ('and he leaves', j_note, 1), ('so okay', j_okay, 1), ('at two fifty', j_face, 1), ('and i need', j_real, 1), ('so follow me', j_you, 1), ('a real one', j_knock, 0), ("because it's dark", j_again, 1), ("and he's already", j_last, 0))]
S = {f.__name__: a for a, f, _ in SHOTS}
FX = hook_fx() + [("heartbeat", S['j_guy'], 0.8), ("tick", S['j_mine'], 0.5), ("ding", at('count this'), 0.4)] + [("pop", at('ten more') + 0.13 * i, 0.4) for i in range(10)] + [("ding", S['j_day'] + 0.1, 0.4), ("boing", at('from the front') + 0.35, 0.5), ("heartbeat", S['j_dark'], 0.7), ("tick", S['j_count'], 0.6), ("riser", S['j_stops'] - 0.1, 0.5), ("boom", at('stops'), 0.6), ("heartbeat", S['j_finger'], 0.8), ("click", T_P + 0.1, 0.8)] + \
     [("knock", T_ALL + 0.4 + 0.11 * i - 0.35, 0.35) for i in range(9)] + [("boom", T_ALL + 1.4 if T_ALL + 1.4 < S['j_every'] else S['j_every'], 0.6), ("boing", S['j_every'] + 0.1, 0.4), ("whoosh", T_NOTE - 0.3, 0.5), ("boom", at('sixty-one'), 0.5), ("riser", S['j_face'], 0.5), ("pop", T_H + 0.4, 0.6), ("ding", T_H + 0.8, 0.5), ("knock", S['j_knock'] + 0.15, 0.5), ("knock", S['j_knock'] + 0.35, 0.5), ("heartbeat", S['j_again'], 0.8), ("boom", S['j_last'], 1.0)]
hud.steps = [(0.0, None)]
STORY = story(SHOTS, FX, 'town3d_ig_story_2026_12_26', lambda x: 1 if x < at('every night') or S['j_fine'] <= x < S['j_dark'] or S['j_real'] <= x < S['j_again'] else 2)
if __name__ == '__main__': print(','.join(str(int(30 * (a + (z - a) * k))) for (a, _, _), z in zip(SHOTS, [s[0] for s in SHOTS[1:]] + [END]) for k in (0.3, 0.85)), END, len(SHOTS))
