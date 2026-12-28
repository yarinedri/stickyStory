# "One step" (Instagram town, 2026-12-28): 58 new neighbors in one day (189 -> 247, real), and every time somebody moves in, the guy in the black hood
# takes one step closer. Rose, Brielle, Theophil and Derion are real people who wrote their names on yesterday's reel.
# Now he stands at Henry's front door: three neighbors to 250, three steps. Last shot: a new house pops up... and he takes a step.
# Who he is stays a secret until 250: never hint it.
# Run: STICKY_STATE=../state/town3d_ig.json SSAA=2 FPS=60 python town3d.py town3d_ig_story_2026_12_28 out.mp4 [frame list]
import os
os.environ['NARRATION'] = 'ig_story_2026-12-28'
from ig_hook import *
assert (IG, YT) == (247, 337), 'the narration says 247 to 337'
YEST = STATE['days'][-2]['subscribers']; assert IG - YEST == 58
NEW = H_ALL[YEST:IG]; big = [p for p in NEW if abs(p[0] - NEW[0][0]) < 8]; NX = sum(p[0] for p in big) / len(big); NZ = sum(p[1] for p in big) / len(big)     # the first new street
ST = [at('one step', i) for i in range(4)]
def he(s, x, z, f, p, t, eye=0.9, glow=0.5): B(s, stick3d(x, z, f, p, t, s=1.15), hooded(eye)); s['glow'] = (x + 1.1 * math.sin(f), 0.4, z + 1.1 * math.cos(f), glow); return s

def o_new(u, b, t):                      # 58 houses pop up, one after the other
    d = max(0.6, at('new neighbors') - at('i got fifty-eight') + 0.5); t0 = at('i got fifty-eight') - at('but yesterday')
    s = town(sc((NX + 5 - 3 * u, 17 - 3 * u, NZ + 27 - 5 * u), (NX, 0.5, NZ - 2), t=t, fl=0.80, fog=FAR), pops=lambda i: 1.0 if i < YEST else grow(b, max(0.0, t0 - 0.35) + d * (i - YEST) / 58.0, 0.5)); n = int(58 * max(0.0, min(1.0, (b - t0 + 0.25) / d)))
    return over(s, lambda c: E.text(c, f'+{n}', 540, 420, 250, "#ffffff", stroke=IGC, sw=28) if n else None)
def o_day(u, b, t):                      # party
    s = town(sc(lerp((7.3, 0.8, -3.6), (7.0, 1.0, -4.2), u), (7.0, 1.75, -8.4), t=t, fl=0.78)); crowd5(s, t, -9.6, (5.75, 6.4, 7.65, 8.3), 'cheer'); B(s, stick3d(7.0, -8.0, 0.0, pose('cheer', t), t), me(t, None, 1.0, -0.2, 1.15)); return s
def o_weird(u, b, t):                    # his smile dies, the light goes
    s = town(sc(lerp((6.6, 1.65, -5.2), (6.9, 1.75, -5.9), u), (7.0, 1.77, -8.0), night=0.75 * ez(b / 0.9), t=t, fl=1.0)); B(s, stick3d(7.0, -8.0, 0.0, mix(pose('talk', t), pose('stand', t), u), t), me(t, None, 0.6 - 1.3 * u, 0.2 - 0.9 * u, 1.0 + 0.25 * u, (0.8 * u, 0))); return s
def o_guy(u, b, t):                      # the hood
    s = town(sc(lerp((8.4, 0.7, -21.6), (7.7, 1.1, -22.6), u), (7.0, 1.9, -26.5), night=0.93, t=t, fl=0.95)); return he(s, 7.0, -26.5, 0.1, pose('stand', t), t)
def o_end(u, b, t):                      # far away at the end of the street, Henry from behind
    s = town(sc(lerp((7.9, 2.1, -2.3), (7.6, 2.0, -3.2), u), (6.95, 1.75, -16.0), night=0.72, t=t, fl=1.05)); he(s, 7.05, -24.0, 0.0, pose('stand', t), t); A(s, stick3d(7.0, -6.3, math.pi, pose('stand', t), t), me(t, 0)); return s
def movein(u, b, t, nm, who, hx, col, k0, side=1):   # a new house pops up, the new neighbor waves
    x, z = SPOT; s = town(sc(lerp((8.3, 1.6, -4.3), (7.7, 1.7, -4.9), u), (5.35, 1.7, -9.4), night=0.35, t=t, fl=0.86)); g = grow(b, 0.05, 0.6); s['houses'] = s['houses'] + [(x, z, 0.95 * max(0.01, g), hx)]
    C(s, stick3d(6.15, -8.6, 0.35, pose('wave', t), t), folk(who, t, 0.3, 1.0, -0.2, 1.1)); s['labels'] = [sign((6.05, 3.0, -8.6), nm, col, (b - 0.12) * 8, 1.75)]; return s
