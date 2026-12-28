# "Not a school" (YouTube town, 2026-12-28): the note said "Next time, I'm taking the school", so Henry has to hide a whole school in one day.
# His plan is one tiny sign: NOT A SCHOOL. Instagram Henry reads it, believes it and leaves. Then there are signs on everything (and on Henry: NOT HENRY).
# Last line: this morning there is one sign he did not write, on his own front door: NOT EMPTY. Who is inside stays open.
# plank() = a wooden sign drawn over the 3D picture (always in front, so nobody may walk in front of it).
# Run: STICKY_STATE=../state/town3d.json SSAA=2 FPS=60 python town3d.py town3d_story_2026_12_28 out.mp4 [frame list]
import os
os.environ['NARRATION'] = 'story_2026-12-28'
from rivalry_hook import *
assert (YT, IG) == (337, 247), 'the narration says 337 to 247'
NS1, NS2 = at('not a school'), at('not a school', 1)
IG_LINES += [(NS2 - 0.05, at('and he walks') - 0.05), (at("there's nothing") - 0.05, at('and he goes home') - 0.05)]
def pk(t, a, d=0.22): return E.ease_out_back(min(1, max(0.01, (t - a) / d))) if t > a else 0.0
def board(c, x, y, k, txt, col="#1c1c1c", rot=0.0, sz=92):   # 1 unit = 1 px at k = 1, the board is 480 wide
    if k <= 0: return
    L_ = txt.split('\n') if txt else []; h = 60 + 100 * max(2, len(L_)); c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    E.rrect(c, -248, -h / 2 - 8, 496, h + 16, 16); E.src(c, "#3a210f"); c.fill(); E.rrect(c, -240, -h / 2, 480, h, 12); E.src(c, "#d9a868"); c.fill()
    for i in range(1, 4): E.line(c, [(-230, -h / 2 + h * i / 4), (230, -h / 2 + h * i / 4)], (0.45, 0.27, 0.12, 0.35), 4)
    for i, q in enumerate(L_): E.text(c, q, 0, (i - (len(L_) - 1) / 2) * 100, min(sz, 820 / max(4, len(q))), col)
    c.restore()
def plank(c, s, P, txt, w=1.5, k=1.0, post=True, rot=0.0, col="#1c1c1c"):
    p = project(s, P)
    if p is None or k <= 0: return
    u = E.H * s.get('fl', 1.35) / p[2]; g = project(s, (P[0], 0.0, P[2]))
    if post and g: E.line(c, [(p[0], p[1]), (p[0] + (g[0] - p[0]) * k, p[1] + (g[1] - p[1]) * k)], "#3a210f", max(3, 0.11 * u)); E.line(c, [(p[0], p[1]), (p[0] + (g[0] - p[0]) * k, p[1] + (g[1] - p[1]) * k)], "#b98549", max(2, 0.075 * u))
    board(c, p[0], p[1], u * w / 480 * k, txt, col, rot)
def paper(c, x, y, k, rot, lines):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); E.rrect(c, -372, -242, 760, 510, 14); E.src(c, (0, 0, 0, 0.35)); c.fill(); E.rrect(c, -380, -255, 760, 510, 14); E.src(c, "#f1e7cd"); c.fill()
    for i in range(6): E.line(c, [(-330, -180 + 74 * i), (330, -180 + 74 * i)], (0.55, 0.5, 0.4, 0.25), 3)
    for txt, y0, col, sz in lines: E.text(c, txt, 0, y0, sz, col)
    c.restore()
def rope(s, *pts, r=0.045): s['rope'] = [(x, y, z, r) for x, y, z in pts]; return s
def town_(cam, tgt, t, **k): return h_town(sc(cam, tgt, t=t, **k), YT)

