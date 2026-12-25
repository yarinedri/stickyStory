# The opening of every YouTube-town video (user, 2026-12-25, replaces "In this town, every new subscriber adds a house"):
# "Hey, I'm Henry. And that guy? That's also Henry." -> the rivalry with Instagram Henry in the first seconds, the rule
# (1 subscriber = 1 house), today's score, and the story so far in one sentence. About 17-20 seconds.
# Use: set NARRATION, `from rivalry_hook import *`, then SHOTS = hook_shots() + [...], FX = hook_fx() + [...]. The narration must contain
# the phrases below. IG is read from state/town3d_ig.json (last day), YT from the state file: they must match the spoken numbers.
from story_kit import *
IG = json.load(open(os.path.join(HERE, '..', 'state', 'town3d_ig.json'), encoding='utf-8'))['days'][-1]['subscribers']; YT = TODAY['subscribers']
IGC, YTC = "#d6246e", "#e62117"; SPOT = (3.4, -10.6); H_ALL = list(D.LOT_ORDER)
def h_town(s, n, yt=True, pops=None):    # exactly n houses, and only the buildings that town really has
    s['houses'] = [(x, z, 1.0 if pops is None else pops(i), i) for i, (x, z) in enumerate(H_ALL[:n])]; s['build'] = dict(park=1.0 * (n >= 50), school=1.0 * (n >= 100), townhall=1.0 * (yt and n >= 250)); return s
def h_over(s, f):
    prev = s.get('overlay'); s['overlay'] = lambda c, q, b, t: (prev(c, q, b, t) if prev else None, f(c)); return s
def h_tag(c, x, y, txt, col, sz=44, k=1.0):
    w = 40 + len(txt) * sz * 0.64; c.save(); c.translate(x, y); c.scale(k, k); E.rrect(c, -w / 2, -42, w, 84, 42); E.src(c, "#ffffff"); c.fill(); E.rrect(c, -w / 2 + 5, -37, w - 10, 74, 37); E.src(c, col); c.fill(); E.text(c, txt, 0, 0, sz, "#ffffff"); c.restore()

def h_hey(u, b, t):                      # right at us, waving
    s = h_town(sc(lerp((7.5, 1.45, -4.9), (7.1, 1.7, -5.75), out(u) * .7 + .3 * u), (7.0, 1.72, -8.0), t=t, fl=1.0), YT)
    A(s, stick3d(7.0, -8.0, 0.05, pose('wave', t), t), henry(t, talk(t), 0.9, -0.3, 1.1)); return s
def h_that(u, b, t):                     # the camera slides off him: somebody stands behind his shoulder
    s = h_town(sc(lerp((8.6, 1.6, -4.3), (6.6, 1.65, -4.5), ez(u)), lerp((7.6, 1.7, -8.0), (6.5, 1.65, -8.6), ez(u)), t=t, fl=0.95), YT)
    A(s, stick3d(7.7, -7.5, 0.1, mix(pose('stand', t), dict(pose('stand', t), aR=(0.3, 1.35, 0.35, 1.45)), ez(b / 0.3)), t), henry(t, talk(t), -0.4, 0.5, 0.95, (-0.9, 0)))
    B(s, stick3d(5.75, -9.0, 0.2, pose('wave' if b > 0.7 else 'hips', t), t), insta(t, 0, 1.0, 0.6, 0.9, (0.3, 0))); return s
def h_better(u, b, t):                   # his answer
    s = h_town(sc(lerp((6.4, 1.2, -5.2), (6.85, 1.6, -5.9), u), (7.0, 1.72, -8.0), t=t, fl=1.0), IG, False)
    B(s, stick3d(7.0, -8.0, -0.05, pose('hips', t), t), insta(t, talk(t, 'ig'), 0.9, 0.8, 0.8)); k = E.ease_out_back(min(1, max(0.01, (t - at('from instagram')) / 0.25))) if t > at('from instagram') else 0
    return h_over(s, lambda c: h_tag(c, 540, 240, 'HENRY FROM INSTAGRAM', IGC, 46, k) if k else None)
def h_war(u, b, t):                      # nose to nose
    d = 0.95 - 0.27 * out(u); s = h_town(sc(lerp((6.9, 1.35, -3.6), (7.0, 1.55, -4.5), u), (7.0, 1.62, -8.0), night=0.35, t=t, fl=0.95, shake=0.03 * u), YT)
    A(s, stick3d(7 + d, -8.0, -1.25, pose('fists', t), t), henry(t, talk(t), -0.3, 1.0, 0.9, (-0.7, 0))); B(s, stick3d(7 - d, -8.0, 1.25, pose('fists', t), t), insta(t, 0, 0.3, 1.0, 0.8, (0.7, 0))); return s
def h_pop(s, b, at_, i): g = grow(b, at_); s['houses'] = s['houses'] + ([(SPOT[0], SPOT[1], 0.95 * g, i)] if g > 0 else [])
def h_mine(u, b, t):                     # the rule, my side
    s = h_town(sc(lerp((8.9, 1.7, -3.7), (8.1, 1.75, -4.4), u), lerp((6.2, 1.75, -8.6), (5.8, 1.8, -8.6), u), t=t, fl=0.96), YT); h_pop(s, b, max(0.1, at('i get a house') - at('every time you') + 0.1), 5)
    A(s, stick3d(7.0, -7.4, 0.42, mix(pose('present', t), pose('cheer', t), ez((t - at('i get a house') - 0.2) / 0.3)), t), henry(t, talk(t), 0.9, -0.3, 1.1)); return s
