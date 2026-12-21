# Why does everything look different? Starts exactly like the old videos (white stickman, robot voice, title boxes), then the portal tears
# open, the robot voice breaks, and a wave turns the whole town into the new style. (User, 2026-12-21.)
# Narration: narration/upgrade.wav (old Kokoro voice + stutter + the new voice). Run: ... town3d.py town3d_upgrade out.mp4
import os
os.environ['NARRATION'] = 'upgrade'
from story_kit import *
import town3d_henry_parts as OLD
from town_life import alive

M = json.load(open(os.path.join(HERE, '..', 'narration', 'upgrade_marks.json'))); T_STUT, T_BOOM = M['stutter'] + LEAD, M['boom'] + LEAD
HXY = (0.1, -8.0)                        # Henry stands in front of the empty lot; the portal opens behind him
def old(s): s = dict(s); s.pop('cast', None); return s                       # same picture, old characters
def oldhud(c): E.rrect(c, 640, 92, 400, 56, 14); E.src(c, (0.05, 0.05, 0.07, 0.85)); c.fill(); E.text(c, f"POPULATION: {TODAY['residents']}", 840, 120, 30, "#ffe600")
def glitch(c, t, k):                     # torn picture strips + colour noise
    q = c.get_target(); q.flush(); a = np.ndarray((E.H, q.get_stride() // 4, 4), np.uint8, buffer=q.get_data()); r = np.random.default_rng(int(t * 24))
    for _ in range(int(4 + 16 * k)):
        y, h = int(r.integers(0, E.H - 160)), int(r.integers(12, 150)); d = int(r.normal(0, 130 * k)); a[y:y + h, :, :3] = np.roll(a[y:y + h, :, :3], d, axis=1)
        if r.random() < 0.5: a[y:y + h, :, int(r.integers(0, 3))] = np.roll(a[y:y + h, :, int(r.integers(0, 3))], int(40 * k), axis=1)
    q.mark_dirty()
def titled(s, txt, b, extra=None):
    prev = s.get('overlay')
    def ov(c, q, bt, tt):
        if prev: prev(c, q, bt, tt)
        oldhud(c); E.draw_title(c, txt, b, y=330)
        if extra: extra(c)
    s['overlay'] = ov; return s

def o_welcome(u, b, t): s = OLD.s1(b, 1.9, t); return titled(s, "STICKY TOWN", b)
def o_street(u, b, t): s = alive(OLD.s_street, 'street')(b, 3.0, t); return titled(s, "1 SUBSCRIBER = 1 HOUSE", b)
def scene_boom(b, t, new):               # the same shot in both worlds
    o = grow(t, T_STUT + 0.25, 1.0); k = (t - T_STUT); s = sc((0.45, 1.8, -3.9 - 0.12 * k), (0.1, 2.0, -9.0), night=0.75 * ez((t - T_STUT) / 0.8), portal=max(0.0, o), t=t, fl=1.0, shake=0.05 * ez(k) + (0.16 * math.exp(-(t - T_BOOM) * 3) if t > T_BOOM else 0))
    if t < T_BOOM + 0.25: J = stick3d(HXY[0], HXY[1], 0.0, 'wave', t if t < T_STUT else T_STUT + 0.12 * ((t * 9) % 1))          # he hangs, like a stuck video
    else: J = stick3d(HXY[0], HXY[1], 0.0, mix(_w, pose('shock', t), ez((t - T_BOOM - 0.25) / 0.3)), t)
    A(s, J, henry(t, 0.5, -0.6, -1.0, 1.33)); return s
_w = pose('stand', 0)
def o_break(u, b, t):
    n = scene_boom(b, t, True)
    if t < T_BOOM: 
        s = old(n); k = ez((t - T_STUT) / 0.9); s['overlay'] = lambda c, q, bt, tt: (oldhud(c), E.draw_title(c, f"POPULATION: {TODAY['residents']}", b, y=330), glitch(c, t, k) if t > T_STUT else None); return s
    r = (t - T_BOOM) / 0.6; x, y = project(n, (PX, PR + 0.35, PZ))[:2]; n['mix'] = dict(old=old(n), circle=(x, y, 60 + 2300 * r ** 1.6), edge=70.0) if r < 1.05 else None; return n

def n_whoa(u, b, t):                     # he looks at himself
    s = sc(lerp((0.9, 1.7, -4.9), (0.45, 1.78, -5.7), u), (0.1, 1.68, -8.0), night=0.55, portal=1.0, t=t, fl=1.05)
    l = math.sin(t * 5); A(s, stick3d(0.1, -8.0, 0.1, dict(pose('stand', t), aL=(0.55, 0.45, 1.75, 0.15 + 0.25 * l), aR=(0.55, 0.45, 1.75, 0.15 - 0.25 * l), tilt=0.12), t), henry(t, talk(t), -0.2, -0.8, 1.2, (0.5 * math.sin(t * 2.5), -0.9))); return s
def n_voice(u, b, t):
    s = sc(lerp((0.55, 1.78, -5.6), (0.2, 1.82, -6.1), u), (0.1, 1.78, -8.0), night=0.5, portal=1.0, t=t, fl=1.15)
    A(s, stick3d(0.1, -8.0, 0.05, mix(pose('talk', t), pose('shrug', t), ez((b - 1.4) / 0.4)), t), henry(t, talk(t), -0.1, -0.7, 1.15)); return s
def n_face(u, b, t):                     # half old, half new: the same head
    s = sc((0.1 + 0.25 * math.sin(b * 1.3), 1.83, -5.95), (0.1, 1.8, -8.0), night=0.25, t=t, fl=1.15)
    A(s, stick3d(0.1, -8.0, 0.0, pose('stand', t), t), henry(t, talk(t), -0.6, 0.5, 1.2)); s['mix'] = dict(old=old(s), x=540 + 330 * math.sin(b * 2.4 - 0.4), edge=16.0)
    s['labels'] = []; s['overlay'] = lambda c, q, bt, tt: [(E.rrect(c, x - 130, 400, 260, 76, 38), E.src(c, cl), c.fill(), E.text(c, tx, x, 440, 42, "#ffffff")) for x, tx, cl in ((190, "BEFORE", "#555a66"), (890, "AFTER", "#e1306c"))]; return s
def n_brows(u, b, t):
    s = sc(lerp((0.3, 1.45, -5.9), (0.12, 1.4, -6.35), out(u)), (0.1, 1.84, -8.0), night=0.1, t=t, fl=1.15)
    A(s, stick3d(0.1, -8.0, 0.0, pose('hips', t), t), henry(t, talk(t), 0.8, 0.9 * math.sin(t * 17) if t > at("i've got eyebrows") + 0.45 else 0.0, 0.95)); return s
def n_hands(u, b, t):
    s = sc((0.1, 1.35, -4.9 - 0.3 * u), (0.1, 1.55, -8.0), t=t, fl=0.8); w = 0.35 * math.sin(t * 14); k = ez(b / 0.3)
    A(s, stick3d(0.1, -8.0, 0.0, mix(pose('stand', t), dict(pose('stand', t), aL=(1.25, 0.45, 1.55, 0.35 + w), aR=(1.25, 0.45, 1.55, 0.35 - w)), k), t), henry(t, talk(t), 1.0, -0.4, 1.25)); return s
def n_okay(u, b, t):                     # walks with us
    z = -6.9 + 1.0 * b; s = sc((7.6, 1.6, z + 3.5), (7.0, 1.6, z), t=t, fl=1.0); p = pose('talk', t); q = walk(1.0 * b, p, 1.0); q.update(aL=p['aL'], aR=p['aR']); A(s, stick3d(7.0, z, 0.1, q, t), henry(t, talk(t), 0.3, -0.1)); return s
T_OUT = at('something came out')
def wave_r(t, t0, d=1.0, p=1.7): return max(0.0, (t - t0) / d) ** p
def n_rip(u, b, t):                      # how it happened: still the old world, then the wave comes at us
    o = grow(b, 0.3, 0.9); s = sc(lerp((0.7, 1.2, -3.5), (0.1, 1.7, -4.3), u), (0.15, 2.75, -14.0), night=0.8, portal=max(0.0, o), t=t, fl=0.92, shake=0.1 * math.exp(-max(0, b - 0.3) * 2.0) if b > 0.3 else 0.0)
    B(s, stick3d(-0.95, -9.9, math.pi, mix(pose('stand', t), pose('arms', t), ez(b / 0.3)), t), insta(t)); A(s, stick3d(1.25, -8.6, math.pi + 0.55, pose('cover' if t > T_OUT else 'stand', t), t), henry(t, 0.5, -0.8, -1, 1.3))
    if t < T_OUT + 0.1: s = old(s); s['bcap'] = 1.0; return s
    r = wave_r(t, T_OUT + 0.1, 0.9); q = old(s); q['bcap'] = 1.0; x, y = project(s, (PX, PR + 0.35, PZ))[:2]; s['mix'] = dict(old=q, circle=(x, y, 2100 * r), edge=80.0) if 2100 * r < 2150 else None; return s
def n_house(u, b, t):                    # my house jumps
    g = 1.0 + 0.16 * math.exp(-max(0, b - 0.3) * 5) * math.sin((b - 0.3) * 22) if b > 0.3 else 1.0; s = sc(lerp((1.2, 2.2, 8.9), (-0.2, 2.0, 8.7), u), (-2.5, 1.9, 2.5), night=0.35, t=t, fl=0.85)
    s['houses'] = [(D.HOUSE0[0], D.HOUSE0[1], g, 0)] + s['houses'][1:]; r = (b - 0.1) / 0.6; q = dict(s, night=0.8); s['mix'] = dict(old=q, circle=(900, 300, 2300 * max(0, r)), edge=90.0) if r < 1 else None; return s
def n_folk(u, b, t):                     # the neighbours: old bodies, then faces
    s = sc(lerp((12.6, 1.5, -4.9), (14.2, 1.6, -4.7), u), (14.0, 1.6, -9.8), night=0.3, t=t, fl=0.95); r = (b - 0.12) / 0.55; k = r > 0.5
    for i, x in enumerate((13.0, 14.0, 15.0, 16.1)): C(s, stick3d(x, -9.4 - 0.3 * (i % 2), 0.05 * (i - 1), pose('shock' if k else 'stand', t + i * 0.3), t + i), folk(i, t, 0.6, -0.1, -0.8, 1.3))
    q = old(s); q['crowd'] = [(J, i) for i, (J, _) in enumerate(s['crowd'])]; s['mix'] = dict(old=q, circle=(-150, 900, 1500 * max(0, r)), edge=70.0) if r < 1 else None; return s
def n_town(u, b, t):                     # the ring runs over the whole town
    a = 0.5 - 0.25 * u; s = sc((34 * math.sin(a), 21, -12 + 36 * math.cos(a)), (0, 0, -9), portal=1.0, t=t, fl=0.95, fog=FAR * 2); q = dict(s, night=0.85); r = b / 0.95; x, y = project(s, (PX, 1.0, PZ))[:2]
    s['mix'] = dict(old=q, circle=(x, y, 1700 * r ** 1.4), edge=60.0) if r < 1 else None; return s
def n_amazing(u, b, t):                  # and honestly? group picture
    k = t > at('we look amazing') - 0.05; s = sc(lerp((12.9, 1.0, -4.5), (14.6, 1.25, -4.4), u), (14.0, 1.85, -10.2), t=t, fl=0.86, overlay=OLD.confetti(at('we look amazing') - at("and honestly") - 0.4))
    A(s, stick3d(14.0, -8.7, 0.0, pose('hips' if k else 'talk', t), t), henry(t, talk(t), 0.8, 0.5 if k else -0.1, 0.8 if k else 1.0))
    for i, x in enumerate((12.75, 15.25, 11.9, 16.1)): C(s, stick3d(x, -9.7 - 0.35 * (i > 1), 0.12 * (1 if x < 14 else -1), pose('cheer' if k else 'stand', t + i * 0.21), t + i), folk(i, t, 0.7 * k, 1.0))
    return s
def n_scares(u, b, t):                   # the light goes out
    s = sc(lerp((7.9, 1.75, -4.6), (7.45, 1.82, -5.4), u), (6.75, 1.78, -8.0), night=0.88 * ez(b / 0.7), portal=1.0, eyes=0.35 * ez((b - 0.6) / 0.8), t=t, fl=1.05)
    A(s, stick3d(7.0, -7.7, 0.25, pose('talk', t), t), henry(t, talk(t), -0.5, -0.85, 1.12, (-0.5 * ez((b - 0.8) / 0.5), 0))); return s
def n_second(u, b, t):                   # alone in front of it
    s = sc(lerp((-2.4, 1.0, -4.4), (-0.4, 1.7, -5.0), u), (0.1, 2.6, -14.0), night=0.95, portal=1.0, eyes=0.25 + 0.4 * u, t=t, fl=0.92); A(s, stick3d(0.3, -8.9, math.pi, pose('fists', t), t), henry(t)); return s
def n_500(u, b, t):
    s = sc(lerp((-2.0, 0.8, -5.6), (-0.6, 1.4, -6.4), u), (0.0, 3.3, -14.0), night=0.97, portal=1.0, pr=PR * (1 + 0.5 * ez(u)), eyes=0.88, t=t, fl=0.85, shake=0.03 + 0.05 * u); return s
GAG = (3.4, -10.6)
def n_you(u, b, t):
    g = grow(b, max(0.1, at('tell me your name') - at('so subscribe') - 0.05)); s = sc(lerp((8.9, 1.7, -3.7), (8.1, 1.75, -4.4), u), lerp((6.4, 1.75, -8.6), (6.0, 1.8, -8.6), u), night=0.42, portal=1.0, eyes=0.5, t=t, fl=0.98, extra=[(GAG[0], GAG[1], 0.95 * g, 5)] if g > 0 else None)
    A(s, stick3d(7.0, -7.4, 0.42, pose('talk', t), t), henry(t, talk(t), 0.3, -0.2, 1.08)); s['labels'] = [sign((GAG[0], 3.7, GAG[1]), 'YOUR NAME', '#27ae60', (g - 0.6) * 4, 1.5)]; return s
def n_side(u, b, t):
    k = out(b / 0.7); s = sc(lerp((13.1, 0.8, -4.9), (13.9, 1.1, -5.6), u), (14.0, 1.75, -9.6), night=0.35, t=t, fl=0.92)
    A(s, stick3d(14.0, -8.8, -0.05, pose('fists', t), t), henry(t, talk(t), -0.2, 0.9, 0.95)); crowd5(s, t, -10.4 + 0.7 * k, (12.75, 15.25, 11.7, 16.3), 'fists', -0.3, 0.0, 0.9); return s

SHOTS = [(0.0, o_welcome, 0), (at('here every') - 0.04, o_street, 0), (at('look how big') - 0.04, o_break, 0), (at('whoa') - 0.03, n_whoa, 0), (at('is that my voice') - 0.04, n_voice, 0), (at('and why did') - 0.04, n_face, 0),
         (at('look at this') - 0.04, n_brows, 1), (at("i've got hands") - 0.04, n_hands, 0), (at('okay') - 0.04, n_okay, 1), (at('when instagram henry') - 0.04, n_rip, 1), (at('it hit my house') - 0.05, n_house, 1), (at('it hit my neighbors') - 0.05, n_folk, 1),
         (at('it hit the whole') - 0.05, n_town, 1), (at('and honestly') - 0.12, n_amazing, 1)]
SHOTS += [(at("but here's the part") - 0.04, n_scares, 0), (at('if that thing') - 0.04, n_second, 0), (at("what's it gonna") - 0.04, n_500, 0), (at('so subscribe') - 0.04, n_you, 1), (at('i need to know') - 0.04, n_side, 1)]
BND = [s[0] for s in SHOTS] + [END]
B2 = [s[0] for s in SHOTS]
FX = [("pop", 0.1, 0.4), ("whoosh", B2[1], 0.4), ("ding", B2[2] + 0.1, 0.3), ("buzz", T_STUT + 0.1, 0.8), ("riser", T_STUT - 0.2, 0.9), ("boom", T_BOOM - 0.02, 1.1), ("whoosh", T_BOOM, 1.0), ("boing", B2[5] + 0.1, 0.35), ("pop", at("i've got eyebrows") + 0.4, 0.4), ("pop", B2[7] + 0.1, 0.5),
      ("boom", B2[9] + 0.3, 0.8), ("whoosh", T_OUT, 1.0), ("boing", B2[10] + 0.3, 0.4), ("pop", B2[11] + 0.35, 0.5), ("whoosh", B2[12] + 0.05, 0.9), ("ding", at('we look amazing'), 0.5), ("heartbeat", B2[14], 0.8), ("hiss", B2[15], 0.4), ("riser", B2[16] - 0.2, 0.7), ("boom", B2[16] + 0.1, 0.7),
      ("pop", at('tell me your name'), 0.5), ("boom", B2[18], 0.6)]
def tens(x): return 0 if x < T_STUT or B2[13] <= x < B2[14] else 1 if B2[4] <= x < B2[9] or x >= B2[17] else 2
STORY = story(SHOTS, FX, 'town3d_upgrade', tens)
