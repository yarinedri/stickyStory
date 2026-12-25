# Instagram town, chapter 1 of the new style: "I'm the guy in the hood!" - he spies on YouTube's town, comes home, and somebody does the same to him.
# Continues what this town already aired: the stranger, the note, unmasked only at 250. His identity stays open.
# Run: STICKY_STATE=../state/town3d_ig.json python town3d.py town3d_ig_story_hood out.mp4
import os
os.environ.setdefault('NARRATION', 'ig_hood')
from ig_hook import *
T_HOME, T_SOME, T_BH, T_NOTE, T_FACE = at('so i come home'), at("and there's somebody"), at('black hood', 1), at('at two fifty'), at("you'll see my face")

def i_hoodup(u, b, t):                   # the black hood comes down over him like a curtain
    k = ez((t - at('black hood') + 0.15) / 0.55); cam = lerp((7.6, 1.7, -5.3), (7.15, 1.78, -5.9), u)
    a = town(sc(cam, (7.0, 1.8, -8.0), night=0.6 + 0.3 * k, t=t, fl=1.0)); B(a, stick3d(7.0, -8.0, 0.05, pose('hips', t), t), me(t, None, 0.9, 0.8, 0.85))
    if k <= 0: return a
    h = town(sc(cam, (7.0, 1.8, -8.0), night=0.6 + 0.3 * k, t=t, fl=1.0)); B(h, stick3d(7.0, -8.0, 0.05, pose('stand', t), t), hooded(0.85)); h['glow'] = (7.0, 0.4, -7.0, 0.4)
    if k < 1: h['mix'] = dict(old=a, circle=(540, -300, 300 + 2100 * k), edge=30.0)
    return h
def i_sneak(u, b, t):                    # tiptoe through the red town
    z = -13.0 + 1.5 * b; s = town(sc((8.7 - 0.5 * u, 0.7 + 0.3 * u, z + 4.6), (7.0, 1.5, z), night=0.85, t=t, fl=0.95), mine=False); q = walk(1.5 * b, pose('cover', t), 1.5); q['lean'] = 0.25 + 0.05 * math.sin(t * 9)
    B(s, stick3d(7.0, z, 0.0, q, t, s=1.0), hooded(1.1)); s['glow'] = (7.0, 0.3, z + 0.9, 0.35); return red(s)
def i_count(u, b, t):                    # he counts them all; the numbers race
    s = town(sc(lerp((-28.0, 13, 38), (-26.5, 10, 27), u), (-28.0, 0.8, 38 - 17 - 11 * u), night=0.7, t=t, fl=0.92), mine=False); n = int(1 + (YT - 1) * min(1.0, (b / max(0.5, at('genius') - at('and i counted') - 0.15)) ** 1.3))
    return over(red(s), lambda c: E.text(c, str(n), 540, 420, 230, "#ffffff", stroke="#000000", sw=26))
def i_genius(u, b, t):                   # hood off, very proud
    s = town(sc(lerp((7.4, 1.5, -5.3), (7.1, 1.65, -5.8), u), (7.0, 1.74, -8.0), night=0.5, t=t, fl=1.02), mine=False); B(s, stick3d(7.0, -8.0, 0.0, pose('shrug', t), t), me(t, None, 1.0, 0.9 * math.sin(t * 11), 0.85)); return red(s)
def i_whistle(u, b, t):                  # home, strolling, whistling
    z = -4.2 - 1.5 * b; s = town(sc((6.2 + 0.4 * u, 1.35, z - 4.2), (7.0, 1.55, z), night=0.55, t=t, fl=0.98)); q = walk(1.5 * b, pose('stand', t), 1.5); q.update(tilt=0.14 * math.sin(t * 6), aL=(0.5 * math.sin(t * 6), 0.3, 0.6, 0.2), aR=(-0.5 * math.sin(t * 6), 0.3, 0.6, 0.2))
    B(s, stick3d(7.0, z, math.pi, q, t), me(t, 0.22 + 0.5 * talk(t), 0.9, -0.3, 0.9, (0.0, 0.4)))
    def notes(c):
        for i in range(3): v = (t * 0.7 + i / 3) % 1; E.text(c, "♪", 700 + 60 * math.sin(t * 3 + i * 2) + 70 * i, 640 - 260 * v, 90, (1, 1, 1, 1 - v))
    return over(s, notes)
SX_, SZ_ = 7.0, -12.5
def i_there(u, b, t):                    # over his shoulder: somebody is standing there
    s = town(sc(lerp((8.3, 2.0, -3.6), (7.9, 2.05, -4.6), ez(u)), (6.95, 1.75, -11.0), night=0.85, t=t, fl=1.05)); B(s, stick3d(6.75, -6.6, math.pi, mix(pose('stand', t), pose('shock', t), ez((b - 0.6) / 0.25)), t), me(t, 0, -0.6, -1, 1.3))
    C(s, stick3d(SX_, SZ_, 0.0, pose('stand', t), t, s=1.15), hooded(0.9)); s['glow'] = (SX_, 0.4, SZ_ + 1.1, 0.6); return s
