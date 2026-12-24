# "I tried to close the portal" (YouTube town, 2026-12-24): next chapter toward 500. Henry nails boards over the portal, something knocks from
# the inside, the boards fly off... and then the light in Pio's new house goes on and all the eyes shut. They hate the lights in our houses.
# Nothing came out and nothing is decided about the ending (ask the user before 500). Real count and the real new neighbor of the day (Pio).
# Run: STICKY_STATE=../state/town3d.json SSAA=2 FPS=60 python town3d.py town3d_story_2026_12_24 out.mp4 [frame list]
import os
os.environ['NARRATION'] = 'story_2026-12-24'
from story_kit import *
assert TODAY['subscribers'] == 285, 'the narration says 285'

# ---------------------------------------------------------------- boards over the portal (2D, glued to the 3D picture)
PLANKS = [(-1.0, 3.6, 0.10), (0.9, 4.0, -0.12), (-0.5, 4.75, -0.05), (0.6, 2.5, 0.14), (-0.3, 1.75, -0.08), (0.2, 3.1, 0.55), (0.1, 3.3, -0.6), (0.0, 5.35, 0.06), (0.0, 1.0, 0.03)]
def plank_quad(s, x, y, a, L=2.55, h=0.33, dx=0.0, dy=0.0, dz=0.0, sp=0.0):
    co, si = math.cos(a + sp), math.sin(a + sp); q = []
    for ex, ey in ((-L, -h), (L, -h), (L, h), (-L, h)):
        p = project(s, (PX + x * 0.35 + ex * co - ey * si + dx, y + ex * si + ey * co + dy, PZ + 0.55 + dz))
        if p is None: return None
        q.append(p[:2])
    return q
def draw_plank(c, q, i, dark):
    k = 1 - 0.62 * dark; c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.close_path(); E.src(c, ((0.62 + 0.05 * (i % 3)) * k, (0.4 + 0.03 * (i % 2)) * k, 0.2 * k)); c.fill_preserve(); E.src(c, (0.08, 0.05, 0.03)); c.set_line_width(5); c.stroke()
    m = lambda u, v: tuple((q[0][j] * (1 - u) + q[1][j] * u) * (1 - v) + (q[3][j] * (1 - u) + q[2][j] * u) * v for j in (0, 1))
    for v in (0.33, 0.68): E.line(c, [m(0.06, v), m(0.94, v)], (0.3 * k, 0.18 * k, 0.08 * k, 0.8), 3)
    w = math.dist(q[0], q[3])
    for u in (0.05, 0.95): E.circle(c, *m(u, 0.5), max(3, 0.09 * w), (0.75 * k, 0.75 * k, 0.8 * k))
def body(s, tt):                         # which pixels are Henry: the same shot in plain daylight with him painted magenta (he stands in front of the boards)
    m = dict(s, night=0.0, portal=(0, 0, 0, 0), glow=(0, 0, 0, 0), cast=[dict(cols=[(1.0, 0.0, 1.0)] * 5, hair=0, badge=0, ex=(0, 0, 0, 0))] + [None] * 7)
    a = T.gl().render(m, tt)[:, :, :3].astype(np.int16); k = (np.minimum(a[:, :, 0], a[:, :, 2]) - a[:, :, 1]) > 45
    for ax in (0, 1):
        for d in (1, 2, 3): k = k | np.roll(k, d, ax) | np.roll(k, -d, ax)
    out_ = np.zeros((E.H, E.W), bool); out_[:, :k.shape[1]] = k; return out_