def step(u, b, t, i, z0, dz, night=0.8):  # one step: always from Henry's spot, so he gets bigger every time
    v = ez((b - 0.12) / 0.3); z = z0 + dz * v; land = b - 0.42; p = mix(pose('stand', t), dict(pose('stand', t), lL=(0.55, 0.05, 0.15, 0.04), lR=(-0.35, 0.05, -0.45, 0.04), lean=0.12), math.sin(math.pi * max(0.0, min(1.0, v))))
    s = town(sc((7.35, 1.6, -4.8), (7.05, 1.75, -14.0), night=night, t=t, fl=1.25, shake=0.09 * math.exp(-land * 9) if land > 0 else 0.0)); return he(s, 7.0, z, 0.0, p, t)
def o_rose(u, b, t): return movein(u, b, t, 'ROSE', 1, 3, '#d6246e', 0)
def o_s1(u, b, t): return step(u, b - max(0.0, ST[0] - at('and he takes') - 0.05), t, 0, -24.0, 2.6)
def o_bri(u, b, t): return movein(u, b, t, 'BRIELLE', 3, 6, '#8e44ad', 0)
def o_s2(u, b, t): return step(u, b, t, 1, -19.5, 2.4)
def o_theo(u, b, t): return movein(u, b, t, 'THEOPHIL', 0, 9, '#2f7cf6', 0)
def o_s3(u, b, t): return step(u, b, t, 2, -15.0, 2.2, 0.85)
def o_stop(u, b, t):                     # everybody stop!
    s = town(sc(lerp((6.6, 1.5, -4.9), (6.9, 1.62, -5.5), out(u)), (7.0, 1.72, -8.0), night=0.4, t=t, fl=0.92, shake=0.012)); k = ez((t - at('stop') + 0.1) / 0.12); B(s, stick3d(7.0, -8.0, 0.0, mix(pose('shock', t), dict(pose('stand', t), aL=(1.35, 0.35, 1.75, 0.2), aR=(1.35, 0.35, 1.75, 0.2)), k), t), me(t, None, -0.8, -0.4 + 1.2 * k, 1.25)); return s
def o_nob(u, b, t):                      # nobody move in: the queue stands still
    s = town(sc(lerp((9.4, 1.9, -4.2), (9.0, 1.9, -4.7), u), (6.7, 1.6, -9.3), night=0.4, t=t, fl=0.84)); B(s, stick3d(7.7, -7.7, math.pi + 0.35, dict(pose('arms', t), lean=0.0), t), me(t, None))
    for i, (x, z) in enumerate(((5.6, -10.0), (6.6, -10.4), (7.6, -10.2))): C(s, stick3d(x, z, 0.12, pose('stand' if i else 'shrug', t + i), t), folk(i + 1, t, 0, -0.2, -0.7, 1.25))
    return s
def o_der(u, b, t): return movein(u, b, t, 'DERION', 2, 12, '#e67e22', 0)
def o_hi(u, b, t):                       # very friendly, very scared
    s = town(sc(lerp((7.1, 1.65, -4.9), (6.95, 1.75, -5.3), u), (6.9, 1.77, -8.0), night=0.5, t=t, fl=1.0)); B(s, stick3d(7.0, -8.0, 0.0, pose('wave', t), t), me(t, None, 1.0, -1.0, 1.33, (0.9 * (math.sin(t * 9) > 0.2), 0))); return s
def o_s4(u, b, t): return step(u, b, t, 3, -11.6, 1.9, 0.9)
DX, DZ = H_ALL[0]
def o_open(u, b, t):                     # a beautiful morning, eyes closed
    s = town(sc(lerp((DX + 0.9, 1.5, 9.4), (DX + 0.6, 1.6, 8.9), u), (DX + 0.1, 1.55, 4.9), night=0.12, t=t, fl=0.92)); B(s, stick3d(DX, 4.95, 0.05, mix(pose('stand', t), pose('cheer', 0.0), ez(b / 0.5) * 0.9), t), me(t, None, 0.9, -0.3, 0.12)); return s
def o_right(u, b, t):                    # and he is right there (from the side, nose to nose)
    s = town(sc(lerp((DX + 5.0, 1.55, 5.7), (DX + 4.5, 1.65, 5.85), out(u)), (DX, 1.6, 6.15), night=0.35, t=t, fl=0.76, shake=0.10 * math.exp(-b * 5))); he(s, DX, 7.15, math.pi, pose('stand', t), t, 1.0, 0.0); s['glow'] = (DX, 0.5, 6.2, 0.35); A(s, stick3d(DX, 4.95, 0.0, pose('shock', t), t), me(t, None, -0.8, -1.0, 1.33)); return s