def i_eyes(u, b, t):
    a = -0.95 + 0.95 * out(u); r = 3.0 - 1.35 * u; s = town(sc((SX_ + r * math.sin(a), 2.25, SZ_ + r * math.cos(a)), (SX_, 2.25, SZ_), night=0.95, t=t, fl=1.15)); B(s, stick3d(SX_, SZ_, 0.0, pose('stand', t), t, s=1.15), hooded(0.55 + 0.6 * u)); s['glow'] = (SX_, 1.0, SZ_ + 1.2, 0.5); return s
def i_wait(u, b, t):                     # he cannot believe it
    k = ez((t - at("i'm the guy") + 0.05) / 0.25); s = town(sc(lerp((7.5, 1.7, -5.0), (7.15, 1.78, -5.6), u), (7.0, 1.76, -8.0), night=0.7, t=t, fl=1.0)); p = dict(pose('stand', t), aR=(0.75, 0.15, 2.5, -0.5 + 0.12 * math.sin(t * 16)), aL=(0.4, 0.5, 1.2, 0.6))
    B(s, stick3d(7.0, -8.0, 0.05, mix(pose('shrug', t), p, k), t), me(t, None, -0.3, 0.9 * k - 0.6 * (1 - k), 1.25)); return s
def i_note(u, b, t):
    s = town(sc(lerp((8.5, 2.0, -7.6), (8.0, 1.95, -8.3), u), (7.0, 1.75, -11.9), night=0.88, t=t, fl=1.05)); J = stick3d(SX_, SZ_, 0.0, mix(pose('stand', t), pose('hold', t), ez((t - at('he just hands') + 0.1) / 0.4)), t, s=1.15); C(s, J, hooded(0.85))
    B(s, stick3d(6.45, -10.4, math.pi - 0.25, pose('stand', t), t), me(t, 0, -0.4, -0.7, 1.2)); s['glow'] = (SX_, 0.5, SZ_ + 1.2, 0.45); xy = project(s, tuple(J[8]))[:2]; q = out((t - (T_NOTE - 0.35)) / 0.45)
    def paper(c):
        if q <= 0: return
        x, y, k = xy[0] + (540 - xy[0]) * q, xy[1] + (800 - xy[1]) * q, 0.12 + 0.88 * q; c.save(); c.translate(x, y); c.rotate(0.4 - 0.36 * q + 0.012 * math.sin(t * 3)); c.scale(k, k); E.rrect(c, -362, -232, 740, 500, 14); E.src(c, (0, 0, 0, 0.35)); c.fill(); E.rrect(c, -370, -245, 740, 490, 14); E.src(c, "#f1e7cd"); c.fill()
        for i in range(6): E.line(c, [(-320, -165 + 70 * i), (320, -165 + 70 * i)], (0.55, 0.5, 0.4, 0.25), 3)
        for txt, y0, col, t0 in (("AT 250", -95, "#1c1c1c", T_NOTE), ("YOU'LL SEE", 20, "#8a0f0f", T_FACE), ("MY FACE.", 130, "#8a0f0f", T_FACE + 0.3)):
            if t > t0: E.text(c, txt, 0, y0, 104, col)
        c.restore()
    return over(s, paper)
def i_night(u, b, t):                    # every single night: the same spot, the sky races
    n = 0.55 + 0.4 * math.sin(b * 7); s = town(sc(lerp((8.9, 0.8, -7.4), (6.0, 1.1, -7.6), u), (7.0, 1.75, -12.5), night=max(0.1, n), t=t, fl=0.95)); B(s, stick3d(SX_, SZ_, 0.0, pose('stand', t), t, s=1.15), hooded(0.9)); s['glow'] = (SX_, 0.4, SZ_ + 1.1, 0.5); return s
def i_mine(u, b, t):                     # my houses, one number after the other
    s = town(sc(lerp((0.1, 3.5, 12.6), (-0.2, 3.0, 11.3), u), (-0.1, 1.9, 1.0), night=0.86, t=t, fl=0.92)); B(s, stick3d(0.55, 7.7, math.pi + 0.15, mix(pose('stand', t), pose('point', t), ez((b - 0.3) / 0.4)), t, s=1.15), hooded()); s['glow'] = (0.5, 0.5, 6.9, 0.45)
    s['labels'] = [sign((x, 4.0 if z > 0 else 5.6, z), str(IG - 3 + i), '#8a0f0f', (b - 0.25 - 0.28 * i) * 7, 1.7) for i, (x, z) in enumerate(((-2.5, 2.5), (2.5, 2.5), (-2.3, -2.5), (2.3, -2.5)))]; return s