def boards(s, n=9, t=0.0, bump=0.0, fly=None, dark=0.7, last=1.0):
    """n boards are up (the last one drops in with `last` 0..1); bump = they jump from a knock; fly = seconds since they flew off."""
    prev = s.get('overlay')
    def ov(c, sc_, bt, tt):
        if prev: prev(c, sc_, bt, tt)
        keep = None if s.get('A') is None or (fly or 0) > 0.12 else body(s, tt)
        if keep is not None: q_ = c.get_target(); q_.flush(); px = np.ndarray((E.H, q_.get_stride() // 4, 4), np.uint8, buffer=q_.get_data()); was = px[keep].copy()
        for i, (x, y, a) in enumerate(PLANKS[:n]):
            if fly is not None:
                f = max(0.0, fly - 0.035 * i); r = 1 if i % 2 else -1
                q = plank_quad(s, x, y, a, dx=r * 4.6 * f, dy=3.0 * f - 5.5 * f * f, dz=7.5 * f, sp=r * 4.5 * f)
            else: d = (1 - last) if i == n - 1 else 0.0; q = plank_quad(s, x, y, a + 0.05 * bump * math.sin(i * 2.4 + t * 70), dz=0.35 * bump + 1.6 * d, dy=1.2 * d)
            if q: draw_plank(c, q, i, dark)
        if keep is not None: q_.flush(); px[keep] = was; q_.mark_dirty()
    s['overlay'] = ov; return s
def red(s, k):                           # red light leaking through the gaps
    s['glow'] = (0.0, 1.8, -12.6, k); return s
def knock(t): return max([math.exp(-(t - k) * 9) for k in KN if t >= k] + [0.0])
def word(c, txt, x, y, b, size=150, col="#ffffff"):
    if b < 0: return
    k = 1 + 0.5 * math.exp(-b * 14); c.save(); c.translate(x, y); c.rotate(-0.06 + 0.03 * math.sin(b * 40) * math.exp(-b * 6)); c.scale(k, k)
    for dx, dy in ((-6, 0), (6, 0), (0, -6), (0, 8)): E.text(c, txt, dx, dy, size, "#120308")
    E.text(c, txt, 0, 0, size, col); c.restore()
KN = [at('knock', i) + 0.06 for i in range(3)]
PIO = lot('AlexBorja-he6kr'); CLEAR = {p: 0.0 for p in RES_LOTS if abs(p[0] - PIO[0]) < 4.5 and PIO[1] + 1 < p[1] < PIO[1] + 14}      # Pio lives in a back row: the houses in front step aside

# ---------------------------------------------------------------- the shots
def s_hook(u, b, t):                     # he leans with everything he has against the boards; they shake
    j = 0.35 + 0.65 * abs(math.sin(t * 5.3)); s = sc(lerp((-2.2, 1.2, -3.6), (-0.7, 1.6, -5.0), out(u)), (0.35, 2.35, -13.4), night=0.85, portal=1.0, eyes=0.3, t=t, fl=0.9, shake=0.05 * j)
    A(s, stick3d(0.75, -11.6, 0.1, pose('arms', t), t), henry(t, talk(t), -0.8, -1.0, 1.3)); red(s, 0.7); return boards(s, 9, t, bump=0.8 * j)
def s_bad(u, b, t):                      # straight to us
    s = sc(lerp((6.1, 1.75, -4.7), (6.8, 1.82, -5.5), u), (7.0, 1.74, -8.4), night=0.7, t=t, fl=1.12)
    A(s, stick3d(7.0, -7.9, -0.1, mix(pose('talk', t), pose('shrug', t), ez((b - 1.2) / 0.4)), t), henry(t, talk(t), -0.4, -0.8, 1.15)); return s
def s_wide(u, b, t):                     # the hole in the middle of the town
    a = 0.5 - 0.45 * u; s = sc((27 * math.sin(a), 12 - 4 * u, -14 + 28 * math.cos(a)), (0.0, 1.6, -13), night=0.55, portal=1.0, eyes=0.1, t=t, fl=1.0, fog=FAR * 2); return s
def s_insta(u, b, t):                    # Instagram Henry strolls in
    z = -10.0 - 1.7 * b; s = sc(lerp((-2.6, 1.4, -6.2), (-1.6, 1.9, -8.2), u), (0.1, 2.3, -14.0), night=0.8, portal=1.0, t=t, fl=0.92)
    if z > PZ - 0.9: B(s, stick3d(0.2, z, math.pi, walk(1.7 * b, pose('stand', t), 1.7), t), insta(t))
    return s
def s_left(u, b, t):                     # and just left it there
    s = sc(lerp((3.6, 1.6, -5.6), (2.7, 1.7, -6.0), u), (1.0, 2.0, -11.5), night=0.6, portal=1.0, t=t, fl=0.95)
    A(s, stick3d(1.75, -9.0, -0.0 + 0.15, pose('shrug', t), t), henry(t, talk(t), -0.5, -0.2, 1.0, (-0.4, 0))); return s
def s_eyes(u, b, t):
    s = sc(lerp((0.6, 2.5, -7.9), (0.05, 2.9, -10.2), out(u) * 0.7 + 0.3 * u), (0.0, 2.95, -14.0), night=0.95, portal=1.0, eyes=0.05 + 0.8 * ez((b - 0.25) / 0.9), t=t, fl=1.0); return s
def s_take(u, b, t):                     # low over the roofs, the light of the portal behind them
    s = sc(lerp((-4.5, 7.5, 14.5), (-1.0, 6.2, 8.5), u), (0.0, 2.4, -14.0), night=0.8, portal=1.0, pr=PR * (1 + 0.4 * u), eyes=0.75, t=t, fl=0.95, shake=0.02 + 0.03 * u); return s
def s_no(u, b, t):
    s = sc(lerp((7.5, 1.3, -4.9), (7.1, 1.5, -5.7), out(b / 0.8)), (7.0, 1.72, -8.0), night=0.55, t=t, fl=1.12)
    A(s, stick3d(7.0, -7.9, 0.05, mix(pose('talk', t), pose('hips', t), ez((b - 0.55) / 0.25)), t), henry(t, talk(t), -0.3, 0.95, 0.95)); return s
def s_run(u, b, t):                      # he runs up the road with a board on his shoulder
    z = -1.0 - 3.6 * b; s = sc((9.6 - 1.0 * u, 1.1, z - 4.6), (7.0, 1.45, z), night=0.8, t=t, fl=0.95); p = walk(3.6 * b, pose('stand', t), 3.6); p.update(aR=(0.3, 0.7, 0.4, 2.6))
    J = stick3d(7.0, z, math.pi, p, t); A(s, J, henry(t, 0.3, 0.0, 0.8, 1.0)); h = tuple(float(v) for v in J[8]); yb = max(h[1], 1.9)
    def ov(c, q, bt, tt):
        P = [project(s, (h[0] + dx, yb + dy, h[2] + dz)) for dx, dy, dz in ((0, 0, -1.5), (0, 0.05, 1.5), (0, 0.42, 1.5), (0, 0.37, -1.5))]
        if all(P): draw_plank(c, [p[:2] for p in P], 1, 0.6)
    s['overlay'] = ov; return s
def s_board(u, b, t):                    # board after board slams on
    d = max(0.01, T_WORKS - T_BOARD); k = min(0.999, b / (d * 0.93)) * 9; n = int(k) + 1; f = out((k - int(k)) / 0.45)
    s = sc(lerp((-2.0, 1.5, -3.4), (-0.6, 1.9, -4.4), u), (0.35, 2.7, -14.0), night=0.8, portal=1.0, eyes=0.45, t=t, fl=0.86, shake=0.07 * math.exp(-(k - int(k)) * 6))
    h = abs(math.sin(k * math.pi)); A(s, stick3d(1.55, -11.9, math.pi + 0.35, dict(pose('fists', t), aR=(1.2 + 0.7 * h, 0.35, 1.9 + 0.8 * h, 0.2)), t), henry(t, 0.2, 0.2, 0.9)); red(s, 0.6 * (1 - k / 11)); return boards(s, n, t, last=f)
def s_works(u, b, t):                    # done. dark. quiet
    s = sc(lerp((0.9, 1.6, -4.4), (0.2, 1.9, -3.6), u), (0.1, 2.6, -14.0), night=0.8 + 0.12 * ez(b / 1.0), portal=1.0, t=t, fl=0.86)
    A(s, stick3d(1.1, -9.4, 0.05, pose('hips' if t > at('it goes completely') else 'cheer', t), t), henry(t, talk(t), 0.95, 0.2)); return boards(s, 9, t, dark=0.72 + 0.08 * u)
def s_dance(u, b, t):                    # he dances
    w = math.sin(t * 8.5); s = sc(lerp((5.9, 1.1, -4.6), (7.9, 1.3, -4.6), u), (7.0, 1.5, -8.0), night=0.65, t=t, fl=1.0)
    p = pose('stand', t); p.update(aL=(0.3, 1.5 + 0.5 * w, 0.4, 2.3 + 0.5 * w), aR=(0.3, 1.5 - 0.5 * w, 0.4, 2.3 - 0.5 * w), lL=(0.35 * max(0, w), 0.2, -0.3 * max(0, w), 0.1), lR=(0.35 * max(0, -w), 0.2, -0.3 * max(0, -w), 0.1), tilt=0.22 * w, bob=0.09 * abs(w))
    A(s, stick3d(7.0, -8.0, 0.35 * w, p, t), henry(t, talk(t), 1.0, 0.6, 1.0)); return s
def s_hear(u, b, t):                     # he freezes, the boards behind him
    s = sc(lerp((0.5, 1.75, -4.6), (0.25, 1.8, -5.6), out(u)), (0.0, 1.8, -8.3), night=0.9, portal=1.0, t=t, fl=1.05)
    A(s, stick3d(0.35, -8.0, 0.0, pose('stand', t), t), henry(t, 0.0, -0.5, -0.8, 1.3, (0.75 * ez((b - 0.3) / 0.3), 0.0))); return boards(s, 9, t, dark=0.75)
def s_knock(i):                          # each knock closer, the boards jump
    CAM = [((-2.4, 2.4, -5.6), (-2.0, 2.4, -6.2)), ((2.0, 1.9, -7.4), (1.7, 2.0, -7.9)), ((0.3, 2.8, -9.4), (0.0, 2.9, -10.2))][i]
    def f(u, b, t):
        k = knock(t); s = sc(lerp(*CAM, u), (0.0, 3.0, -14.0), night=0.95, portal=1.0, eyes=0.15 + 0.15 * i, t=t, fl=0.92, shake=0.10 * k); red(s, 0.2 + 0.9 * k); boards(s, 9, t, bump=k * (0.9 + 0.4 * i), dark=0.78 - 0.3 * k); pv = s['overlay']
        def ov(c, q, bt, tt): pv(c, q, bt, tt); word(c, 'KNOCK', (400, 690, 540)[i], (560, 640, 520)[i], t - KN[i], (130, 160, 210)[i], ('#ffffff', '#ffd0d0', '#ff5a5a')[i])
        s['overlay'] = ov; return s
    return f
def s_inside(u, b, t):                   # his face
    s = sc(lerp((0.6, 1.72, -11.3), (0.15, 1.8, -10.7), u), (0.0, 1.78, -9.0), night=0.88, t=t, fl=1.15)
    A(s, stick3d(0.0, -9.0, math.pi, pose('stand', t), t), henry(t, 0.12, -0.9, -1.0, 1.32)); red(s, 0.8); return s
def s_fly(u, b, t):                      # they fly off, right at us
    f = t - T_FLY; s = sc(lerp((-1.8, 1.4, -3.4), (-1.1, 1.6, -4.0), u), (0.2, 2.7, -14.0), night=0.92, portal=1.0, eyes=0.35 + 0.5 * ez(f / 0.6), t=t, fl=0.86, shake=0.14 * math.exp(-max(0, f) * 2.5) if f > 0 else 0.02)
    A(s, stick3d(0.6, -9.6, math.pi + 0.25, pose('cover' if f > 0 else 'stand', t), t), henry(t, 0.6, -0.9, -1.0, 1.33)); red(s, 0.5); return boards(s, 9, t, bump=0.7 * ez(b / 0.6), fly=f if f > 0 else None)
def s_stare(u, b, t):                    # over his shoulder: hundreds of eyes
    s = sc(lerp((1.5, 2.15, -5.7), (0.95, 2.1, -6.7), u), (0.0, 2.75, -14.0), night=0.95, portal=1.0, eyes=0.9, t=t, fl=0.98)
    A(s, stick3d(0.15, -8.9, math.pi, pose('stand', t), t), henry(t, 0, -0.8, -1, 1.3)); return s
def s_cant(u, b, t):                     # he can't move
    s = sc(lerp((-0.5, 1.74, -11.0), (-0.1, 1.8, -10.45), u), (0.0, 1.78, -9.0), night=0.88, t=t, fl=1.2, shake=0.012)
    A(s, stick3d(0.0, -9.0, math.pi, pose('stand', t), t), henry(t, 0.5 * talk(t), -1.0, -1.0, 1.35, (0.35 * math.sin(t * 9), 0))); red(s, 1.0); return s
def warm(s, P, k, R=900):                # warm light from a window
    pr = project(s, P); prev = s.get('overlay')
    def ov(c, q, bt, tt):
        if prev: prev(c, q, bt, tt)
        if pr and k > 0.01:
            import cairo
            r = R * 9.0 / max(4.0, pr[2]); g = cairo.RadialGradient(pr[0], pr[1], 0, pr[0], pr[1], r)
            for o, a in ((0, 0.85), (0.25, 0.4), (1, 0)): g.add_color_stop_rgba(o, 1.0, 0.8, 0.38, a * k)
            c.set_operator(cairo.OPERATOR_SCREEN); c.set_source(g); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
    s['overlay'] = ov; return s
def windows(s, k):                       # the light in every house near the camera
    import cairo
    P = sorted((q for q in (project(s, (x + WIN[0], WIN[1], z + WIN[2])) for x, z in RES_LOTS) if q and -60 < q[0] < 1140 and 0 < q[1] < E.H), key=lambda q: -q[2]); prev = s.get('overlay')
    def ov(c, q, bt, tt):
        if prev: prev(c, q, bt, tt)
        c.set_operator(cairo.OPERATOR_SCREEN)
        for x, y, z in P:
            r = 1500 / max(6.0, z); g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, 1, 0.78, 0.35, 0.75 * k); g.add_color_stop_rgba(0.3, 1, 0.7, 0.3, 0.28 * k); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0); c.set_source(g); c.arc(x, y, r, 0, 6.3); c.fill()
        c.set_operator(cairo.OPERATOR_OVER)
    s['overlay'] = ov; return s
