# Instagram town, 250 milestone: the town hall is built and the hooded stranger takes the hood off - he is YOUTUBE HENRY (user, 2026-12-25; mirror of the YouTube story).
# DEMO for the user: never publish before the user has seen and approved it, and never before the town really has 250 followers.
# The end (a portal, "at five hundred they all come out") mirrors the YouTube town and is only a proposal: the user decides.
# REVEAL_DEMO=1 lets it render below 250. Run: REVEAL_DEMO=1 STICKY_STATE=../state/town3d_ig.json python town3d.py town3d_ig_reveal out.mp4 [frame list]
import os
os.environ['NARRATION'] = 'ig_reveal'
from ig_hook import *
assert IG >= 250 or os.environ.get('REVEAL_DEMO') == '1', f'the town has {IG}: never fake a milestone'
N = max(IG, 250); BX, BZ = PLZ            # the plaza in front of the town hall
IG_LINES += [(at('you counted') - 0.05, at('and okay') - 0.05), (at('at five hundred') - 0.05, at('and he rips') - 0.05)]
def tw(cam, tgt, t, **k): return town(sc(cam, tgt, t=t, **k), N)
def conf(s, t, n=70):                    # confetti
    def f(c):
        for i in range(n):
            x = (i * 197.3) % 1080 + 30 * math.sin(t * 3 + i); y = ((i * 331.7) + t * (260 + 9 * (i % 17))) % 2000 - 40; c.save(); c.translate(x, y); c.rotate(t * 4 + i); E.rect(c, -10, -6, 20, 12, ((0.95, 0.2, 0.55, 1), (1, 0.85, 0.2, 1), (0.25, 0.7, 1, 1), (0.3, 0.85, 0.45, 1))[i % 4]); c.restore()
    return over(s, f)
def he(s, x, z, f, p, t, eye=0.9, glow=0.5): B(s, stick3d(x, z, f, p, t, s=1.15), hooded(eye)); s['glow'] = (x + 1.1 * math.sin(f), 0.4, z + 1.1 * math.cos(f), glow); return s

def r_hey(u, b, t):
    s = tw(lerp((6.5, 1.45, -4.9), (6.9, 1.7, -5.75), out(u) * .7 + .3 * u), (7.0, 1.72, -8.0), t, fl=1.0); B(s, stick3d(7.0, -8.0, -0.05, pose('wave', t), t), me(t, None, 1.0, 0.2, 1.05)); k = pp(t, at('the one from instagram')); return over(s, lambda c: tag(c, 540, 240, 'HENRY FROM INSTAGRAM', IGC, 46, k) if k else None)
def r_this(u, b, t):
    s = tw(lerp((7.4, 1.6, -5.4), (7.1, 1.74, -6.1), u), (7.0, 1.78, -8.0), t, fl=1.0); B(s, stick3d(7.0, -8.0, 0.0, pose('fists', t), t), me(t, None, 0.9, 0.5, 1.2)); return s
def r_250(u, b, t):
    s = tw(lerp((7.3, 0.8, -3.4), (7.0, 1.0, -4.1), u), (7.0, 1.95, -8.4), t, fl=0.78); crowd5(s, t, -9.6, (5.75, 6.4, 7.65, 8.3), 'cheer'); B(s, stick3d(7.0, -8.0, 0.0, pose('cheer', t), t), me(t, None, 1.0, -0.2, 1.15)); k = pp(t, at('two hundred') + 0.1); conf(s, t); return over(s, lambda c: E.text(c, '250', 540, 400, 280 * k, "#ffffff", stroke=IGC, sw=30) if k else None)
def r_hall(u, b, t):                     # the town hall rises out of the ground
    p = out((b - 0.15) / 1.1); s = tw(lerp((BX - 2.6, 1.7, -4.7), (BX - 1.7, 1.3, -5.2), u), (BX - 0.2, 3.7, -14.0), t, fl=0.58, shake=0.07 * (1 - p)); s['build'] = dict(s['build'], townhall=max(0.002, p)); B(s, stick3d(BX - 1.5, -8.3, math.pi - 0.2, pose('arms', t), t), me(t, None)); return conf(s, t, 40)
def r_night(u, b, t):
    s = tw(lerp((8.6, 0.5, -4.8), (7.8, 0.8, -6.2), u), (7.0, 1.7, -10.5), t, night=0.93, fl=0.95); return he(s, 7.0, -10.5, 0.1, pose('stand', t), t)