def o_250(u, b, t):                      # the hand goes to the hood
    s = town(sc(lerp((DX + 1.3, 1.9, 4.75), (DX + 0.8, 2.0, 5.0), u), (DX, 1.98, 8.2), night=0.6, t=t, fl=0.92)); he(s, DX, 8.2, math.pi, mix(pose('stand', t), pose('hood', t), ez((b - 0.35) / 0.7)), t, 0.95, 0.5); k = pp(t, at('two fifty')); return over(s, lambda c: tag(c, 540, 300, f'{IG} / 250', IGC, 70, k) if k else None)
L3 = H_ALL[IG:IG + 3]; LX_ = sum(p[0] for p in L3) / 3; LZ_ = sum(p[1] for p in L3) / 3
def o_three(u, b, t):                    # the next three lots
    s = town(sc((LX_ + 1.5 - u, 11.5 - 1.5 * u, LZ_ + 15 - 2 * u), (LX_, 0.4, LZ_), night=0.2, t=t, fl=0.80)); q = [(project(s, (x, 0.4, z)), i) for i, (x, z) in enumerate(L3)]
    return over(s, lambda c: [E.text(c, str(3 - i), p[0], p[1], 230 * pp(t, at("that's three") + 0.1 + 0.18 * i), "#ffe14d", stroke="#000000", sw=24) for p, i in q if p and pp(t, at("that's three") + 0.1 + 0.18 * i) > 0] and None)
def o_do(u, b, t):                       # hmm
    s = town(sc(lerp((7.5, 1.65, -5.1), (7.15, 1.75, -5.8), u), (7.0, 1.77, -8.0), night=0.4, t=t, fl=1.0)); B(s, stick3d(7.0, -8.0, 0.0, dict(pose('stand', t), aR=(0.75, 0.15, 2.45, -0.45), tilt=0.16 + 0.04 * math.sin(t * 3)), t), me(t, None, -0.3, 0.6 * math.sin(t * 4), 0.95, (0.7 * math.sin(t * 2), 0.6))); return s
def o_yes(u, b, t):                      # yes.
    s = town(sc(lerp((7.0, 1.75, -6.3), (7.0, 1.8, -6.5), u), (7.0, 1.85, -8.0), night=0.3, t=t, fl=1.0)); B(s, stick3d(7.0, -8.0, 0.0, pose('stand', t), t), me(t, None, 0.2, 0.5, 0.85)); return s
def o_obv(u, b, t):
    s = town(sc(lerp((6.4, 0.8, -4.3), (6.7, 1.0, -4.8), out(u)), (7.0, 1.85, -8.0), night=0.1, t=t, fl=0.88)); B(s, stick3d(7.0, -8.0, 0.0, pose('cheer', t), t), me(t, max(0.4, talk(t)), 1.0, -0.2, 1.2)); return s
T_B = at("and i'll build")
def o_you(u, b, t):                      # your house
    s = town(sc(lerp((8.9, 1.7, -3.7), (8.0, 1.75, -4.5), u), lerp((6.2, 1.75, -8.6), (5.7, 1.8, -8.6), u), night=0.1, t=t, fl=0.92)); g = newhouse(s, t, T_B + 0.3, 2); B(s, stick3d(7.0, -7.6, 0.42, mix(pose('talk', t), pose('present', t), ez((t - T_B) / 0.3)), t), me(t, None, 0.8, -0.2, 1.08)); s['labels'] = [sign((SPOT[0], 3.8, SPOT[1]), 'YOUR NAME', '#27ae60', (g - 0.6) * 4, 1.5)]; return s
MARK = (-10.35, -9.5, -8.65)
def marks(s, n, k=lambda i: 1.0):        # 3, 2, 1 painted on the road between him and us
    def f(c):
        for i, z in enumerate(MARK):
            p, q = project(s, (7.0, 0.02, z)), project(s, (7.0, 0.02, z + 0.3))
            if p and i >= n and k(i) > 0: E.text(c, str(3 - i), p[0], p[1], max(60, 0.40 * E.H * s['fl'] / p[2]) * k(i), "#ffe14d", stroke="#000000", sw=14)
    return over(s, f)
def o_3st(u, b, t):
    s = town(sc((7.0, 3.0 - 0.1 * u, -4.4 - 0.25 * u), (7.0, 0.9, -11.0), night=0.86, t=t, fl=0.86)); he(s, 7.0, -11.2, 0.0, pose('stand', t), t); T3 = at('three steps'); return marks(s, 0, lambda i: pp(t, T3 + 0.05 + 0.15 * i))