WIN = (-0.8, 1.35, 1.35)
def s_light(u, b, t):                    # Pio's house: dark... and then the light goes on
    x, z = PIO; k = out((t - T_LIGHT) / 0.25); s = sc(lerp((x + 3.4, 2.0, z + 9.0), (x + 1.9, 1.9, z + 7.6), u), (x, 1.75, z), pop=CLEAR, night=0.97 - 0.27 * k, t=t, fl=0.95)
    if k < 1:                            # before: the window is black
        for q in [(x + 0.0, 1.5, z + 1.6)]:
            pv = s.get('overlay')
            def ov(c, q_, bt, tt): E.rect(c, 0, 0, E.W, E.H, (0.0, 0.0, 0.03, 0.72 * (1 - k)))
            s['overlay'] = ov
    return warm(s, (x + WIN[0], WIN[1], z + WIN[2]), k)
def s_pio(u, b, t):                      # Pio at the door
    x, z = PIO; s = sc(lerp((x - 1.2, 1.4, z + 8.0), (x + 0.6, 1.6, z + 6.9), u), (x + 0.2, 1.95, z + 1.0), pop=CLEAR, night=0.6, t=t, fl=0.92)
    C(s, stick3d(x + 0.75, z + 3.0, 0.1, pose('wave', t), t), folk(2, t, 0.6, 1.0, 0.1, 1.1)); s['labels'] = [sign((x, 3.95, z), 'Pio Emmanuel', '#8e44ad', b * 6)]; return warm(s, (x + WIN[0], WIN[1], z + WIN[2]), 0.6)