def r_count(u, b, t):
    s = tw(lerp((0.8, 4.0, 13.4), (0.6, 3.5, 12.3), u), (0.0, 2.1, 1.0), t, night=0.86, fl=0.9); he(s, 0.1, 7.4, math.pi - 0.2, pose('point', t), t)
    def f(c):
        for i, (x, z) in enumerate(((-2.2, 2.5), (2.3, 2.5), (0.0, -2.5))):
            q = project(s, (x, 4.1, z)); k = pp(t, at('and counts') + 0.05 + 0.22 * i)
            if q and k: E.text(c, str(i + 1), q[0], q[1], 130 * k, "#ffffff", stroke="#000000", sw=20)
    return over(s, f)
T_N, T_F = at('at two fifty'), at("you'll see my face")
def r_note(u, b, t):                     # the note
    s = tw(lerp((8.0, 1.8, -7.2), (7.6, 1.9, -7.8), u), (7.0, 1.75, -10.8), t, night=0.88, fl=1.0); J = stick3d(7.0, -10.8, 0.0, mix(pose('stand', t), pose('hold', t), ez(b / 0.4)), t, s=1.15); B(s, J, hooded(0.9)); s['glow'] = (7.0, 0.5, -9.6, 0.45); xy = project(s, tuple(J[8]))[:2]; q = out((t - T_N + 0.35) / 0.4)
    def f(c):
        if q <= 0: return
        c.save(); c.translate(xy[0] + (540 - xy[0]) * q, xy[1] + (1180 - xy[1]) * q); c.rotate(0.4 - 0.36 * q); c.scale(0.12 + 0.88 * q, 0.12 + 0.88 * q); E.rrect(c, -370, -245, 740, 490, 14); E.src(c, "#f1e7cd"); c.fill()
        for i in range(6): E.line(c, [(-320, -165 + 70 * i), (320, -165 + 70 * i)], (0.55, 0.5, 0.4, 0.25), 3)
        for x, y0, col, a in (("AT 250", -95, "#1c1c1c", T_N), ("YOU'LL SEE", 20, "#8a0f0f", T_F), ("MY FACE.", 130, "#8a0f0f", T_F + 0.3)):
            if t > a: E.text(c, x, 0, y0, 104, col)
        c.restore()
    return over(s, f)
def plaza(cam, tgt, t, **k): return tw((BX + cam[0], cam[1], BZ + cam[2]), (BX + tgt[0], tgt[1], BZ + tgt[2]), t, **k)
def r_okay(u, b, t):                     # face to face in front of the town hall
    s = plaza(lerp((0.2, 1.9, 6.6), (0.1, 1.85, 5.7), u), (0.05, 2.1, 0.0), t, night=0.72, fl=0.86); he(s, BX + 0.95, BZ, -1.1, pose('stand', t), t, 0.9, 0.3); A(s, stick3d(BX - 0.95, BZ, 1.1, pose('hips', t), t), me(t, None, 0.1, 0.8, 0.85, (0.6, 0.1))); return s
def r_take(u, b, t):
    s = plaza(lerp((-0.7, 1.65, 3.0), (-0.95, 1.75, 2.3), u), (-0.95, 1.77, 0.0), t, night=0.7, fl=1.0); B(s, stick3d(BX - 0.95, BZ, 0.0, dict(pose('stand', t), aR=(1.35, 0.3, 1.45, 0.22)), t), me(t, None, -0.1, 0.9, 0.9)); return s
T_OFF = at('it off', 1) + 0.12
def r_off(u, b, t):                      # his hand goes up, the darkness falls off him from the top (a curtain of light)
    cam = (lerp((-0.8, 1.7, 3.2), (-0.2, 1.95, 2.6), u), (0.0, 1.95, 0.0)); k = out((t - T_OFF) / 0.55); p = mix(pose('stand', t), pose('hood', t), ez(b / 0.5))
    old = plaza(*cam, t, night=0.85, fl=1.0); he(old, BX, BZ, 0.0, p, t)
    if k <= 0: return old
    s = plaza(*cam, t, night=0.6 - 0.3 * k, fl=1.0); B(s, stick3d(BX, BZ, 0.0, p, t, s=1.15), rival(t, 0, 0.0, 0.2, 0.9)); s['mix'] = dict(old=old, circle=(540, -350, 300 + 2300 * k), edge=30.0); return s
def r_its(u, b, t):                      # ...?
    s = plaza(lerp((-0.7, 1.65, 2.6), (-0.95, 1.75, 2.0), u), (-0.95, 1.77, 0.0), t, night=0.3, fl=1.0); B(s, stick3d(BX - 0.95, BZ, 0.05, dict(pose('stand', t), aR=(0.75, 0.15, 2.5, -0.5), tilt=0.15), t), me(t, None, -0.3, -0.5 + 1.3 * u, 1.3)); return s