def n_catch(u, b, t):                    # yesterday he got 58
    s = h_town(sc(lerp((7.9, 1.3, -4.9), (7.4, 1.6, -5.6), u), (7.0, 1.72, -8.0), t=t, fl=0.98), IG, False); B(s, stick3d(7.0, -8.0, 0.05, pose('hips', t), t), insta(t, 0, 1.0, 1.0, 0.75)); k = pk(t, at("but he's catching") + 0.1)
    return h_over(s, lambda c: (E.rect(c, 0, 0, E.W, E.H, (0.95, 0.1, 0.5, 0.10)), E.text(c, '+58', 540, 285, 210 * k, "#ffffff", stroke=IGC, sw=26) if k else None))
def n_note(u, b, t):                     # the note
    s = town_(lerp((6.4, 1.5, -5.0), (6.8, 1.65, -5.6), u), (7.0, 1.62, -8.0), t, fl=0.98); J = stick3d(7.0, -8.0, 0.0, pose('hold', t), t); A(s, J, henry(t, talk(t), -0.3, 0.6 - 1.4 * u, 0.95 + 0.3 * u, (-0.4, -0.7))); q = out((t - at('next time') + 0.3) / 0.35); h = project(s, tuple(J[8]))
    return h_over(s, lambda c: paper(c, h[0] + (540 - h[0]) * q, h[1] + (1290 - h[1]) * q, 0.16 + 0.8 * q, 0.25 - 0.3 * q, (("NEXT TIME,", -120, "#1c1c1c", 104), ("I'M TAKING", 10, "#1c1c1c", 104), ("THE SCHOOL.", 145, "#c0186a", 108))))
def n_hide(u, b, t):                     # a whole school
    s = town_(lerp((-9.6, 1.0, -3.0), (-10.5, 1.3, -4.0), u), (-13.0, 2.9, -13.0), t, fl=0.80); A(s, stick3d(-11.2, -7.4, 0.35, pose('arms', t), t), henry(t, talk(t), -0.7, -0.9, 1.3)); return s
def n_day(u, b, t):
    s = town_(lerp((-11.8, 1.6, -4.7), (-12.1, 1.74, -5.3), out(u)), (-12.4, 1.78, -7.6), t, fl=1.0, shake=0.01); A(s, stick3d(-12.4, -7.6, 0.05, pose('cover', t), t), henry(t, talk(t), -0.9, -1.0, 1.33)); return s
def n_write(u, b, t):                    # he paints a sign
    s = town_(lerp((-12.7, 1.6, -4.6), (-12.5, 1.65, -4.9), u), (-12.4, 1.28, -7.6), t, fl=0.98); w = 0.12 * math.sin(t * 15) * (t > NS1 - 0.3); A(s, stick3d(-12.4, -7.6, 0.0, dict(pose('stand', t), aL=(0.9, 0.35, 1.2, 0.2), aR=(1.0, 0.2 + w, 1.5, 0.1 + w), lean=0.1, tilt=0.08 * math.sin(t * 5)), t), henry(t, talk(t), 0.9, 0.7, 0.8, (0.0, -0.8)))
    n = int(max(0.0, (t - NS1 + 0.3) / 0.9) * 13); full = "NOT A\nSCHOOL"
    return h_over(s, lambda c: board(c, 540, 1330, 1.45 * pk(t, at('so i get') + 0.15, 0.3), full[:max(0, min(12, n))] or None, rot=-0.03))
def n_plan(u, b, t):                     # one tiny sign, one giant school
    s = town_(lerp((-13.6, 1.0, -3.0), (-13.9, 1.2, -3.8), u), (-14.0, 2.7, -13.0), t, fl=0.78); A(s, stick3d(-15.0, -8.0, 0.12, pose('hips', t), t), henry(t, talk(t), 0.9, 0.7, 0.85)); return h_over(s, lambda c: plank(c, s, (-13.2, 1.15, -8.0), "NOT A\nSCHOOL", 1.45, 1.0, rot=0.05))