def s_shut(u, b, t):                     # the eyes shut, all of them
    k = ez((t - at('they shut')) / 0.45); s = sc(lerp((-0.6, 2.8, -9.6), (0.2, 2.7, -8.2), u), (0.0, 2.95, -14.0), night=0.95 - 0.15 * k, portal=1.0, eyes=0.9 * (1 - k), t=t, fl=1.0, shake=0.03 * (1 - k)); return warm(s, (3.2, 5.5, -10.5), 0.35 * k)
def s_hate(u, b, t):                     # he gets it
    s = sc(lerp((7.7, 1.5, -5.0), (7.2, 1.7, -5.7), out(u)), (7.0, 1.75, -8.0), night=0.62, t=t, fl=1.12)
    A(s, stick3d(7.0, -7.9, 0.05, pose('arms' if b < 0.75 else 'talk', t), t), henry(t, talk(t), 0.8, 0.7, 1.3)); return warm(s, (9.6, 2.6, -10.2), 0.3)
def s_lights(u, b, t):                   # all the windows of the town
    s = sc(lerp((-31.0, 7.0, 30.0), (-26.5, 5.2, 22.0), u), (-28.0, 1.2, 4.0), night=0.88, t=t, fl=0.92, fog=FAR); return windows(s, out(b / 0.5))
