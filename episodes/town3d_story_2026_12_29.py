# "The big guy" (YouTube town, 2026-12-29): Instagram got 87 houses in one day (247 -> 334, real), so Henry builds a giant cardboard Henry as a guard.
# Andrew, Sarah and Didem are real people from yesterday's comments (Cassy-q8n, IsmailAlyussef, SonjaGicit).
# It works: Instagram Henry looks up, and up, and up, and runs home. Last line: Henry waves at the cardboard man, and he waves back. Why stays open.
# The giant = a normal figure with s = BIG in the crowd (town3d.py: the crowd bounding ball now grows with the figure).
# Run: STICKY_STATE=../state/town3d.json SSAA=2 FPS=60 python town3d.py town3d_story_2026_12_29 out.mp4 [frame list]
import os
os.environ['NARRATION'] = 'story_2026-12-29'
from rivalry_hook import *
assert (YT, IG) == (368, 334), 'the narration says 368 to 334'
IGY = json.load(open(os.path.join(HERE, '..', 'state', 'town3d_ig.json'), encoding='utf-8'))['days'][-2]['subscribers']; assert IG - IGY == 87
T_I = at('henry you got'); IG_LINES += [(T_I - 0.05, at('and he runs home') - 0.05)]
BIG = 4.2; GX, GZ = 7.0, -12.6; BRN = (0.66, 0.44, 0.24)
def pk(t, a, d=0.22): return E.ease_out_back(min(1, max(0.01, (t - a) / d))) if t > a else 0.0
def town_(cam, tgt, t, **k): return h_town(sc(cam, tgt, t=t, **k), YT)
def big(s, p=None, k=1.0, hat=1.0, look=(0, 0), f=0.0, smile=0.9):       # the cardboard man: painted face, never blinks
    if k <= 0.02: return s
    cap = tuple(a + (b - a) * hat for a, b in zip(BRN, (1.0, 0.7, 0.04)))
    C(s, stick3d(GX, GZ, f, p or dict(pose('stand', 0.0), aL=(0.0, 0.42, 0.05, 0.3), aR=(0.0, 0.42, 0.05, 0.3), lL=(0.0, 0.14, 0.0, 0.1), lR=(0.0, 0.14, 0.0, 0.1)), 0.0, s=BIG * k), dict(cols=[(0.76, 0.54, 0.32), (0.74, 0.16, 0.10), (0.52, 0.35, 0.19), cap, BRN], badge=1, hair=0, ex=(0, smile, 0, 1.0), look=look)); return s
def lift(J, x=0.0, y=0.0, z=0.0): return [np.array(q) + np.array([x, y, z]) for q in J[:13]] + [J[13]]
def ladder(c, s, a, b, w=0.55, n=15):
    a, b = np.array(a, float), np.array(b, float); P = lambda v: project(s, tuple(v)); W_ = np.array([w / 2, 0, 0])
    def seg(p, q, r, col):
        p, q = P(p), P(q)
        if p and q: E.line(c, [p[:2], q[:2]], "#3a210f", max(4, 1.5 * r * E.H * s['fl'] / (0.5 * (p[2] + q[2])))); E.line(c, [p[:2], q[:2]], col, max(2, r * E.H * s['fl'] / (0.5 * (p[2] + q[2]))))
    for i in range(1, n): m = a + (b - a) * i / n; seg(m - W_, m + W_, 0.05, "#d9a868")
    for q in (-W_, W_):
        for i in range(8): seg(a + q + (b - a) * i / 8, a + q + (b - a) * (i + 1) / 8, 0.075, "#e8bb7c")

def n_catch(u, b, t):                    # 87 in one day
    s = h_town(sc(lerp((7.9, 1.3, -4.9), (7.4, 1.6, -5.6), u), (7.0, 1.72, -8.0), t=t, fl=0.98), IG, False); B(s, stick3d(7.0, -8.0, 0.05, pose('cheer', t), t), insta(t, 0, 1.0, 1.0, 0.75)); k = pk(t, at('eighty-seven'))
    return h_over(s, lambda c: (E.rect(c, 0, 0, E.W, E.H, (0.95, 0.1, 0.5, 0.10)), E.text(c, '+87', 540, 285, 210 * k, "#ffffff", stroke=IGC, sw=26) if k else None))
