# "Gravity, off" (Instagram town, 2026-12-30): Gabriel (v3r1m3n, a real neighbour) wrote "can I be a hacker who can control reality" under the reveal reel.
# He types night, day, gravity off: Alfie, Megan and Levi (new neighbours, real names from the comments) and Henry float away and fall down again.
# Then he closes all the eyes in the portal... and somebody answers on his screen: they are typing back. What is in there stays open until 500 (ask the user).
# Run: STICKY_STATE=../state/town3d_ig.json SSAA=2 FPS=60 python town3d.py town3d_ig_story_2026_12_30 out.mp4 [frame list]
import os
os.environ['NARRATION'] = 'ig_story_2026-12-30'
from ig_hook import *
assert (IG, YT) == (340, 391), 'the narration says 340 to 391'
HCK = L((0.86, 0.62, 0.45), (0.07, 0.08, 0.10), (0.12, 0.13, 0.17), (0.10, 0.72, 0.32), (0.2, 0.9, 0.4))
def gab(t, mouth=0.0, smile=0.6, brow=0.2, eye=0.95, look=(0, 0)): return dict(cols=HCK, hair=0, ex=(mouth, smile, brow, eye * blink(t, 3)), look=look)
def tw(cam, tgt, t, **k): return town(sc(cam, tgt, t=t, **k))
def lift(J, y, x=0.0): return [np.array(q) + np.array([x, y, 0.0]) for q in J[:13]] + [J[13]]
GX, GZ = 7.0, -8.6; DZ_ = 0.62                                    # Gabriel; his desk (a box) stands DZ_ in front of him
def desk(s, x=GX, z=GZ, h=math.pi, scale=2.0): s['props'] = [(x, 0.0, z + DZ_, 1, 0.0, scale, 0.0), (x, 0.4 * scale + 0.005, z + DZ_, 8, h, 1.3, 0.0)]; return s
def typing(t, v=1.0): w = 0.13 * v; return dict(pose('stand', t), aL=(0.35, 0.1, 1.38 + w * math.sin(t * 27), -0.12), aR=(0.35, 0.1, 1.38 + w * math.sin(t * 31 + 1), -0.12), lean=0.10)
def term(c, txt, t, a, z, y=330, col="#5dff8f", cps=None, me_=True):   # the terminal: types txt between the seconds a and z
    k = pp(t, a - 0.25)
    if not k: return
    n = int(len(txt) * max(0.0, min(1.0, (t - a) / max(0.05, z - a)))); c.save(); c.translate(540, y); c.scale(k, k); E.rrect(c, -440, -120, 880, 240, 28); E.src(c, (0.02, 0.05, 0.04, 0.94)); c.fill_preserve(); E.src(c, col); c.set_line_width(6); c.stroke()
    for i, q in enumerate(("#ff5f56", "#ffbd2e", "#27c93f")): E.rrect(c, -405 + 42 * i, -95, 26, 26, 13); E.src(c, q); c.fill()
    s_ = ('> ' if me_ else '') + txt[:n] + ('_' if int(t * 5) % 2 or n < len(txt) else ' '); E.text(c, s_, 0, 25, 92 if len(txt) < 14 else 72, col); c.restore()

def g_have(u, b, t):                     # a secret weapon
    s = tw(lerp((6.6, 1.6, -5.1), (6.9, 1.72, -5.8), u), (7.0, 1.76, -8.0), t, fl=1.0); B(s, stick3d(7.0, -8.0, 0.0, mix(pose('talk', t), pose('hips', t), u), t), me(t, None, 0.8, 0.7, 0.9, (0.5 * math.sin(t * 4), 0))); return s
def g_gab(u, b, t):                      # Gabriel
    s = desk(tw(lerp((8.6, 1.0, -4.8), (7.9, 1.25, -5.2), u), (7.0, 1.5, -8.4), t, fl=0.88)); C(s, stick3d(GX, GZ, 0.0, mix(pose('stand', t), pose('wave', t), ez(b / 0.3)), t), gab(t, 0, 1.0, 0.0, 1.05)); s['labels'] = [sign((GX, 2.75, GZ), 'GABRIEL', '#1f9d4d', b * 8, 1.7)]; return s