def n_dark(u, b, t):                     # out of the portal, a rope over his shoulder
    z = -12.6 + 1.7 * b; s = town_(lerp((2.6, 1.0, -5.4), (1.8, 1.25, -5.0), u), (0.2, 1.8, z), t, night=0.88 * ez(b / 0.35 + 0.3), portal=1.0, fl=0.9); J = stick3d(0.2, z, 0.15, dict(walk(1.7 * b, pose('stand', t), 1.7), aR=(1.1, 0.2, 2.2, -0.3), lean=0.2), t); B(s, J, insta(t, 0, 1.0, 1.0, 0.7, (0.7 * math.sin(t * 3), 0)))
    return rope(s, tuple(J[8]), (0.1, 1.0, z - 0.7), (0.05, 0.7, min(z - 1.4, -12.6)), (0.0, 1.7, PZ + 0.05))
def n_reads(u, b, t):                    # over his shoulder: the sign, the school
    z = -5.3 - 0.9 * min(1.0, b / 0.6); s = town_(lerp((-14.5, 1.9, -1.9), (-14.35, 1.95, -2.6), u), (-14.1, 2.1, -12.0), t, night=0.6, fl=0.85); B(s, stick3d(-14.98, z, math.pi - 0.35, walk(0.9 * min(0.6, b), pose('stand', t), 1.0) if b < 0.6 else dict(pose('stand', t), tilt=0.18), t), insta(t))
    return h_over(s, lambda c: plank(c, s, (-13.45, 1.3, -8.4), "NOT A\nSCHOOL", 1.7, 1.0, rot=0.05))
def n_huh(u, b, t):                      # his face
    k = ez((t - at('oh')) / 0.25); s = town_(lerp((-14.0, 1.5, -9.4), (-14.2, 1.65, -8.9), u), (-14.4, 1.72, -6.4), t, night=0.5, fl=1.0); th = dict(pose('stand', t), aR=(0.75, 0.15, 2.45, -0.45), tilt=0.2)
    B(s, stick3d(-14.4, -6.4, math.pi, mix(th, pose('shrug', t), k), t), insta(t, talk(t, 'ig'), -0.2 + 1.0 * k, 0.8 - 1.4 * k, 0.8 + 0.35 * k, (0.5 * (1 - k), 0.2))); return s
def n_away(u, b, t):                     # he leaves; Henry in front of us cannot believe it
    z = -5.6 + 1.9 * b; s = town_(lerp((-13.55, 1.6, -11.3), (-13.45, 1.7, -11.0), u), (-13.45, 1.7, -7.8), t, night=0.5, fl=0.9); B(s, stick3d(-14.55, z, 0.0, walk(1.9 * b, pose('stand', t), 1.9), t), insta(t)); A(s, stick3d(-13.0, -7.9, math.pi, mix(pose('cover', t), pose('fists', t), ez((b - 0.5) / 0.3)), t), henry(t, talk(t), 0.9, -0.7, 1.25, (0.8, 0))); return s
def n_work(u, b, t):
    s = town_(lerp((-13.4, 0.8, -3.9), (-13.45, 1.0, -4.3), u), (-13.45, 1.9, -8.0), t, night=0.2, fl=0.80); A(s, stick3d(-12.75, -8.0, 0.0, pose('cheer', t), t), henry(t, max(0.5, talk(t)), 1.0, -0.2, 1.15)); return h_over(s, lambda c: plank(c, s, (-14.1, 1.15, -8.0), "NOT A\nSCHOOL", 0.95, 1.0, rot=0.05 + 0.04 * math.sin(t * 9)))
def n_signs(u, b, t):                    # a sign on every roof
    s = town_(lerp((0.5, 8.4, 10.9), (0.1, 7.4, 10.2), u), (0.0, 0.9, 0.3), t, fl=0.72); H = [(-2.5, -2.5), (2.5, -2.5), (-2.5, 2.5), (2.5, 2.5)]
    return h_over(s, lambda c: [plank(c, s, (x * 0.88, 2.6, z + 1.0), "NOT A\nHOUSE", 1.95, pk(t, at('so i put') + 0.15 + 0.2 * i), False, 0.06 * (-1) ** i) for i, (x, z) in enumerate(H)] and None)