def n_guard(u, b, t):
    s = town_(lerp((6.5, 1.6, -5.0), (6.85, 1.72, -5.7), u), (7.0, 1.74, -8.0), t, fl=1.0); A(s, stick3d(7.0, -8.0, 0.0, dict(pose('stand', t), aR=(0.75, 0.15, 2.45, -0.45), tilt=0.14), t), henry(t, talk(t), -0.2, 0.7, 0.95, (0.6 * math.sin(t * 3), 0.5))); return s
def n_abig(u, b, t):
    s = town_(lerp((7.5, 0.6, -4.7), (7.2, 0.7, -5.0), u), (7.0, 1.95, -8.0), t, fl=0.85); A(s, stick3d(7.0, -8.0, 0.0, pose('arms', t), t), henry(t, talk(t), 1.0, 0.3, 1.2, (0, 0.6))); return s
def n_build(u, b, t):                    # he shoots up behind him
    g = grow(b, 0.25, 0.9); s = town_(lerp((8.6, 0.7, 0.4), (8.0, 0.8, -0.4), u), lerp((7.0, 2.6, -9.0), (7.0, 5.0, -11.0), out(u * 1.6)), t, fl=0.80, shake=0.05 * math.exp(-max(0.0, b - 0.3) * 4) * (b > 0.3)); big(s, k=g, hat=0.0); A(s, stick3d(6.0, -5.6, 0.25, pose('cheer', t), t), henry(t, talk(t), 1.0, -0.2, 1.2)); return s
def n_card(u, b, t):                     # knock, knock: his leg
    s = town_(lerp((4.7, 1.3, -7.4), (5.0, 1.4, -7.9), u), (6.4, 1.6, -11.4), t, fl=0.86); big(s, hat=0.0); k = 0.25 * max(0.0, math.sin(t * 13)); s['props'] = [(8.3, 0.0, -10.4, 1, 0.4, 2.4, 0.0), (8.5, 0.96, -10.5, 1, -0.2, 1.7, 0.0)]
    A(s, stick3d(5.5, -11.0, 0.9, dict(pose('stand', t), aL=(1.1 + k, 0.3, 1.6 - k, 0.1)), t), henry(t, talk(t), 0.9, 0.2, 1.05, (0.3, 0))); return s
def n_andrew(u, b, t):                   # Andrew at the ladder
    s = town_(lerp((8.4, 0.9, -3.6), (8.0, 1.0, -4.2), u), lerp((7.0, 2.7, -9.0), (7.0, 3.4, -9.5), u), t, fl=0.80); big(s, hat=0.0); w = 0.05 * math.sin(t * 7)
    C(s, stick3d(6.25, -8.5, 0.35, dict(pose('stand', t), aL=(1.35, 0.35, 1.9, 0.0), aR=(0.9, 0.2, 1.7, -0.5), lean=0.05), t), folk(2, t, 0.3, 0.9, -0.3, 1.15)); s['labels'] = [sign((6.2, 3.0, -8.5), 'ANDREW', '#2f7cf6', b * 8, 1.6)]
    return h_over(s, lambda c: ladder(c, s, (7.75, 0.0, -8.1), (7.6 + w, 8.4, -10.7)))