def g_neigh(u, b, t):                    # me and my neighbour
    s = tw(lerp((7.3, 1.2, -4.0), (7.1, 1.4, -4.5), u), (7.0, 1.55, -8.2), t, fl=0.80); C(s, stick3d(7.55, -8.3, -0.15, pose('hips', t), t), gab(t, 0, 0.9)); B(s, stick3d(6.4, -8.2, 0.2, dict(pose('stand', t), aL=(0.3, 1.25, 0.3, 1.45)), t), me(t, None, 1.0, 0.0, 1.1)); return s
def g_ask(u, b, t):                      # can I be a hacker
    s = tw(lerp((5.0, 1.5, -5.0), (5.5, 1.6, -5.6), u), (7.0, 1.62, -8.2), t, fl=0.84); B(s, stick3d(6.35, -8.2, 0.9, pose('stand', t), t), me(t, 0, 0.2, -0.4, 1.1, (0.7, 0))); C(s, stick3d(7.65, -8.2, -0.75, pose('talk', t), t), gab(t, talk(t), 0.6, -0.2, 1.15, (-0.5, 0))); return s
def g_real(u, b, t):                     # his face, green light
    s = desk(tw(lerp((7.6, 1.5, -5.4), (7.25, 1.6, -6.0), u), (7.0, 1.72, -8.6), t, night=0.75 * ez(b / 0.6), fl=0.95)); C(s, stick3d(GX, GZ, 0.0, dict(pose('arms', t), lean=0.0), t), gab(t, talk(t), 1.0, 0.8, 0.95)); return over(s, lambda c: E.rect(c, 0, 0, E.W, E.H, (0.1, 1.0, 0.4, 0.10 * ez(b / 0.6))))
def g_sure(u, b, t):
    s = tw(lerp((6.5, 1.55, -5.2), (6.8, 1.7, -5.9), u), (7.0, 1.76, -8.0), t, fl=0.98); B(s, stick3d(7.0, -8.0, 0.0, mix(pose('stand', t), pose('shrug', t), ez((t - at('why not') + 0.1) / 0.2)), t), me(t, None, 0.9, -0.5, 1.1)); return s
T_N, T_IN, T_D, T_ID, T_GR, T_UP = at('night'), at("and it's night"), at('day'), at("and it's day"), at('gravity'), at('and everybody')
def types(u, b, t, txt, a, z, night=0.0, cam=0):
    s = desk(tw(*(((lerp((8.2, 1.35, -5.4), (7.8, 1.5, -5.9), u)), (7.0, 1.6, -8.4)) if cam == 0 else ((lerp((5.7, 1.2, -5.5), (6.2, 1.4, -5.9), u)), (7.0, 1.6, -8.4))), t, night=night, fl=0.84)); C(s, stick3d(GX, GZ, 0.0, typing(t), t), gab(t, 0, 0.5, 0.7, 0.9, (0, -0.8))); return over(s, lambda c: term(c, txt, t, a, z))
def g_tn(u, b, t): return types(u, b, t, 'NIGHT', T_N - 0.1, T_N + 0.35)
def g_night(u, b, t):                    # click: the light goes out
    k = ez((b - 0.12) / 0.15); a = 0.5 - 0.25 * u; return tw((3 + 24 * math.sin(a), 10 - 2 * u, 4 + 24 * math.cos(a)), (0, 1.5, -2), t, night=0.95 * k, fl=0.80, fog=FAR)
def g_td(u, b, t): return types(u, b, t, 'DAY', T_D - 0.1, T_D + 0.25, 0.9, 1)
def g_day(u, b, t):                      # click: the light comes back, right in his eyes
    k = ez((b - 0.12) / 0.15); s = tw(lerp((6.6, 1.5, -5.0), (6.8, 1.6, -5.5), u), (7.0, 1.72, -8.0), t, night=0.95 * (1 - k), fl=0.95); B(s, stick3d(7.0, -8.0, 0.0, mix(pose('stand', t), pose('cover', t), 0.8 * k), t), me(t, None, 0.6, -0.4, 0.45 if k > 0.5 else 1.3)); return over(s, lambda c: E.rect(c, 0, 0, E.W, E.H, (1, 1, 0.9, 0.7 * math.exp(-max(0, b - 0.15) * 7) * (k > 0))))
