# The INSTAGRAM TOWN in the house style (user, 2026-12-25: "the same atmosphere, from Instagram's angle").
# Here the pink Henry is the hero and tells the story (voice: Evan), the red Henry from YouTube is the rival (voice: Dylan).
# Opening: "Hey, I'm Henry. The one from Instagram. And that guy? He says he's Henry too." -> the war, 1 follower = 1 house, today's real score.
# Use: STICKY_STATE must be the Instagram state file; set NARRATION; from ig_hook import *; SHOTS = hook_shots() + [...]; FX = hook_fx() + [...].
# The hooded stranger of THIS town is not decided: never hint in words who he is. Only 250 followers unmask him.
from story_kit import *
import town3d_henry_parts as OLD
assert STATE.get('platform') == 'instagram', 'run with STICKY_STATE=../state/town3d_ig.json'
IG = TODAY['subscribers']; YT = json.load(open(os.path.join(HERE, '..', 'state', 'town3d.json'), encoding='utf-8'))['days'][-1]['subscribers']
IGC, YTC = "#d6246e", "#e62117"; SPOT = (3.4, -10.6); H_ALL = list(D.LOT_ORDER)
def me(t, mouth=None, smile=0.3, brow=0.0, eye=1.0, look=(0, 0)): return dict(insta(t, talk(t) if mouth is None else mouth, smile, brow, eye, look))
def rival(t, mouth=0.0, smile=0.3, brow=0.0, eye=1.0, look=(0, 0)): return henry(t, mouth, smile, brow, eye, look)
def town(s, n=None, mine=True, pops=None):   # exactly n houses and only the buildings that town really has
    n = n or (IG if mine else YT); s['houses'] = [(x, z, 1.0 if pops is None else pops(i), i) for i, (x, z) in enumerate(H_ALL[:n])]
    s['build'] = dict(park=1.0 * (n >= 50), school=1.0 * (n >= 100), townhall=1.0 * (n >= 250)); return s
def over(s, f):
    prev = s.get('overlay'); s['overlay'] = lambda c, q, b, t: (prev(c, q, b, t) if prev else None, f(c)); return s
def red(s): return over(s, lambda c: E.rect(c, 0, 0, E.W, E.H, (0.95, 0.12, 0.1, 0.11)))      # his town has a red light
def tag(c, x, y, txt, col, sz=44, k=1.0):
    w = 40 + len(txt) * sz * 0.64; c.save(); c.translate(x, y); c.scale(k, k); E.rrect(c, -w / 2, -42, w, 84, 42); E.src(c, "#ffffff"); c.fill(); E.rrect(c, -w / 2 + 5, -37, w - 10, 74, 37); E.src(c, col); c.fill(); E.text(c, txt, 0, 0, sz, "#ffffff"); c.restore()
def pp(t, a): return E.ease_out_back(min(1, max(0.01, (t - a) / 0.25))) if t > a else 0

def h_hey(u, b, t):
    s = town(sc(lerp((6.5, 1.45, -4.9), (6.9, 1.7, -5.75), out(u) * .7 + .3 * u), (7.0, 1.72, -8.0), t=t, fl=1.0))
    B(s, stick3d(7.0, -8.0, -0.05, pose('wave', t), t), me(t, None, 1.0, 0.2, 1.05)); k = pp(t, at('the one from instagram'))
    return over(s, lambda c: tag(c, 540, 240, 'HENRY FROM INSTAGRAM', IGC, 46, k) if k else None)
def h_that(u, b, t):
    s = town(sc(lerp((8.6, 1.6, -4.3), (6.6, 1.65, -4.5), ez(u)), lerp((7.6, 1.7, -8.0), (6.5, 1.65, -8.6), ez(u)), t=t, fl=0.95))
    B(s, stick3d(7.7, -7.5, 0.1, mix(pose('stand', t), dict(pose('stand', t), aR=(0.3, 1.35, 0.35, 1.45)), ez(b / 0.3)), t), me(t, None, -0.4, 0.6, 0.95, (-0.9, 0)))
    A(s, stick3d(5.75, -9.0, 0.2, pose('wave' if b > 0.7 else 'hips', t), t), rival(t, 0, 0.9, 0.0, 1.0, (0.3, 0))); return s
def h_rival(u, b, t):
    s = town(sc(lerp((6.4, 1.2, -5.2), (6.85, 1.6, -5.9), u), (7.0, 1.72, -8.0), t=t, fl=1.0), mine=False)
    A(s, stick3d(7.0, -8.0, -0.05, pose('talk', t), t), rival(t, talk(t, 'ig'), 0.2, 0.7, 1.15)); k = pp(t, at('from youtube')); return over(red(s), lambda c: tag(c, 540, 240, 'HENRY FROM YOUTUBE', YTC, 46, k) if k else None)