T_M = at('moved in')
def o_last(u, b, t):                     # a new house... and he steps
    v = ez((t - T_M - 0.42) / 0.28); land = t - T_M - 0.72; z = -11.2 + 0.9 * v; p = mix(pose('stand', t), dict(pose('stand', t), lL=(0.6, 0.05, 0.15, 0.04), lR=(-0.35, 0.05, -0.5, 0.04), lean=0.14), math.sin(math.pi * max(0.0, min(1.0, v))))
    s = town(sc((7.0, 2.9, -4.65 - 0.2 * u), (5.75, 0.9, -11.0), night=0.88, t=t, fl=0.86, shake=0.14 * math.exp(-land * 6) if land > 0 else 0.0)); g = grow(t, T_M - 0.15, 0.5); s['houses'] = s['houses'] + ([(SPOT[0], SPOT[1] - 1.8, 0.95 * g, 2)] if g > 0 else []); he(s, 7.0, z, 0.0, p, t, 0.9 + 0.3 * v, 0.5 + 0.3 * v); return marks(s, 1 if v > 0.7 else 0)

g = 0.04
SHOTS = hook_shots() + [(a - g, f, w) for a, f, w in ((at('but yesterday'), o_new, 1), (at('in one day'), o_day, 1), (at('and then it got'), o_weird, 0), (at("because there's this"), o_guy, 1), (at('and he just stands'), o_end, 0), (at('and then rose'), o_rose, 1), (at('and he takes'), o_s1, 0), (at('brielle'), o_bri, 1), (ST[1], o_s2, 0), (at('theophil'), o_theo, 1), (ST[2], o_s3, 0),
         (at("so i'm like"), o_stop, 1), (at('nobody move'), o_nob, 0), (at('and derion'), o_der, 1), (at('hi'), o_hi, 0), (ST[3], o_s4, 0), (at('and this morning'), o_open, 1), (at("and he's right"), o_right, 0), (at('because at two fifty'), o_250, 0), (at("that's three"), o_three, 1), (at('so do i'), o_do, 1), (at('yes'), o_yes, 0), (at('obviously'), o_obv, 0), (at('so follow me'), o_you, 1), (at("because he's three"), o_3st, 1), (at('and somebody just'), o_last, 0))]
S = {f.__name__: a for a, f, _ in SHOTS}
FX = hook_fx() + [("pop", at('i got fifty-eight') + 0.12 * i, 0.4) for i in range(8)] + [("ding", S['o_day'], 0.6), ("heartbeat", S['o_guy'], 0.8), ("riser", S['o_end'], 0.3), ("pop", S['o_rose'] + 0.1, 0.6), ("pop", S['o_bri'] + 0.1, 0.6), ("pop", S['o_theo'] + 0.1, 0.6), ("pop", S['o_der'] + 0.1, 0.6)] + [("boom", x + 0.38, v) for x, v in zip(ST, (0.6, 0.75, 0.9, 1.0))] + \
     [("boing", at('stop'), 0.5), ("boing", S['o_hi'], 0.4), ("ding", S['o_open'] + 0.2, 0.4), ("boom", S['o_right'], 1.0), ("heartbeat", S['o_right'] + 0.3, 0.7), ("riser", S['o_250'], 0.5)] + [("pop", at("that's three") + 0.1 + 0.18 * i, 0.55) for i in range(3)] + [("ding", S['o_yes'], 0.4), ("pop", S['o_obv'], 0.5), ("pop", T_B + 0.35, 0.6), ("ding", T_B + 0.75, 0.5), ("heartbeat", S['o_3st'], 0.8)] + [("tick", at('three steps') + 0.05 + 0.15 * i, 0.6) for i in range(3)] + [("pop", T_M - 0.1, 0.7), ("boom", T_M + 0.72, 1.0)]
hud.steps = [(0.0, None)]
STORY = story(SHOTS, FX, 'town3d_ig_story_2026_12_28', lambda x: 1 if x < S['o_weird'] or S['o_stop'] <= x < S['o_s4'] or S['o_three'] <= x < S['o_3st'] else 2)
if __name__ == '__main__': X_ = [x for x in SHOTS if x[1].__name__.startswith('o_')]; Z_ = [min([s[0] for s in SHOTS if s[0] > a] + [END]) for a, _, _ in X_]; print(','.join(str(int(30 * (a + (z - a) * k))) for (a, _, _), z in zip(X_, Z_) for k in (0.35, 0.88)), END, len(SHOTS), (NX, NZ), L3)