HY = 9.42
def n_paint(u, b, t):                    # Sarah and Didem stand on the brim and paint the hat yellow
    s = town_(lerp((9.4, 10.6, -5.4), (8.4, 10.8, -6.0), u), (7.0, 9.75, -11.6), t, fl=0.92); big(s, hat=ez((b - 0.2) / max(0.6, at("and he's taller") - at('sarah') - 0.5)))
    for x, i, f, nm, col in ((6.3, 1, 0.75, 'SARAH', '#d6246e'), (7.7, 3, -0.75, 'DIDEM', '#8e44ad')):
        w = 0.5 * math.sin(t * 11 + i); J = lift(stick3d(x, -10.75, f, dict(pose('stand', t), aL=(0.3, 1.5, 0.4 + w, 2.3), aR=(0.3, 1.5, 0.4 - w, 2.3)), t, s=0.62), y=HY); C(s, J, folk(i, t, 0.3, 1.0, -0.2, 1.1)); s.setdefault('labels', []).append(sign((x + (x - 7.0) * 0.5, HY + 1.75, -10.75), nm, col, b * 8, 1.5))
    return s
def n_tall(u, b, t):                     # taller than the town hall
    s = town_(lerp((5.6, 6.6, 5.4), (6.0, 6.0, 4.0), u), (10.2, 4.4, -13.0), t, fl=0.74); big(s); A(s, stick3d(6.2, -8.6, 0.0, pose('cheer', t), t), henry(t, talk(t), 1.0, -0.2, 1.15)); return s
def n_dark(u, b, t):                     # out of the portal
    z = -12.6 + 1.7 * b; s = town_(lerp((2.6, 1.0, -5.4), (1.8, 1.25, -5.0), u), (0.2, 1.8, z), t, night=0.88 * ez(b / 0.35 + 0.3), portal=1.0, fl=0.9); B(s, stick3d(0.2, z, 0.15, walk(1.7 * b, pose('stand', t), 1.7), t), insta(t, 0, 1.0, 1.0, 0.7, (0.7 * math.sin(t * 3), 0))); return s
IX, IZ = 6.6, -7.6
def n_l1(u, b, t):                       # something is in front of him
    k = ez((b - 0.35) / 0.4); s = town_(lerp((7.0, 1.2, -10.7), (6.95, 1.25, -10.2), u), (IX, 1.75, IZ), t, night=0.6, fl=0.92); B(s, stick3d(IX, IZ, math.pi - 0.1, dict(pose('stand', t), tilt=-0.35 * k), t), insta(t, 0, 0.6 - 0.9 * k, 0.8 - 1.2 * k, 0.8 + 0.4 * k, (0, 0.9 * k))); return s
def n_l2(u, b, t): return big(town_((7.3, 0.9, -6.9), (7.0, 2.0 + 2.6 * ez(u), -12.6), t, night=0.6, fl=0.80))
def n_l3(u, b, t): return big(town_((7.2, 1.0, -6.3), (7.0, 5.2 + 2.2 * out(u * 1.5), -12.6), t, night=0.6, fl=0.86, shake=0.012), look=(0, -0.9))
def n_oh(u, b, t):                       # very small
    s = town_(lerp((6.75, 1.35, -10.4), (6.7, 1.5, -10.0), u), (IX, 1.76, IZ), t, night=0.5, fl=0.98); B(s, stick3d(IX, IZ, math.pi, dict(pose('stand', t), tilt=-0.3, bob=0.012 * math.sin(t * 40)), t), insta(t, talk(t, 'ig'), -0.6, -1.0, 1.33, (0, 0.9))); return s
def n_down(u, b, t):                     # from the hat of the giant: a dot with a pink cap
    s = town_(lerp((10.1, 10.9, -13.6), (9.9, 10.4, -13.2), u), (7.7, 1.6, -6.6), t, night=0.5, fl=0.95); big(s); B(s, stick3d(8.0, -6.4, math.pi - 0.2, pose('shock', t), t), insta(t, talk(t, 'ig'), -0.8, -1.0, 1.33, (0, 1))); return s
def n_run(u, b, t):                      # home!
    d = 5.2 * b; s = town_(lerp((3.6, 1.7, -4.4), (2.7, 1.8, -5.0), u), (0.8, 2.2, -12.5), t, night=0.55, portal=1.0, fl=0.80); z = -7.9 - d
    if z > PZ + 0.1: B(s, stick3d(1.6 - 0.3 * d, z, math.pi + 0.28, dict(walk(d, pose('stand', t), 3.6), aL=(0.2, 2.5, 0.1, 2.8 + 0.3 * math.sin(t * 20)), aR=(0.2, 2.5, 0.1, 2.8 - 0.3 * math.sin(t * 20))), t), insta(t, 0.8, -0.8, -1.0, 1.33))
    return s