def s_count(u, b, t):                    # the whole lit town around the hole
    a = -0.4 + 0.35 * u; s = sc((34 * math.sin(a), 17 - 2 * u, -14 + 34 * math.cos(a)), (0.0, 0.5, -12), night=0.7, portal=1.0, eyes=0.25, t=t, fl=1.0, fog=FAR * 2); return windows(s, 1.0)
def s_need(u, b, t):
    s = sc(lerp((13.0, 0.9, -4.8), (13.8, 1.1, -5.6), u), (14.0, 1.75, -9.6), night=0.35, t=t, fl=0.92)
    A(s, stick3d(14.0, -8.8, -0.05, pose('talk', t), t), henry(t, talk(t), 0.1, 0.4, 1.05)); crowd5(s, t, -10.0, (12.75, 15.25, 11.7, 16.3), 'stand', 0.5, 0.0, 0.2); return s
GAG = (3.4, -10.6); T_YOU = at('so subscribe')
def s_you(u, b, t):                      # your house springs up; its light goes on
    g = grow(b, at('tell me your name') - T_YOU + 0.1); l = out((t - at("leave the light")) / 0.3); s = sc(lerp((8.9, 1.7, -3.7), (7.7, 1.75, -4.6), u), lerp((6.4, 1.75, -8.6), (5.9, 1.8, -8.6), u), night=0.6, portal=1.0, eyes=0.5 * (1 - l), t=t, fl=0.98, extra=[(GAG[0], GAG[1], 0.95 * g, 5)] if g > 0 else None)
    A(s, stick3d(7.0, -7.4, 0.42, pose('talk', t), t), henry(t, talk(t), 0.6, 0.0, 1.08)); s['labels'] = [sign((GAG[0], 3.7, GAG[1]), 'YOUR NAME', '#27ae60', (g - 0.6) * 4, 1.5)]; return warm(s, (GAG[0] + WIN[0], WIN[1], GAG[1] + WIN[2]), 0.8 * l)