def g_tg(u, b, t): return types(u, b, t, 'GRAVITY OFF', T_GR - 0.35, at('off') + 0.2)
FLT = lambda t, i: dict(pose('stand', t), aL=(0.3 * math.sin(t * 5 + i), 1.6 + 0.3 * math.sin(t * 6 + i), 0.2, 1.9), aR=(-0.3 * math.sin(t * 5 + i), 1.6 + 0.3 * math.cos(t * 6 + i), 0.2, 1.9), lL=(0.45 * math.sin(t * 5 + i), 0.25, -0.5, 0.2), lR=(-0.45 * math.sin(t * 5 + i), 0.25, -0.5, 0.2), lean=0.25 * math.sin(t * 2 + i))
def g_up(u, b, t):                       # everybody goes up
    k = max(0.0, b - 0.25); s = tw(lerp((7.2, 0.8, -2.6), (7.1, 0.6, -2.2), u), lerp((6.9, 1.5, -8.6), (6.9, 3.2, -8.6), ez(u)), t, fl=0.74)
    for i, (x, z, w) in enumerate(((5.5, -9.0, 0), (6.5, -9.6, 1), (7.6, -9.4, 2))): h = 1.5 * k * k * (1 + 0.2 * i); C(s, lift(stick3d(x, z, 0.2 * math.sin(t * 2 + i), mix(pose('stand', t), FLT(t, i), ez(k / 0.3)), t), h), folk(w, t, 0.8 * (k > 0), -0.4, -0.9, 1.3))
    s['props'] = [(8.7, 0.5 * k * k * 2, -8.8, 1, 0.6 + t, 2.0, 0.0)]; return s
def solo(u, b, t, nm, who, x, z, y, col, side):  # one of them against the sky, the town far below
    h = y + 1.6 * b; s = tw((x + side * 1.3 * (1 - 0.4 * u), h + 1.5, z + 3.7), (x, h + 1.35, z), t, fl=0.78); C(s, lift(stick3d(x, z, 0.5 * math.sin(t * 2.4) * side, FLT(t, who), t), h), folk(who, t, 0.9, -0.5, -0.9, 1.33)); s['labels'] = [sign((x, h + 2.95, z), nm, col, b * 10, 1.7)]; return s
def g_alf(u, b, t): return solo(u, b, t, 'ALFIE', 0, 5.5, -9.0, 3.0, '#2f7cf6', 1)
def g_meg(u, b, t): return solo(u, b, t, 'MEGAN', 1, 6.5, -9.6, 4.6, '#d6246e', -1)
def g_lev(u, b, t): return solo(u, b, t, 'LEVI', 2, 7.6, -9.4, 6.2, '#e67e22', 1)
def g_me(u, b, t):                       # ME!
    h = 7.5 + 2.2 * b; s = tw((6.6, h + 1.0, -4.3), (7.0, h + 1.5, -8.0), t, fl=0.78, shake=0.03); B(s, lift(stick3d(7.0, -8.0, 0.0, FLT(t, 4), t), h), me(t, None, -0.8, -1.0, 1.33)); return s
def g_down(u, b, t):                     # from above, over Henry's head: Gabriel is a small dot down there
    h = 8.5 + 0.8 * b; s = tw((7.4, h + 3.3, -5.4), (7.0, h + 0.2, -7.9), t, fl=0.70); B(s, lift(stick3d(7.0, -7.8, 0.5, dict(FLT(t, 4), aL=(1.2, 0.4, 1.0, 0.2)), t), h), me(t, None, -0.8, 0.9, 1.25, (0, 0.3))); C(s, stick3d(5.6, -10.3, 0.0, typing(t), t), gab(t, 0, 0.5)); return s