def n_work(u, b, t):
    s = town_(lerp((7.9, 0.6, -2.4), (7.5, 0.7, -3.0), u), (7.0, 4.0, -11.0), t, night=0.2, fl=0.75); big(s); A(s, stick3d(7.0, -6.9, 0.0, pose('cheer', t), t), henry(t, max(0.5, talk(t)), 1.0, -0.2, 1.15)); return s
def n_box(u, b, t):                      # he cannot stop laughing, leaning on a box
    s = town_(lerp((6.3, 1.4, -4.8), (6.7, 1.6, -5.4), u), (6.9, 1.62, -8.0), t, fl=0.95); s['props'] = [(7.95, 0.0, -8.0, 1, 0.3, 2.7, 0.0)]; A(s, stick3d(6.8, -8.0, 0.0, dict(pose('hips', t), lean=-0.1 + 0.05 * math.sin(t * 16), tilt=0.12 * math.sin(t * 5)), t), henry(t, max(0.35, talk(t)), 1.0, -0.4, 0.55)); return s
T_B, T_R = at("and i'll build"), at('right next to')
def n_sub(u, b, t):                      # your house
    s = town_(lerp((8.9, 1.7, -3.7), (8.0, 1.75, -4.5), u), lerp((6.2, 1.75, -8.6), (5.6, 1.8, -8.6), u), t, fl=0.90); big(s); g = grow(t, T_B + 0.3); s['houses'] = s['houses'] + ([(SPOT[0], SPOT[1], 0.95 * g, 5)] if g > 0 else [])
    A(s, stick3d(7.0, -7.6, 0.42, mix(pose('talk', t), pose('present', t), ez((t - T_B) / 0.3)), t), henry(t, talk(t), 0.8, -0.1, 1.08)); s['labels'] = [sign((SPOT[0], 3.8, SPOT[1]), 'YOUR NAME', '#27ae60', (g - 0.6) * 4, 1.5)]; return s
def n_next(u, b, t):                     # the small house and the big guy
    s = town_(lerp((5.2, 1.0, 0.6), (5.0, 1.2, 0.0), u), (5.5, 4.6, -11.5), t, fl=0.78); big(s); s['houses'] = s['houses'] + [(SPOT[0], SPOT[1], 0.95, 5)]; s['labels'] = [sign((SPOT[0], 3.6, SPOT[1]), 'YOUR NAME', '#27ae60', 1.0, 1.5)]; return s
def n_morn(u, b, t):
    z = -5.4 + 0.9 * b; s = town_(lerp((7.7, 1.5, z + 3.4), (7.4, 1.65, z + 3.0), u), (7.0, 1.72, z), t, night=0.25, fl=0.92); big(s); A(s, stick3d(7.0, z, 0.0, walk(0.9 * b, pose('stand', t), 1.0), t), henry(t, talk(t), 0.6, -0.2, 0.9)); return s
CW = ((7.9, 1.9, 1.6), (7.7, 1.75, 0.9))
def n_wave(u, b, t):                     # over his shoulder: he waves, the big guy stands there
    s = town_(lerp(*CW, u), (6.9, 4.3, -11.0), t, night=0.3, fl=0.78); big(s); A(s, stick3d(6.45, -2.6, math.pi, pose('wave', t), t), henry(t)); return s
def n_made(u, b, t):                     # just a painted face
    return big(town_(lerp((7.5, 7.0, -4.8), (7.15, 7.8, -6.2), u), (7.0, 8.45, -12.0), t, night=0.4, fl=0.86))
