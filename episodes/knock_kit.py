# "Three knocks" (2026-12-31), shared pieces of part 1 and part 2: Not Henry with the mustache, two hero houses, porch light, big text.
from rivalry_hook import *
DIS = L((1.0, 0.74, 0.54), (0.16, 0.44, 0.3), (0.32, 0.24, 0.17), (0.2, 0.1, 0.05), WHITE)
def disguise(t, mouth=0.0, smile=0.6, brow=0.0, eye=1.0, look=(0, 0)): return dict(cols=DIS, badge=0, hair=1, ex=(mouth, smile, brow, eye * blink(t, 1)), look=look)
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

MK = json.load(open(os.path.join(HERE, '..', 'narration', NAME + '_marks.json'), encoding='utf-8')); MK = {k: [x + LEAD for x in v] for k, v in MK.items()}
IG_LINES += [tuple(v) for k, v in MK.items() if k.startswith('ig')]
K_ = 1.6; HH = (0.0, 2.2); DH = (0.0, -13.6)      # Henry's house, the dark house on the other side; both big enough for a person
def KN(k='knock', n=3): a, z = MK[k]; return [a + 0.12 + i * 0.3 for i in range(n)]
def near_house(h, c, r=6.6): return max(abs(h[0] - c[0]), abs(h[1] - c[1])) < r
def home(cam, tgt, t, night=0.82, lamp=1.0, **k):       # Henry's street at night, the porch light is on
    s = h_town(sc(cam, tgt, t=t, night=night, **k), YT); s['houses'] = [h for h in s['houses'] if not near_house(h, (0, 0)) and not near_house(h, (0, 14))] + [(HH[0], HH[1], K_, 0)]
    s['glow'] = (HH[0] + 0.1, 2.5, HH[1] + 3.0, -1.35 * lamp); s.update(post=1, win=1.5 * min(1, lamp + 0.0)); return s
def far_side(cam, tgt, t, lit=0.0, night=0.85, gate=0.0, lamp=1.0, **k):     # Instagram Henry's town: every window shines, one house is dark
    s = h_town(sc(cam, tgt, t=t, night=night, **k), IG, False); s['houses'] = [h for h in s['houses'] if not near_house(h, (0, -14)) and (k.get('fog') or not near_house(h, (0, 0)))] + [(DH[0], DH[1], K_, 4)]
    s.update(post=1, win=2.2 if k.get('fog') else 1.5)
    s['wout'] = (4.2, 0.0) if lit < 0.5 else (0.0, 0.0)
    if lit > 0: s['glow'] = (DH[0] + 0.1, 2.5, DH[1] + 3.0, -2.1 * lit * lamp)
    if gate > 0: s['portal'] = (-9.0, 0.5, 2.0, gate)
    return s
def knockpose(t, ks, base='stand'):       # the arm swings on every knock
    k = max([math.exp(-((t - x) / 0.06) ** 2) for x in ks] + [0.0]); return mix(dict(pose(base, t), aR=(1.0, 0.18, 1.75, 0.0), lean=0.05), dict(pose(base, t), aR=(1.25, 0.12, 1.45, 0.0), lean=0.1), k)
def jolt(t, ks, a=0.035): return a * sum(math.exp(-(t - x) * 14) for x in ks if t >= x)
def plate(c, s, P, txt, w=0.62):          # name plate on a door
    p = project(s, P)
    if not p: return
    k = E.H * s['fl'] / p[2] * w / 480; c.save(); c.translate(p[0], p[1]); c.scale(k, k); E.rrect(c, -250, -90, 500, 180, 26); E.src(c, "#2b1a0c"); c.fill(); E.rrect(c, -236, -76, 472, 152, 20); E.src(c, "#d8a24a"); c.fill(); E.text(c, txt, 0, 0, 112, "#2b1a0c"); c.restore()
def big(s, txt, b, col="#ffffff", y=430, sz=230):
    k = E.ease_out_back(min(1, max(0.01, b / 0.22))); return h_over(s, lambda c: E.text(c, txt, 540, y, sz * k, col, stroke="#000000", sw=24))
def pill(c, x, y, txt, col, sz, k=1.0):    # name tag that fits its text
    w = E.text_w(c, txt, sz) + 70; c.save(); c.translate(x, y); c.scale(k, k); E.rrect(c, -w / 2, -sz * .85, w, sz * 1.7, sz * .85); E.src(c, '#ffffff'); c.fill(); E.rrect(c, -w / 2 + 6, -sz * .85 + 6, w - 12, sz * 1.7 - 12, sz * .8); E.src(c, col); c.fill(); E.text(c, txt, 0, 0, sz, '#ffffff'); c.restore()
CROUCH = dict(bob=-0.74, lean=0.12, lL=(2.05, 0.25, -0.1, 0.05), lR=(1.95, 0.25, -0.05, 0.05))     # squatting
def soft(t): return 0.5 + 0.5 * math.sin(t)