def hs(u, b, t, hx, hz, who, side, zoom):
    s = town_(lerp((hx + 0.1, 1.4, hz + 6.6), (hx + 0.1 * side, 1.5, hz + 6.0 - zoom), u), (hx + 0.42 * side, 1.45, hz + 1.2), t, fl=0.84); J = stick3d(hx + 1.3 * side, hz + 1.9, -0.15 * side, pose('present' if who is None else 'shrug', t), t)
    if who is None: A(s, J, henry(t, talk(t), 0.9, 0.4, 0.95))
    else: C(s, J, folk(who, t, 0.1, 0.0, -0.7, 1.25) | dict(look=(-0.8 * side, 0.0)))
    return h_over(s, lambda c: plank(c, s, (hx - 0.15 * side, 1.35, hz + 1.2), "NOT A\nHOUSE", 1.55, pk(b, 0.12), False, -0.05 * side))
def n_h1(u, b, t): return hs(u, b, t, 2.5, 2.5, None, 1, 0.0)
def n_h2(u, b, t): return hs(u, b, t, -16.5, 2.5, 2, 1, 0.4)
def n_park(u, b, t):
    s = town_(lerp((14.9, 2.3, 10.6), (14.6, 2.1, 9.8), u), (14.0, 1.5, 1.0), t, fl=0.88); C(s, stick3d(12.7, 3.3, 0.3, pose('shrug', t), t), folk(0, t, 0.2, -0.2, -0.6, 1.2)); C(s, stick3d(15.8, 3.1, -0.3, pose('stand', t), t), folk(1, t, 0, 0.3, 0.6, 1.0)); return h_over(s, lambda c: plank(c, s, (14.25, 1.2, 4.7), "NOT A\nPARK", 1.7, pk(b, 0.12), True, 0.04))
def n_me(u, b, t):                       # and one on me
    k = pk(t, at('not henry') - 0.1); s = town_(lerp((7.2, 1.5, -4.7), (7.05, 1.62, -5.2), u), (7.0, 1.5, -8.0), t, fl=0.95); A(s, stick3d(7.0, -8.0, 0.0, dict(pose('stand', t), aL=(0.75, 0.25, 1.75, -0.1), aR=(0.75, 0.25, 1.75, -0.1), tilt=0.1 * math.sin(t * 5)), t), henry(t, talk(t), 1.0, 0.8, 0.85)); return h_over(s, lambda c: plank(c, s, (7.0, 1.02, -7.45), "NOT\nHENRY", 0.98, k, False, -0.04))
def n_circ(u, b, t):                     # he walks in circles, Henry stands there with his sign
    a = -2.4 * b - 0.6; r = 1.45; X, Z = 6.6 + r * math.sin(a), -6.2 + 0.8 * r * math.cos(a); s = town_(lerp((7.0, 6.4, 1.5), (7.0, 5.9, 0.9), u), (7.0, 0.9, -8.2), t, night=0.6, fl=0.85); B(s, stick3d(X, Z, a - math.pi / 2, walk(2.9 * b, pose('shrug' if b % 1.0 > 0.5 else 'stand', t), 1.8), t), insta(t, 0, -0.4, 0.7, 1.1, (0.8 * math.sin(t * 5), 0)))
    A(s, stick3d(8.6, -11.0, -0.1, pose('stand', t), t), henry(t, 0, 0.9, -0.3, 1.2, (-0.8 * math.sin(a), 0)))
    return h_over(s, lambda c: [plank(c, s, P, x, w, 1.0, p, q) for P, x, w, p, q in (((4.8, 1.3, -11.4), "NOT A\nHOUSE", 1.5, True, -0.05), ((6.7, 1.3, -12.4), "NOT A\nTREE", 1.5, True, 0.04), ((8.6, 1.0, -10.5), "NOT\nHENRY", 1.0, False, 0.03))] and None)