T_W = at('waved back')
def n_last(u, b, t):                     # ...and the arm goes up
    k = ez((t - T_W + 0.45) / 0.55); w = math.sin(max(0.0, t - T_W - 0.05) * 9); st = dict(pose('stand', 0.0), aL=(0.0, 0.42, 0.05, 0.3), aR=(0.0, 0.42, 0.05, 0.3), lL=(0.0, 0.14, 0.0, 0.1), lR=(0.0, 0.14, 0.0, 0.1)); up = dict(st, aR=(0.2, 2.15, 0.15, 2.75 + 0.35 * w), tilt=0.1)
    s = town_(lerp((7.7, 1.75, 1.6), (7.5, 1.6, 0.9), u), (6.6, 4.7, -11.0), t, night=0.3 + 0.45 * k, fl=0.76, shake=0.03 * k); big(s, mix(st, up, k), look=(0, -1.0 * k), smile=0.9 + 0.1 * k); A(s, stick3d(6.45, -2.6, math.pi, mix(pose('wave', 0.0), pose('shock', t), ez((t - T_W - 0.1) / 0.2)), t), henry(t)); return s

g_ = 0.04
SHOTS = hook_shots() + [(a - g_, f, w) for a, f, w in ((at('but he got'), n_catch, 0), (at('so i need'), n_guard, 1), (at('a big one'), n_abig, 0), (at('so i build'), n_build, 1), (at('out of cardboard'), n_card, 1), (at('andrew holds'), n_andrew, 1), (at('sarah'), n_paint, 1), (at("and he's taller"), n_tall, 1), (at('and it gets dark'), n_dark, 1), (at('and he looks'), n_l1, 1),
         (at('and up'), n_l2, 0), (at('and up', 1), n_l3, 0), (T_I, n_oh, 0), (at('big', 1), n_down, 0), (at('and he runs home'), n_run, 1), (at('it worked'), n_work, 1), (at("he's scared"), n_box, 0), (at('so subscribe'), n_sub, 1), (T_R, n_next, 1), (at('because this morning'), n_morn, 1), (at('and i wave'), n_wave, 0), (at("he's made of"), n_made, 0), (at('and he just'), n_last, 0))]
SHOTS.sort(key=lambda x: x[0])
S = {f.__name__: a for a, f, _ in SHOTS}
FX = hook_fx() + [("pop", at('eighty-seven') + 0.05, 0.5), ("ding", S['n_abig'], 0.4), ("riser", S['n_build'], 0.5), ("boom", S['n_build'] + 0.75, 0.9), ("knock", S['n_card'] + 0.15, 0.7), ("knock", S['n_card'] + 0.6, 0.7), ("creak", S['n_andrew'] + 0.2, 0.45), ("pop", S['n_andrew'] + 0.1, 0.5), ("pop", S['n_paint'] + 0.1, 0.5), ("ding", S['n_tall'] + 0.2, 0.6), ("heartbeat", S['n_dark'], 0.8), ("boom", S['n_l1'] + 0.4, 0.5), ("boom", S['n_l2'], 0.7), ("boom", S['n_l3'], 1.0),
      ("boing", S['n_down'], 0.4), ("whoosh", S['n_run'] + 0.7, 0.6), ("ding", S['n_work'], 0.6), ("boing", S['n_box'], 0.35), ("pop", T_B + 0.35, 0.6), ("ding", T_B + 0.75, 0.5), ("heartbeat", S['n_morn'], 0.5), ("riser", S['n_made'], 0.5), ("creak", T_W - 0.5, 0.9), ("boom", T_W, 1.0)]
hud.steps = [(0.0, None)]
STORY = story(SHOTS, FX, 'town3d_story_2026_12_29', lambda x: 1 if x < at('so he snuck') or S['n_guard'] <= x < S['n_dark'] or S['n_work'] <= x < S['n_morn'] else 2)
if __name__ == '__main__': X_ = [x for x in SHOTS if x[1].__name__.startswith('n_')]; Z_ = [min([s[0] for s in SHOTS if s[0] > a] + [END]) for a, _, _ in X_]; print(','.join(str(int(30 * (a + (z - a) * k))) for (a, _, _), z in zip(X_, Z_) for k in (0.35, 0.85)), END, len(SHOTS))