def r_no(u, b, t):                       # the same face, another cap
    d = 0.8 - 0.1 * u; s = plaza(lerp((0.0, 1.75, 3.8), (0.0, 1.8, 3.3), u), (0.0, 1.8, 0.0), t, night=0.25, fl=0.92); B(s, stick3d(BX - d, BZ, 1.15, dict(pose('stand', t), tilt=0.12 * math.sin(t * 3)), t), me(t, None, -0.2, 0.7, 1.1, (0.8, 0))); A(s, stick3d(BX + d, BZ, -1.15, dict(pose('stand', t), tilt=-0.12 * math.sin(t * 3)), t), rival(t, 0, 0.0, 0.7, 1.1, (-0.8, 0))); return s
def r_henry(u, b, t):
    s = plaza(lerp((0.5, 1.1, 3.5), (0.15, 1.5, 2.8), out(u)), (0.0, 1.78, 0.0), t, night=0.1, fl=0.92, shake=0.05 * math.exp(-b * 4)); A(s, stick3d(BX, BZ, 0.0, pose('hips', t), t), rival(t, 0, 0.9, 0.6, 0.95)); k = pp(t, at('from youtube')); return over(s, lambda c: tag(c, 540, 260, 'HENRY FROM YOUTUBE', YTC, 48, k) if k else None)
def r_first(u, b, t):
    s = plaza(lerp((-0.5, 1.6, 2.7), (-0.1, 1.72, 2.1), u), (0.0, 1.78, 0.0), t, night=0.1, fl=1.0); A(s, stick3d(BX, BZ, -0.1, dict(pose('fists', t), aR=(1.35, 0.3, 1.45 + 0.15 * math.sin(t * 12), 0.22)), t), rival(t, talk(t, 'ig'), -0.6, 1.0, 1.05)); return s
def r_true(u, b, t):                     # caught
    s = plaza(lerp((-0.6, 1.6, 3.1), (-0.85, 1.7, 2.6), u), (-0.95, 1.7, 0.0), t, night=0.1, fl=0.95); B(s, stick3d(BX - 0.95, BZ, 0.1, pose('shrug', t), t), me(t, None, 0.4, -0.8, 1.05, (0.8 * math.sin(t * 2.2), -0.3))); return s
def r_smile(u, b, t):
    s = plaza(lerp((0.5, 1.6, 2.8), (0.2, 1.75, 2.0), u), (0.0, 1.8, 0.0), t, night=0.1 + 0.5 * u, fl=1.0); A(s, stick3d(BX, BZ, 0.0, pose('stand', t), t), rival(t, 0, -0.2 + 1.2 * ez(u * 1.6), 0.9, 0.8)); return s
def r_500(u, b, t):
    s = plaza(lerp((0.4, 0.9, 3.2), (0.1, 1.2, 2.5), u), (0.0, 1.85, 0.0), t, night=0.6 + 0.25 * u, fl=0.95); A(s, stick3d(BX, BZ, 0.0, pose('hips', t), t), rival(t, talk(t, 'ig'), 0.7, 1.0, 0.75)); return s
def r_alone(u, b, t):
    s = plaza(lerp((0.0, 1.75, 2.0), (0.0, 1.85, 1.55), u), (0.0, 1.9, 0.0), t, night=0.85, fl=1.0); A(s, stick3d(BX, BZ, 0.0, pose('stand', t), t), rival(t, talk(t, 'ig'), 0.9, 1.0, 0.7)); return s
def r_rip(u, b, t):
    o = grow(b, 0.15, 0.8); s = tw(lerp((0.7, 1.1, -3.4), (0.1, 1.7, -4.3), u), (0.15, 2.75, -14.0), t, night=0.85, portal=max(0.0, o), fl=0.92, shake=0.1 * math.exp(-b * 2)); A(s, stick3d(-0.6, -9.7, math.pi, pose('arms', t), t), rival(t)); return s
def r_mid(u, b, t):                      # from above: a hole in the middle of my town
    a = 0.5 - 0.3 * u; s = tw((26 * math.sin(a), 15 - 2 * u, -12 + 26 * math.cos(a)), (0.5, 1.4, -12), t, night=0.75, portal=1.0, fl=0.9, fog=FAR); return s
def r_in(u, b, t):
    z = -9.8 - 3.2 * b; s = tw(lerp((1.9, 1.4, -5.0), (1.5, 1.6, -5.6), u), (0.1, 2.2, -13.0), t, night=0.75, portal=1.0, fl=0.88); (A(s, stick3d(0.0, z, math.pi, walk(3.2 * b, pose('stand', t), 2.4), t), rival(t)) if z > PZ + 0.1 else None); B(s, stick3d(1.55, -8.7, math.pi + 0.3, pose('shock', t), t), me(t, None)); return s