def h_his(u, b, t):                      # the rule, his side
    s = h_town(sc(lerp((8.9, 1.7, -3.7), (8.1, 1.75, -4.4), u), lerp((6.2, 1.75, -8.6), (5.8, 1.8, -8.6), u), t=t, fl=0.96), IG, False); h_pop(s, b, max(0.1, at('he gets one') - at('every time somebody') + 0.1), 2)
    B(s, stick3d(7.0, -7.4, 0.42, pose('hips', t), t), insta(t, 0, 1.0, 0.5, 0.9, (-0.7, 0))); return h_over(s, lambda c: E.rect(c, 0, 0, E.W, E.H, (0.95, 0.1, 0.5, 0.13)))
def h_score(u, b, t):                    # split screen: both towns from above with today's real numbers
    def far(n, yt): a = 0.14 - 0.1 * u; return h_town(sc((58 * math.sin(a), 92 - 8 * u, -8 + 58 * math.cos(a)), (0, 0, -8), t=t, fl=1.0, fog=FAR * 0.5, tmax=420.0), n, yt)
    r = far(YT, True); r['mix'] = dict(old=far(IG, False), x=540, edge=16.0); ku = E.ease_out_back(min(1, max(0.01, (t - at('and right now') - 0.15) / 0.3)))
    def ov(c):
        for x, n, w, col in ((270, IG, 'INSTAGRAM', IGC), (810, YT, 'YOUTUBE', YTC)): h_tag(c, x, 330, w, col, 42); E.text(c, str(n), x, 520, 190 * max(0.05, ku), "#ffffff", stroke="#000000", sw=22)
    return h_over(r, ov)
def h_win(u, b, t):
    s = h_town(sc(lerp((6.3, 0.8, -4.7), (6.8, 1.0, -5.1), u), (7.0, 1.85, -8.0), t=t, fl=0.95), YT); A(s, stick3d(7.0, -8.0, 0.0, pose('cheer', t), t), henry(t, max(0.5, talk(t)), 1.0, -0.2, 1.15)); return s
def h_snuck(u, b, t):                    # the story so far, one shot per event
    z = -12.4 + 1.9 * b; s = h_town(sc((7.9 - 0.6 * u, 0.8 + 0.4 * u, z + 4.9 - 1.0 * u), (7.0, 1.8, z), night=0.93, t=t, fl=1.05), YT); B(s, stick3d(7.0, z, 0.0, walk(1.9 * b, pose('stand', t), 1.9), t, s=1.15), hooded(0.85)); s['glow'] = (7.0, 0.3, z + 0.9, 0.5); return s
def h_rip(u, b, t):
    o = grow(b, 0.12, 0.8); s = h_town(sc(lerp((0.7, 1.1, -3.4), (0.1, 1.7, -4.3), u), (0.15, 2.75, -14.0), night=0.85, portal=max(0.0, o), t=t, fl=0.92, shake=0.1 * math.exp(-b * 2)), YT)
    B(s, stick3d(-0.6, -9.7, math.pi, pose('arms', t), t), insta(t)); return s
def h_500(u, b, t):
    s = h_town(sc(lerp((1.0, 2.0, -5.6), (0.2, 2.6, -8.6), u), (0.0, 2.9, -14.0), night=0.95, portal=1.0, eyes=0.15 + 0.75 * ez(b / 0.9), t=t, fl=0.95), YT); return s
def h_take(u, b, t):                     # his face in front of all the eyes
    s = h_town(sc(lerp((0.7, 1.55, -5.7), (0.35, 1.72, -6.5), u), (0.0, 1.9, -9.0), night=0.8, portal=1.0, eyes=0.85, t=t, fl=1.05), YT); B(s, stick3d(0.0, -8.8, 0.1, pose('hips', t), t), insta(t, 0, 1.0, 1.0, 0.75)); return s

def hook_shots():
    IG_LINES.append((at('the better one') - 0.05, at("and we're at war") - 0.05)); g = 0.04
    return [(0.0, h_hey, 0), (at('and that guy') - g, h_that, 1), (at('the better one') - g, h_better, 0), (at("and we're at war") - g, h_war, 1), (at('every time you') - g, h_mine, 1), (at('every time somebody') - g, h_his, 1), (at('and right now') - g, h_score, 0),
            (at("i'm winning") - g, h_win, 1), (at('so he snuck') - g, h_snuck, 1), (at('ripped open') - g, h_rip, 1), (at('and at five hundred') - g, h_500, 0), (at("he's coming") - g, h_take, 0)]
def hook_fx(): return [("pop", 0.1, 0.4), ("boing", at("that's also henry"), 0.35), ("ding", at('from instagram'), 0.4), ("boom", at("and we're at war") + 0.1, 0.9), ("pop", at('i get a house') + 0.1, 0.55), ("pop", at('he gets one') + 0.1, 0.55), ("boom", at('and right now') + 0.2, 0.5),
                       ("ding", at("i'm winning"), 0.6), ("heartbeat", at('so he snuck') + 0.1, 0.7), ("boom", at('ripped open') + 0.1, 0.9), ("riser", at('and at five hundred') - 0.1, 0.6), ("boom", at("he's coming"), 0.7)]