T_DO = at('and he does')
def g_does(u, b, t):                     # one key... and they all come down
    v = b; s = tw((7.0, 1.0, -2.6), (7.0, 1.6, -8.6), t, fl=0.74, shake=0.16 * math.exp(-max(0, b - 0.36) * 6) * (b > 0.34))
    for i, (x, z, w) in enumerate(((5.6, -9.2, 0), (6.5, -9.7, 1), (7.5, -9.5, 2))):
        h = max(0.0, 2.6 + 0.5 * i - 26 * v * v); C(s, lift(stick3d(x, z, 0.0, FLT(t, i) if h > 0 else dict(pose('sad', t), lL=(1.3, 0.2, 0.0, 0.1), lR=(1.3, 0.2, 0.0, 0.1)), t), h if h > 0 else -0.40), folk(w, t, 0.7 if h > 0 else 0, -0.5, -0.8, 1.3))
    h = max(0.0, 4.2 - 26 * v * v); B(s, lift(stick3d(8.2, -8.5, -0.1, FLT(t, 4) if h > 0 else dict(pose('sad', t), lL=(1.3, 0.2, 0.0, 0.1), lR=(1.3, 0.2, 0.0, 0.1)), t), h if h > 0 else -0.40), me(t, None, -0.6, -0.8, 1.3)); return s
def g_rule(u, b, t):                     # new rule
    s = tw(lerp((6.5, 1.5, -5.0), (6.8, 1.65, -5.6), u), (7.0, 1.74, -8.0), t, fl=0.94); B(s, stick3d(7.0, -8.0, 0.0, dict(pose('stand', t), aR=(0.5, 0.75, 0.3, 2.75 + 0.25 * math.sin(t * 10))), t), me(t, None, -0.5, 1.0, 1.0)); return s
def g_nob(u, b, t):                      # nobody touches gravity
    s = tw(lerp((7.4, 1.8, -3.9), (7.2, 1.8, -4.2), u), (6.9, 1.45, -9.0), t, fl=0.74); B(s, stick3d(7.68, -7.3, math.pi + 0.5, dict(pose('hips', t), lean=0.05), t), me(t, None))
    for i, (x, z) in enumerate(((5.2, -9.9), (6.0, -10.3), (6.85, -10.1))): C(s, stick3d(x, z, 0.2, pose('shrug' if i == 1 else 'stand', t + i), t), folk(i, t, 0, -0.3, -0.7, 1.2))
    return s
def g_idea(u, b, t):
    s = tw(lerp((7.4, 1.6, -5.2), (7.15, 1.74, -5.9), u), (7.0, 1.78, -8.0), t, night=0.35 * u, fl=1.0); B(s, stick3d(7.0, -8.0, 0.0, dict(pose('stand', t), aR=(0.75, 0.15, 2.45, -0.45), tilt=0.12), t), me(t, None, 0.2 + 0.8 * u, 0.3, 1.05, (0.5, 0.6 - 0.6 * u))); return s
def g_port(u, b, t):
    return tw(lerp((5.6, 3.8, -4.3), (3.6, 3.0, -4.9), u), (0.1, 2.5, -13.8), t, night=0.75, portal=1.0, eyes=0.5, fl=0.88)
def g_eyes(u, b, t): return tw(lerp((0.9, 1.9, -6.2), (0.3, 2.4, -8.6), u), (0.0, 2.8, -14.0), t, night=0.93, portal=1.0, eyes=0.9, fl=0.95)
def g_500(u, b, t):
    s = tw(lerp((0.8, 1.5, -5.4), (0.4, 1.65, -6.1), u), (0.0, 1.95, -9.0), t, night=0.75, portal=1.0, eyes=0.9, fl=0.92); B(s, stick3d(0.0, -8.8, 0.0, mix(pose('stand', t), pose('cover', t), ez(b / 0.4)), t), me(t, None, -0.7, -1.0, 1.3)); return s
QX, QZ = 1.3, -9.6                       # the desk stands in front of the portal now
def pdesk(cam, tgt, t, eyes=0.9, night=0.75, **k): return desk(tw(cam, tgt, t, night=night, portal=1.0, eyes=eyes, **k), QX, QZ)
def g_can(u, b, t):                      # can you close them?
    s = pdesk(lerp((0.7, 1.5, -5.1), (0.8, 1.6, -5.6), u), (0.75, 1.75, -10.0), t, fl=0.80); B(s, stick3d(0.1, -9.5, 0.7, dict(pose('stand', t), aR=(0.2, 0.5, 2.0, 1.0)), t), me(t, None, 0.1, -0.5, 1.15, (0.7, 0))); C(s, stick3d(QX, QZ, -0.2, pose('stand', t), t), gab(t, 0, 0.7, 0.6, 0.95, (-0.7, 0))); return s