def r_eyes(u, b, t): return tw(lerp((0.9, 1.9, -6.2), (0.3, 2.4, -8.6), u), (0.0, 2.8, -14.0), t, night=0.93, portal=1.0, eyes=0.85 * ez((b - 0.15) / 0.9), fl=0.95)
def r_lot(u, b, t):                      # his face with all the eyes behind him
    s = tw(lerp((0.7, 1.55, -5.9), (0.3, 1.7, -6.5), u), (0.0, 1.9, -9.0), t, night=0.7, portal=1.0, eyes=0.9, fl=1.0); B(s, stick3d(0.0, -8.8, 0.0, mix(pose('stand', t), pose('cover', t), ez(b / 0.4)), t), me(t, None, -0.8, -1.0, 1.33, (0.8 * math.sin(t * 6), 0))); return s
T_B = at("and i'll build")
def r_you(u, b, t):
    s = tw(lerp((8.9, 1.7, -3.7), (8.0, 1.75, -4.5), u), lerp((6.2, 1.75, -8.6), (5.7, 1.8, -8.6), u), t, night=0.1, fl=0.92); g = newhouse(s, t, T_B + 0.3, 2); B(s, stick3d(7.0, -7.6, 0.42, mix(pose('talk', t), pose('present', t), ez((t - T_B) / 0.3)), t), me(t, None, 0.8, -0.2, 1.08)); s['labels'] = [sign((SPOT[0], 3.8, SPOT[1]), 'YOUR NAME', '#27ae60', (g - 0.6) * 4, 1.5)]; return s
def r_last(u, b, t): return tw(lerp((0.5, 1.2, -6.0), (0.0, 2.6, -11.2), ez(u)), (0.0, 2.85, -14.0), t, night=0.97, portal=1.0, eyes=0.9 + 0.3 * u, fl=0.95, shake=0.02 + 0.03 * u)

g = 0.04
SHOTS = [(0.0, r_hey, 0)] + [(a - g, f, w) for a, f, w in ((at('and this is it'), r_this, 1), (at('two hundred'), r_250, 1), (at('we even built'), r_hall, 1), (at('but every night'), r_night, 1), (at('and counts'), r_count, 1), (at('and he only'), r_note, 1), (at("so i'm like"), r_okay, 1), (at('take it off'), r_take, 0), (at('and he takes'), r_off, 0), (at("and it's"), r_its, 0), (at('no'), r_no, 1), (at("it's henry"), r_henry, 1),
         (at('you counted'), r_first, 0), (at('and okay'), r_true, 1), (at('but then he'), r_smile, 1), (at('at five hundred'), r_500, 0), (at("and i'm not"), r_alone, 0), (at('and he rips'), r_rip, 1), (at('right in the middle'), r_mid, 1), (at('and he walks'), r_in, 1), (at('and now there'), r_eyes, 0), (at('a lot of'), r_lot, 0), (at('so follow me'), r_you, 1), (at('because at five'), r_last, 1))]
S = {f.__name__: a for a, f, _ in SHOTS}
FX = [("pop", 0.1, 0.4), ("ding", at('the one from instagram'), 0.35), ("boom", S['r_250'] + 0.1, 0.6), ("ding", S['r_250'] + 0.4, 0.6), ("riser", S['r_hall'], 0.5), ("boom", S['r_hall'] + 0.9, 0.7), ("heartbeat", S['r_night'], 0.8), ("tick", S['r_count'], 0.5), ("whoosh", T_N - 0.35, 0.5), ("boing", S['r_okay'] + 0.2, 0.3), ("riser", S['r_off'] - 0.3, 0.7), ("boom", T_OFF, 1.0), ("boing", S['r_its'] + 0.3, 0.5), ("boom", S['r_henry'], 0.9), ("boing", S['r_true'], 0.5), ("heartbeat", S['r_500'], 0.8),
      ("boom", S['r_rip'] + 0.15, 1.0), ("whoosh", S['r_in'] + 0.8, 0.6), ("heartbeat", S['r_eyes'], 0.8), ("riser", S['r_eyes'] + 0.2, 0.5), ("boom", S['r_lot'], 0.8), ("pop", T_B + 0.35, 0.6), ("ding", T_B + 0.75, 0.5), ("riser", S['r_last'], 0.7), ("boom", at('come out'), 1.0)]
hud.steps = [(0.0, None)]
STORY = story(SHOTS, FX, 'town3d_ig_reveal', lambda x: 1 if x < S['r_night'] or S['r_no'] <= x < S['r_smile'] or S['r_you'] <= x < S['r_last'] else 2)
if __name__ == '__main__': Z_ = [s[0] for s in SHOTS[1:]] + [END]; print(','.join(str(int(30 * (a + (z - a) * k))) for (a, _, _), z in zip(SHOTS, Z_) for k in (0.35, 0.88)), END, len(SHOTS))