def n_noth(u, b, t):
    s = town_(lerp((7.2, 1.0, -4.2), (7.0, 1.2, -4.8), out(u)), (7.0, 1.95, -8.0), t, night=0.6, fl=0.88, shake=0.015); B(s, stick3d(7.0, -8.0, 0.0, pose('arms', t), t), insta(t, talk(t, 'ig'), -0.9, 1.0, 1.2)); return h_over(s, lambda c: [plank(c, s, (x, 3.75, -10.5), q, 1.45, 1.0, False, r) for x, q, r in ((5.95, "NOT A\nHOUSE", -0.06), (8.05, "NOT A\nROAD", 0.05))] and None)
def n_home(u, b, t):                     # back into the hole, the rope behind him
    z = -9.0 - 2.3 * b; s = town_(lerp((1.7, 1.3, -4.8), (1.2, 1.6, -5.6), u), (0.0, 2.2, -13.0), t, night=0.6, portal=1.0, fl=0.9); J = stick3d(0.0, z, math.pi, walk(2.3 * b, pose('sad', t), 2.0), t); B(s, J, insta(t)); return rope(s, tuple(J[8]), (0.35, 0.3, z + 0.7), (0.5, 0.05, z + 1.5), (0.2, 0.05, z + 2.6))
T_B, T_S = at("and i'll build"), at('with a sign')
def n_sub(u, b, t):                      # your house, with a sign
    s = town_(lerp((8.9, 1.7, -3.7), (8.0, 1.75, -4.5), u), lerp((6.2, 1.75, -8.6), (5.6, 1.8, -8.6), u), t, fl=0.90); g = grow(t, T_B + 0.3); s['houses'] = s['houses'] + ([(SPOT[0], SPOT[1], 0.95 * g, 5)] if g > 0 else [])
    A(s, stick3d(7.0, -7.6, 0.42, mix(pose('talk', t), pose('present', t), ez((t - T_B) / 0.3)), t), henry(t, talk(t), 0.8, -0.1, 1.08)); return h_over(s, lambda c: plank(c, s, (4.35, 1.35, -9.0), "YOUR\nNAME", 1.75, pk(t, T_S - 0.05), True, 0.04, "#1d7a3f"))
HX, HZ = H_ALL[0]
def n_morn(u, b, t):                     # something is wrong
    s = town_(lerp((HX + 0.7, 1.6, 9.2), (HX + 0.2, 1.72, 8.7), u), (HX, 1.76, 6.2), t, night=0.45, fl=0.98); A(s, stick3d(HX, 6.2, 0.05, mix(pose('talk', t), pose('stand', t), u), t), henry(t, talk(t), 0.1 - 0.7 * u, 0.2 - 0.9 * u, 1.0 + 0.25 * u, (0.6 * math.sin(t * 3), 0))); return s
DOOR = (HX, 0.98, HZ + 1.25)
def n_door(u, b, t):                     # over his shoulder: his own door
    s = town_(lerp((HX + 0.1, 1.9, 10.3), (HX, 1.8, 9.5), u), (HX - 0.1, 1.3, 3.5), t, night=0.62, fl=0.92); A(s, stick3d(HX - 0.95, 6.4 - 0.3 * u, math.pi - 0.2, pose('stand', t), t), henry(t)); return h_over(s, lambda c: plank(c, s, DOOR, None, 0.95, 1.0, False, 0.07))
T_N = at('not empty')
def n_last(u, b, t):                     # NOT EMPTY... and something looks out of the window
    s = town_(lerp((HX + 0.05, 1.25, 7.3), (HX + 0.1, 1.2, 6.4), u), (HX + 0.1, 1.2, 3.5), t, night=0.82, fl=0.95, shake=0.006); k = ez((t - T_N - 0.55) / 0.12)
    def f(c):
        for sx in (-0.72, 0.72):
            q = [project(s, (HX + sx + x, 1.25 + y, HZ + 1.07)) for x, y in ((-.2, -.2), (.2, -.2), (.2, .2), (-.2, .2))]; c.move_to(*q[0][:2]); [c.line_to(*p[:2]) for p in q[1:]]; c.close_path(); E.src(c, (0.01, 0.01, 0.02, 0.92)); c.fill()
        if k > 0:
            for ex in (-0.075, 0.075):
                p = project(s, (HX + 0.72 + ex, 1.27, HZ + 1.08)); r = 0.036 * E.H * s['fl'] / p[2]
                for m_, a in ((2.4, 0.2), (1.6, 0.35), (1.0, 1.0)): c.save(); c.translate(p[0], p[1]); c.scale(1, max(0.05, k)); c.new_path(); c.arc(0, 0, r * m_, 0, 7); c.restore(); E.src(c, (1.0, 0.08, 0.05, a)); c.fill()
        plank(c, s, DOOR, "NOT\nEMPTY", 0.98, 1.0, False, 0.07, "#b01010")
    return h_over(s, f)