def h_war(u, b, t):
    d = 0.95 - 0.27 * out(u); s = town(sc(lerp((6.9, 1.35, -3.6), (7.0, 1.55, -4.5), u), (7.0, 1.62, -8.0), night=0.35, t=t, fl=0.95, shake=0.03 * u))
    B(s, stick3d(7 + d, -8.0, -1.25, pose('fists', t), t), me(t, None, -0.3, 1.0, 0.9, (-0.7, 0))); A(s, stick3d(7 - d, -8.0, 1.25, pose('fists', t), t), rival(t, 0, -0.2, 1.0, 0.9, (0.7, 0))); return s
def newhouse(s, b, at_, i): g = grow(b, at_); s['houses'] = s['houses'] + ([(SPOT[0], SPOT[1], 0.95 * g, i)] if g > 0 else []); return g
def h_mine(u, b, t):
    s = town(sc(lerp((8.9, 1.7, -3.7), (8.1, 1.75, -4.4), u), lerp((6.2, 1.75, -8.6), (5.8, 1.8, -8.6), u), t=t, fl=0.96)); newhouse(s, b, max(0.1, at('i get a house') - at('every time you') + 0.1), 2)
    B(s, stick3d(7.0, -7.4, 0.42, mix(pose('present', t), pose('cheer', t), ez((t - at('i get a house') - 0.2) / 0.3)), t), me(t, None, 1.0, 0.1, 1.05)); return s
def h_his(u, b, t):
    s = town(sc(lerp((8.9, 1.7, -3.7), (8.1, 1.75, -4.4), u), lerp((6.2, 1.75, -8.6), (5.8, 1.8, -8.6), u), t=t, fl=0.96), mine=False); newhouse(s, b, max(0.1, at('he gets one') - at('every time somebody') + 0.1), 5)
    A(s, stick3d(7.0, -7.4, 0.42, pose('cheer' if t > at('he gets one') else 'hips', t), t), rival(t, 0, 1.0, 0.3, 0.95, (-0.6, 0))); return red(s)
def h_score(u, b, t):
    def far(mine): a = 0.14 - 0.1 * u; return town(sc((58 * math.sin(a), 92 - 8 * u, -8 + 58 * math.cos(a)), (0, 0, -8), t=t, fl=1.0, fog=FAR * 0.5, tmax=420.0), mine=mine)
    r = far(False); r['mix'] = dict(old=far(True), x=540, edge=16.0); ku = pp(t, at('and right now') + 0.12)
    def ov(c):
        for x, n, w, col in ((270, IG, 'INSTAGRAM', IGC), (810, YT, 'YOUTUBE', YTC)): tag(c, x, 330, w, col, 42); E.text(c, str(n), x, 520, 190 * max(0.05, ku), "#ffffff", stroke="#000000", sw=22)
    return over(r, ov)
def h_losing(u, b, t):                   # an honest close-up
    s = town(sc(lerp((6.5, 1.6, -5.2), (6.85, 1.72, -6.0), out(u)), (7.0, 1.76, -8.0), t=t, fl=1.0)); B(s, stick3d(7.0, -8.0, 0.0, mix(pose('shock', t), pose('sad', t), ez((b - 0.7) / 0.4)), t), me(t, None, -0.9, -0.9, 1.25)); return s

def hook_shots(losing="i'm losing"):
    IG_LINES.append((at('because i am') - 0.05, at("and we're at war") - 0.05)); g = 0.04       # the rival's line
    return [(0.0, h_hey, 0), (at('and that guy') - g, h_that, 1), (at('because i am') - g, h_rival, 1), (at("and we're at war") - g, h_war, 1), (at('every time you') - g, h_mine, 1), (at('every time somebody') - g, h_his, 1), (at('and right now') - g, h_score, 0), (at(losing) - g, h_losing, 1)]
def hook_fx(losing="i'm losing"): return [("pop", 0.1, 0.4), ("ding", at('the one from instagram'), 0.35), ("boing", at("he says"), 0.35), ("boom", at("and we're at war") + 0.1, 0.9), ("pop", at('i get a house') + 0.1, 0.55), ("pop", at('he gets one') + 0.1, 0.55), ("boom", at('and right now') + 0.2, 0.5), ("boing", at(losing), 0.4)]