T_T = at('and he types')
def g_type(u, b, t):
    s = pdesk(lerp((2.5, 1.35, -6.4), (2.1, 1.5, -6.9), u), (1.2, 1.7, -9.8), t, fl=0.84); C(s, stick3d(QX, QZ, 0.0, typing(t, 1.4), t), gab(t, 0, 0.4, 0.9, 0.85, (0, -0.8))); return over(s, lambda c: term(c, 'CLOSE EYES', t, T_T + 0.05, T_T + 0.6))
T_S = at('shuts')
def g_shut(u, b, t):                     # every single eye
    k = 1 - ez((t - T_S + 0.05) / 0.22); return tw(lerp((0.5, 2.2, -7.4), (0.1, 2.5, -8.8), u), (0.0, 2.8, -14.0), t, night=0.9 - 0.35 * (1 - k), portal=1.0, eyes=0.95 * k, fl=0.92)
def g_won(u, b, t):
    s = pdesk(lerp((0.4, 0.9, -5.0), (0.6, 1.1, -5.4), u), (0.75, 1.9, -9.8), t, 0.0, 0.15, fl=0.76); B(s, stick3d(0.1, -9.0, 0.1, pose('cheer', t), t), me(t, max(0.5, talk(t)), 1.0, -0.2, 1.15)); C(s, stick3d(QX, QZ, -0.1, pose('cheer', t + 0.2), t), gab(t, 0.6, 1.0, 0, 1.1)); return s
T_B = at("and i'll build")
def g_you(u, b, t):
    s = tw(lerp((8.9, 1.7, -3.7), (8.0, 1.75, -4.5), u), lerp((6.2, 1.75, -8.6), (5.8, 1.75, -8.5), u), t, night=0.05, fl=0.84); g = newhouse(s, t, T_B + 0.25, 2); B(s, stick3d(7.0, -7.6, 0.42, mix(pose('talk', t), pose('present', t), ez((t - T_B) / 0.3)), t), me(t, None, 0.8, -0.2, 1.08)); s['labels'] = [sign((SPOT[0], 3.8, SPOT[1]), 'YOUR NAME', '#27ae60', (g - 0.6) * 4, 1.5)]; return s
def g_stop(u, b, t):                     # his hands hang in the air
    s = pdesk(lerp((2.1, 1.4, -6.5), (1.7, 1.55, -7.1), u), (1.25, 1.72, -9.7), t, 0.0, 0.75, fl=0.88); k = ez((b - 0.7) / 0.2); C(s, stick3d(QX, QZ, 0.0, typing(t, 1 - k), t), gab(t, 0, 0.3 - 1.0 * k, 0.5 - 1.4 * k, 0.9 + 0.4 * k, (0, -0.8))); return s
def g_turn(u, b, t):                     # he turns the laptop around
    s = pdesk(lerp((1.3, 1.5, -6.0), (1.3, 1.35, -7.0), u), lerp((1.3, 1.5, -9.4), (1.3, 1.25, -9.1), u), t, 0.0, 0.85, fl=0.88); r = math.pi * (1 - ez((b - 0.1) / 0.5)); p = s['props']; s['props'] = [p[0], p[1][:4] + (r,) + p[1][5:]]; C(s, stick3d(QX, QZ, 0.0, dict(pose('stand', t), aL=(0.8, 0.25, 1.1, 0.0), aR=(0.8, 0.25, 1.1, 0.0)), t), gab(t, 0, -0.7, -1.0, 1.33)); s['glow'] = (QX, 0.9, QZ + 1.3, 0.2); return s
T_H, T_Y = at('henry', 2), at("they're typing")
def g_henry(u, b, t):                    # both faces, the portal behind them
    s = pdesk(lerp((0.7, 1.45, -5.2), (0.75, 1.6, -5.9), u), (0.75, 1.75, -9.8), t, 0.0, 0.88, fl=0.82); B(s, stick3d(0.1, -9.5, 0.5, dict(pose('stand', t), lean=0.12), t), me(t, 0, -0.5, -0.9, 1.33, (0.7, -0.5))); C(s, stick3d(QX, QZ, -0.35, pose('stand', t), t), gab(t, talk(t), -0.6, -1.0, 1.33, (-0.8, 0))); return s