def s_again(u, b, t):                    # the eyes open again, closer; one last knock
    k = math.exp(-(t - T_LAST) * 6) if t >= T_LAST else 0.0; s = sc(lerp((0.5, 2.2, -8.2), (0.0, 2.8, -10.4), ez(u)), (0.0, 2.95, -14.0), night=0.97, portal=1.0, pr=PR * (1 + 0.35 * ez(u)), eyes=0.95 * ez((b - 0.2) / 0.5), t=t, fl=0.92, shake=0.02 + 0.12 * k)
    s['overlay'] = lambda c, q, bt, tt: word(c, 'KNOCK', 540, 560, t - T_LAST, 210, '#ff5a5a'); return s

T_BOARD, T_WORKS, T_LIGHT, T_FLY, T_LAST = at('and i board') - 0.04, at('and it works') - 0.04, at('a light turns') + 0.42, at('flies off') - 0.05, at('knock again') + 0.05
SHOTS = [(0.0, s_hook, 0), (at('and it was') - 0.05, s_bad, 0), (at("so there's") - 0.05, s_wide, 1), (at('instagram henry') - 0.05, s_insta, 1), (at('and just left') - 0.03, s_left, 0), (at('and there are') - 0.04, s_eyes, 0),
         (at('and at five') - 0.04, s_take, 1), (at("and i'm like") - 0.04, s_no, 1), (at('so last night') - 0.04, s_run, 1), (T_BOARD, s_board, 1), (T_WORKS, s_works, 0), (at("i'm literally") - 0.05, s_dance, 1),
         (at('and then i') - 0.04, s_hear, 1)] + [(KN[i] - 0.08, s_knock(i), 0) for i in range(3)] + [(at('from the inside') - 0.03, s_inside, 0), (at('and every single') - 0.04, s_fly, 0), (at('and all those') - 0.04, s_stare, 0),
         (at("and i can't") - 0.04, s_cant, 0), (at('behind me') - 0.05, s_light, 1), (at("it's pio") - 0.04, s_pio, 0), (at('and the eyes') - 0.04, s_shut, 1), (at('they hate it') - 0.04, s_hate, 0), (at('they hate the') - 0.04, s_lights, 1),
         (at('so right now') - 0.04, s_count, 0), (at('and i need') - 0.04, s_need, 1), (T_YOU - 0.04, s_you, 1), (at('because at five') - 0.04, s_again, 1)]