def i_need(u, b, t):                     # the street of real names, then the empty lots
    col = sorted((p for p in RES_LOTS if abs(p[0] + 28) < 4), key=lambda p: -p[1]); nm = {p: r for p, r in zip(RES_LOTS, RES)}; z = 38 - 11 * u; s = town(sc((-28.0 + 1.5 * u, 11.5 - 2.5 * u, z), (-28.0, 0.8, z - 17), night=0.25, t=t, fl=0.95))
    s['labels'] = [sign((p[0], 4.0, p[1]), nm[p].get('say_as') or nm[p]['name'], ["#d6246e", "#8e44ad", "#e67e22", "#2f7cf6"][i % 4], 1, 1.9) for i, p in enumerate(col) if nm[p].get('name') and z - 24 < p[1] < z - 8]; k = pp(t, at('sixty-one'))
    return over(s, lambda c: tag(c, 540, 330, f'{250 - IG} TO GO', IGC, 64, k) if k else None)
def i_who(u, b, t):                      # his hand goes to the hood... and stops
    s = town(sc(lerp((6.0, 1.6, -8.4), (6.6, 1.95, -9.7), u), (7.0, 2.05, -12.5), night=0.85, t=t, fl=1.12)); B(s, stick3d(SX_, SZ_, -0.05, mix(pose('stand', t), pose('hood', t), ez((b - 0.05) / 0.6)), t, s=1.15), hooded(0.9)); s['glow'] = (SX_, 0.4, SZ_ + 1.3, 0.5); return s
def i_you(u, b, t):
    s = town(sc(lerp((8.9, 1.7, -3.7), (8.0, 1.75, -4.5), u), lerp((6.4, 1.75, -8.6), (5.9, 1.8, -8.6), u), night=0.3, t=t, fl=0.98)); g = newhouse(s, b, max(0.1, at("and i'll build") - at('so follow me') + 0.1), 2)
    B(s, stick3d(7.0, -7.4, 0.42, pose('talk', t), t), me(t, None, 0.7, -0.2, 1.08)); s['labels'] = [sign((SPOT[0], 3.7, SPOT[1]), 'YOUR NAME', '#27ae60', (g - 0.6) * 4, 1.5)]; return s
def i_if(u, b, t):
    s = town(sc(lerp((6.5, 1.7, -5.3), (6.9, 1.78, -6.2), u), (7.0, 1.78, -8.0), night=0.8 * ez(b / 0.6), t=t, fl=1.05)); B(s, stick3d(7.0, -8.0, 0.0, pose('stand', t), t), me(t, None, -0.6, -0.7, 1.2, (0.6 * math.sin(b * 3), 0))); C(s, stick3d(8.85, -13.0, -0.25, pose('stand', t), t, s=1.15), hooded(0.9)); return s
def i_last(u, b, t):                     # the eyes, and then the dark
    s = town(sc(lerp((7.0, 2.2, -9.2), (7.0, 2.28, -11.0), out(u)), (7.0, 2.28, -12.5), night=0.97, t=t, fl=1.1, shake=0.02)); B(s, stick3d(SX_, SZ_, 0.0, pose('stand', t), t, s=1.15), hooded(0.7 + 0.5 * u)); s['glow'] = (SX_, 1.0, SZ_ + 1.2, 0.6); return s

g = 0.04
SHOTS = hook_shots() + [(at('so one night') - g, i_hoodup, 0), (at('i snuck') - g, i_sneak, 1), (at('and i counted') - g, i_count, 1), (at('genius') - g, i_genius, 0), (T_HOME - g, i_whistle, 1), (T_SOME - g, i_there, 0), (T_BH - g, i_eyes, 0), (at("and i'm like") - g, i_wait, 1),
         (at("and he doesn't") - g, i_note, 1), (at("and now he's here") - g, i_night, 0), (at("and he's counting") - g, i_mine, 1), (at('so i need') - g, i_need, 1), (at('to find out') - g, i_who, 1), (at('so follow me') - g, i_you, 1), (at('because if') - g, i_if, 1), (at('then somebody') - g, i_last, 0)]
FX = hook_fx() + [("whoosh", at('black hood') - 0.1, 0.6), ("tick", at('and i counted'), 0.6), ("ding", at('genius') - 0.1, 0.5), ("boom", T_SOME, 0.9), ("heartbeat", T_BH, 0.8), ("boing", at("i'm the guy"), 0.4), ("whoosh", T_NOTE - 0.4, 0.5), ("heartbeat", at("and now he's here"), 0.7), ("tick", at("and he's counting"), 0.6),
                  ("ding", at('sixty-one'), 0.5), ("riser", at('to find out') - 0.1, 0.5), ("pop", at("and i'll build") + 0.1, 0.5), ("heartbeat", at('because if'), 0.7), ("boom", at('then somebody'), 1.0)]
hud.steps = [(0.0, None)]
STORY = story(SHOTS, FX, 'town3d_ig_story_hood', lambda x: 1 if x < at('so one night') or T_HOME <= x < T_SOME or at('so i need') <= x < at('because if') else 2)