def g_last(u, b, t):                     # the screen answers, and the eyes open behind it
    k = ez((t - at('back') - 0.05) / 0.35); s = pdesk(lerp((1.0, 1.5, -5.2), (0.95, 1.7, -5.7), u), (0.65, 2.3, -12.0), t, 1.0 * k, 0.93, fl=0.80, shake=0.03 * k); s['props'][1] = s['props'][1][:4] + (0.0,) + s['props'][1][5:]
    return over(s, lambda c: term(c, 'HELLO, HENRY.', t, T_Y - 0.1, at('back') + 0.15, 400, "#ff4a3d", me_=False))

g = 0.04
SHOTS = hook_shots() + [(a - g, f, w) for a, f, w in ((at('but i have'), g_have, 1), (at('gabriel'), g_gab, 1), (at('my neighbor'), g_neigh, 0), (at('and yesterday'), g_ask, 1), (at('who can control'), g_real, 0), (at("and i'm like"), g_sure, 1), (at('so he types'), g_tn, 1), (T_IN, g_night, 0), (at('he types', 1), g_td, 1), (T_ID, g_day, 0), (at('and then he types'), g_tg, 1), (T_UP, g_up, 0), (at('alfie'), g_alf, 0), (at('megan'), g_meg, 0), (at('levi'), g_lev, 0), (at('me', 2), g_me, 0),
         (at('gabriel', 1), g_down, 0), (T_DO, g_does, 0), (at('okay'), g_rule, 1), (at('nobody touches'), g_nob, 0), (at('but then i'), g_idea, 1), (at("because there's a"), g_port, 1), (at("and it's full"), g_eyes, 0), (at('and at five'), g_500, 0), (at("so i'm like"), g_can, 1), (T_T, g_type, 0), (at('and every single'), g_shut, 1), (at('we won'), g_won, 0), (at('so follow me'), g_you, 1), (at('because gabriel'), g_stop, 1), (at('and he turns'), g_turn, 0), (at('and he says'), g_henry, 0), (T_Y, g_last, 0))]
SHOTS.sort(key=lambda x: x[0]); S = {f.__name__: a for a, f, _ in SHOTS}
def keys(a, n, d=0.075): return [("tick", a + d * i, 0.45) for i in range(n)]
FX = hook_fx() + [("pop", S['g_gab'] + 0.1, 0.6), ("boing", S['g_sure'] + 0.1, 0.35), ("riser", S['g_real'], 0.4)] + keys(T_N - 0.1, 5) + keys(T_D - 0.1, 3) + keys(T_GR - 0.35, 11) + keys(T_T + 0.05, 9, 0.06) + [("boom", T_IN + 0.12, 0.7), ("ding", T_ID + 0.12, 0.7), ("riser", S['g_up'], 0.8), ("pop", S['g_alf'], 0.55), ("pop", S['g_meg'], 0.55), ("pop", S['g_lev'], 0.55), ("boing", S['g_me'], 0.5), ("whoosh", S['g_does'], 0.6), ("boom", S['g_does'] + 0.36, 1.0),
      ("ding", S['g_idea'] + 0.5, 0.5), ("heartbeat", S['g_eyes'], 0.8), ("boom", S['g_500'], 0.5), ("boom", T_S, 0.9), ("ding", S['g_won'], 0.7), ("pop", T_B + 0.3, 0.6), ("ding", T_B + 0.7, 0.5), ("heartbeat", S['g_stop'] + 0.6, 0.8), ("creak", S['g_turn'] + 0.1, 0.4), ("heartbeat", S['g_henry'], 0.7)] + keys(T_Y - 0.1, 12, 0.08) + [("boom", at('back') + 0.1, 1.0)]
hud.steps = [(0.0, None)]
STORY = story(SHOTS, FX, 'town3d_ig_story_2026_12_30', lambda x: 1 if x < S['g_port'] or S['g_won'] <= x < S['g_stop'] else 2)
if __name__ == '__main__': X_ = [x for x in SHOTS if x[1].__name__.startswith('g_')]; Z_ = [min([s[0] for s in SHOTS if s[0] > a] + [END]) for a, _, _ in X_]; print(','.join(str(int(30 * (a + (z - a) * k))) for (a, _, _), z in zip(X_, Z_) for k in (0.35, 0.88)))