S = {f.__name__: a for a, f, _ in SHOTS}
FX = [("boom", 0.05, 0.7), ("knock", 0.15, 0.5), ("whoosh", S['s_insta'] + 0.9, 0.3), ("hiss", S['s_eyes'] + 0.4, 0.5), ("riser", S['s_take'] - 0.2, 0.6), ("boom", S['s_no'] + 0.05, 0.4)] + \
     [("knock", T_BOARD + 0.02 + (T_WORKS - T_BOARD) * 0.93 / 9 * i, 0.35) for i in range(9)] + [("ding", T_WORKS + 0.35, 0.4), ("boing", S['s_dance'] + 0.15, 0.4), ("heartbeat", S['s_hear'] + 0.1, 0.8)] + \
     [x for i, k in enumerate(KN) for x in (("knock", k, 0.9), ("boom", k, 0.6 + 0.15 * i))] + [("heartbeat", S['s_inside'], 0.8), ("riser", S['s_fly'] - 0.3, 0.8), ("boom", T_FLY, 1.1), ("whoosh", T_FLY, 0.9), ("heartbeat", S['s_stare'], 0.9),
      ("ding", T_LIGHT, 0.7), ("pop", S['s_pio'] + 0.1, 0.5), ("whoosh", at('they shut'), 0.6), ("ding", S['s_hate'] + 0.05, 0.4), ("pop", at('tell me your name') + 0.1, 0.5), ("ding", at("leave the light"), 0.6), ("riser", S['s_again'] - 0.1, 0.7),
      ("heartbeat", S['s_again'], 0.7), ("knock", T_LAST, 1.0), ("boom", T_LAST, 1.0)]
def tens(x): return 0 if S['s_works'] <= x < S['s_hear'] or S['s_pio'] <= x < S['s_shut'] or S['s_hate'] <= x < S['s_count'] else 1 if S['s_bad'] <= x < S['s_eyes'] or S['s_no'] <= x < S['s_board'] or S['s_count'] <= x < S['s_again'] else 2
hud.steps = [(at('at five hundred'), 285), (at('so last night'), None), (at("we're at"), TODAY['subscribers'])]
STORY = story(SHOTS, FX, 'town3d_story_2026_12_24', tens)
if __name__ == '__main__': print([(f.__name__, round(a, 2)) for a, f, _ in SHOTS], END)