g_ = 0.04
SHOTS = hook_shots() + [(at(a) - g_, f, w) for a, f, w in (("but he's catching", n_catch, 0), ('and yesterday', n_note, 1), ('so now i have', n_hide, 1), ('in one day', n_day, 0), ('so i get a sign', n_write, 0), ("that's it", n_plan, 0), ('and it gets dark', n_dark, 1), ('and he reads', n_reads, 1))] + [(NS2 - g_, n_huh, 0)] + \
        [(at(a) - g_, f, w) for a, f, w in (('and he walks', n_away, 0), ('it worked', n_work, 1), ('so i put', n_signs, 1), ('not a house', n_h1, 0))] + [(at('not a house', 1) - g_, n_h2, 1)] + \
        [(at(a) - g_, f, w) for a, f, w in (('not a park', n_park, 1), ('and one on', n_me, 1), ("and he's walking", n_circ, 1), ("there's nothing", n_noth, 0), ('and he goes home', n_home, 1), ('so subscribe', n_sub, 1), ('because this morning', n_morn, 1), ("it's on my", n_door, 0), ('not empty', n_last, 0))]
SHOTS.sort(key=lambda x: x[0])
S = {f.__name__: a for a, f, _ in SHOTS}
FX = hook_fx() + [("pop", S['n_catch'] + 0.15, 0.5), ("whoosh", at('next time') - 0.3, 0.5), ("boom", S['n_hide'], 0.6), ("boing", S['n_day'], 0.35), ("pop", at('so i get') + 0.2, 0.5), ("ding", S['n_plan'] + 0.2, 0.5), ("heartbeat", S['n_dark'], 0.8), ("creak", S['n_reads'], 0.4), ("boing", at('oh'), 0.45), ("ding", S['n_work'], 0.6)] + [("pop", S['n_signs'] + 0.19 + 0.2 * i, 0.5) for i in range(4)] + \
     [("knock", S['n_h1'] + 0.1, 0.5), ("knock", S['n_h2'] + 0.1, 0.5), ("knock", S['n_park'] + 0.1, 0.5), ("pop", at('not henry') - 0.05, 0.7), ("boing", S['n_circ'] + 0.3, 0.35), ("boing", S['n_noth'], 0.4), ("whoosh", S['n_home'] + 0.6, 0.5), ("pop", T_B + 0.35, 0.6), ("knock", T_S, 0.6), ("heartbeat", S['n_morn'], 0.7), ("riser", S['n_door'] - 0.2, 0.6), ("boom", T_N, 0.9), ("creak", T_N + 0.4, 0.6), ("boom", T_N + 0.6, 0.8)]
hud.steps = [(0.0, None)]
STORY = story(SHOTS, FX, 'town3d_story_2026_12_28', lambda x: 1 if x < at('so he snuck') or S['n_note'] <= x < S['n_dark'] or S['n_huh'] <= x < S['n_morn'] else 2)
if __name__ == '__main__': X_ = [x for x in SHOTS if x[1].__name__.startswith('n_')]; Z_ = [min([s[0] for s in SHOTS if s[0] > a] + [END]) for a, _, _ in X_]; print(','.join(str(int(30 * (a + (z - a) * k))) for (a, _, _), z in zip(X_, Z_) for k in (0.35, 0.85)), END, len(SHOTS))
