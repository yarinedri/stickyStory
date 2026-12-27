# "He tried to steal a house" (YouTube town, 2026-12-27): Instagram Henry did not wait for 500. He pulled a whole house to the portal with a rope...
# and it does not fit. The street (with the real new neighbors Tahj and Jaxton) pulls it back out, it flies over Henry's head and lands upside down.
# Note on the door: "Next time, I'm taking the school." Last line: somebody pulls the rope back (who that is stays open).
# Renderer extras: fly / fly_rot (one loose, tilted house), rope (3D rope through up to 8 points).
# Run: STICKY_STATE=../state/town3d.json SSAA=2 FPS=60 python town3d.py town3d_story_2026_12_27 out.mp4 [frame list]
import os
os.environ['NARRATION'] = 'story_2026-12-27'
from rivalry_hook import *
assert (YT, IG) == (332, 189), 'the narration says 332 to 189'
HL = (2.5, 2.5); HC = 1                  # the stolen house: its lot and its colour
IG_LINES.append((at("why won't it") - 0.05, at('so i grab') - 0.05))
def nohouse(s, extra=()): s['houses'] = [h for h in s['houses'] if (h[0], h[1]) != HL] + list(extra); return s
def fly(s, x, y, z, yaw=0.0, pitch=0.0, roll=0.0, k=1.0): s['fly'] = (x, y, z, k); s['fly_rot'] = (yaw, pitch, roll, HC); return nohouse(s)
def rope(s, *pts, r=0.045): s['rope'] = [(x, y, z, r) for x, y, z in pts]; return s
PY, FK = 2.75, 1.42                      # the house in the hole: height of its middle, scale (it must look too big)
def stuck(s, t, w=1.0, z=PZ + 0.35): j = w * math.sin(t * 23) * max(0.0, math.sin(t * 2.7)); return fly(s, PX + 0.03 * j, PY, z + 0.05 * j, 0.0, 0.03 * j, 0.24 + 0.04 * j, FK)
KNOB = (PX, PY - 1.35, PZ + 1.95)        # the rope is tied to the door
def ps(a, w=0.0): return dict(pose('stand', 0), aL=(1.2, 0.1, 1.42, -0.12), aR=(1.45, 0.1, 1.5, -0.12), lean=-0.12 - 0.3 * a + 0.03 * w, lL=(0.55 * a + 0.1, 0.12, 0.25 * a, 0.1), lR=(-0.1 * a, 0.12, -0.55 * a, 0.1), bob=-0.12 * a + 0.02 * w, tilt=0.0)
def hands(J): return tuple((J[5] + J[8]) / 2)
RX = 0.0                                 # the pulling line: everybody at x = 0 behind Henry (towards +z), faces to the portal
def puller(s, z, t, who, a=1.0, side=0.16): J = stick3d(RX + side, z, math.pi, ps(a, math.sin(t * 13 + z)), t); (A if who is None else C)(s, J, henry(t, 0, -0.6, 1.0, 0.7) if who is None else folk(who, t, 0.2, -0.3, 0.9, 0.7)); return J
def gang(s, t, n, a=1.0, z0=-9.6):       # Henry and n neighbors on the rope
    J = puller(s, z0, t, None, a, 0.2); pts = [KNOB, hands(J)]
    for i in range(n): K = puller(s, z0 + 1.05 * (i + 1), t, i, a, 0.2 * (-1) ** (i + 1)); pts.append(hands(K))
    e = pts[-1]; pts += [(e[0], 0.5, e[2] + 0.7), (e[0] + 0.3, 0.05, e[2] + 1.6)]; rope(s, *pts[:8]); return J

def y_night(u, b, t):                    # last night: he sneaks through the town, a rope over his shoulder
    z = -12.0 + 2.0 * b; s = h_town(sc(lerp((3.4, 1.0, -5.6), (2.6, 1.3, -5.0), u), (0.3, 1.7, z), night=0.85, portal=1.0, t=t, fl=0.92), YT); J = stick3d(0.4, z, 0.25, dict(walk(2.0 * b, pose('stand', t), 2.0), aR=(1.1, 0.2, 2.2, -0.3), lean=0.22), t); B(s, J, insta(t, 0, 1.0, 0.9, 0.7, (0.8 * math.sin(t * 3), 0)))
    h = J[8]; return rope(s, tuple(h), (0.3, 1.0, z - 0.8), (0.1, 0.6, z - 1.8), (0.0, 1.6, PZ + 0.05))
def y_wait(u, b, t):                     # the rope goes around a house
    s = h_town(sc(lerp((-0.6, 1.5, 9.8), (0.2, 1.7, 9.2), u), (2.0, 1.6, 3.6), night=0.85, t=t, fl=0.95), YT); j = 0.03 * math.sin(t * 30) * ez((b - 0.3) / 0.2); nohouse(s, [(HL[0] + j, HL[1], 1.0, HC)]); J = stick3d(0.75, 5.0, -0.25, pose('hips', t), t); B(s, J, insta(t, 0, 1.0, 1.0, 0.75, (0.3, 0)))
    y = 1.05; return rope(s, (1.2, y, 3.62), (3.8, y, 3.62), (3.85, y, 1.4), (1.15, y, 1.4), (1.2, y, 3.62), (0.2, 0.5, 1.0), (0.0, 0.06, -1.0), r=0.06)
def y_morn(u, b, t):                     # a happy morning walk
    x = 6.6 - 1.5 * b; s = nohouse(h_town(sc((x - 3.3 + 0.5 * u, 1.45, 10.2), (x - 0.1, 1.5, 6.4), t=t, fl=0.95), YT)); A(s, stick3d(x, 6.4, -0.95, walk(1.5 * b, pose('wave', t), 1.5), t), henry(t, talk(t), 1.0, -0.3, 1.05, (-0.2, 0))); return s
def y_knock(u, b, t):                    # he knocks... on nothing
    s = nohouse(h_town(sc(lerp((-1.4, 1.5, 7.3), (-0.9, 1.6, 6.9), u), (2.3, 1.5, 4.1), t=t, fl=0.95), YT)); k = max(0.0, math.sin(t * 17)); A(s, stick3d(2.6, 4.7, math.pi + 0.35, dict(pose('stand', t), aR=(1.0, 0.1, 1.7 + 0.35 * k, 0.0)), t), henry(t, talk(t), 1.0, -0.2, 1.0)); return rope(s, (2.0, 0.05, 3.3), (1.2, 0.05, 2.6), (0.3, 0.05, 0.6), (0.0, 0.05, -4.0))
def y_nodoor(u, b, t):                   # from where the house was
    s = nohouse(h_town(sc(lerp((2.9, 1.6, 1.5), (2.65, 1.74, 2.3), u), (2.5, 1.74, 4.6), t=t, fl=1.0), YT)); k = max(0.0, math.sin(t * 17)) if t < at('door') else 0.0; A(s, stick3d(2.5, 4.6, math.pi, dict(pose('stand', t), aR=(1.0, 0.1, 1.7 + 0.35 * k, 0.0)), t), henry(t, talk(t), 0.0 - 0.5 * ez((t - at('door')) / 0.2), -0.8 * ez((t - at('door')) / 0.2), 1.0 + 0.3 * ez((t - at('door')) / 0.2))); return s
def dirt(s):                             # the mark the house left
    def f(c):
        q = [project(s, (HL[0] + x, 0.03, HL[1] + z)) for x, z in ((-1.35, -1.15), (1.35, -1.15), (1.35, 1.15), (-1.35, 1.15))]
        if all(q): c.move_to(*q[0][:2]); [c.line_to(*p[:2]) for p in q[1:]]; c.close_path(); E.src(c, (0.2, 0.12, 0.06, 0.85)); c.fill_preserve(); E.src(c, (0.1, 0.05, 0.02)); c.set_line_width(5); c.stroke()
    return h_over(s, f)
def y_gone(u, b, t):                     # from above: just a hole in the street
    s = nohouse(h_town(sc(lerp((4.4, 7.4, 12.4), (3.7, 6.4, 11.2), u), (1.7, 0.6, 2.9), t=t, fl=0.92), YT)); A(s, stick3d(0.35, 4.7, 0.35, pose('arms', t), t), henry(t, talk(t), -0.8, -0.9, 1.3)); dirt(s); return rope(s, (2.0, 0.05, 3.3), (1.2, 0.05, 2.6), (0.3, 0.05, 0.6), (0.0, 0.05, -4.0))
def y_rope(u, b, t):                     # he lifts it
    s = nohouse(h_town(sc(lerp((-1.5, 1.2, 10.4), (-0.9, 1.5, 9.8), u), (0.7, 1.45, 6.6), t=t, fl=0.98), YT)); k = ez(b / 0.35); J = stick3d(0.6, 6.6, -0.35, mix(pose('stand', t), pose('hold', t), k), t); A(s, J, henry(t, talk(t), -0.3, 0.7, 0.9, (-0.6, -0.7))); h = J[8]; return rope(s, (1.6, 0.05, 7.6), (0.9, 0.3 + 0.3 * k, 7.0), (h[0], h[1], h[2]), (-0.4, 0.5 * k + 0.05, 5.6), (-0.7, 0.05, 4.4))
def y_follow(u, b, t):                   # along the rope, hand over hand, with his back to... something pink
    z = -3.6 - 1.7 * b; s = nohouse(h_town(sc((1.3 - 0.5 * u, 1.5, z - 3.9), (0.05, 1.5, z), t=t, fl=0.95), YT)); J = stick3d(0.0, z, math.pi, walk(1.7 * b, pose('hold', t), 1.7), t); A(s, J, henry(t, talk(t), -0.2, 0.8 - 1.4 * ez((u - 0.6) / 0.3), 0.9 + 0.35 * ez((u - 0.6) / 0.3), (0, 0.2 - 0.6 * (u < 0.5)))); h = J[8]
    s['glow'] = (0.0, 1.4, z - 3.2, 0.0); return rope(s, (0.1, 0.05, z + 2.6), (0.0, 0.4, z + 1.0), tuple(h), (-0.05, 1.1, z - 1.6), (-0.5, 0.9, z - 5.0))
def y_there(u, b, t):                    # there it is
    s = stuck(h_town(sc(lerp((0.8, 1.6, -2.8), (0.5, 1.8, -4.2), out(b / 0.8)), (-0.05, 2.5, -14.0), night=0.15, portal=1.0, t=t, fl=0.92), YT), t, 0.4); A(s, stick3d(-0.75, -8.8, math.pi - 0.1, pose('arms' if b > 0.35 else 'stand', t), t), henry(t)); return rope(s, KNOB, (0.6, 0.5, -11.0), (0.9, 0.05, -9.6), (0.9, 0.05, -5.0))
def y_stuck(u, b, t):                    # wobbling, squeaking, not moving
    s = stuck(h_town(sc(lerp((2.4, 1.9, -6.9), (1.8, 2.2, -7.6), u), (0.0, 2.8, -13.6), night=0.15, portal=1.0, t=t, fl=0.9, shake=0.015), YT), t, 1.4); return s
def y_half(u, b, t):                     # from the side: half here, half gone
    s = stuck(h_town(sc(lerp((7.6, 2.4, -11.2), (7.0, 2.6, -12.0), u), (0.3, 2.5, -13.6), night=0.15, portal=1.0, t=t, fl=0.85), YT), t, 0.8); return s
def y_hear(u, b, t):                     # an ear on the door
    s = stuck(h_town(sc(lerp((3.4, 1.7, -8.4), (2.9, 1.8, -8.9), u), (0.9, 1.75, -11.6), night=0.15, portal=1.0, t=t, fl=0.95), YT), t, 1.0); A(s, stick3d(1.25, -11.0, 1.0, dict(pose('stand', t), aL=(0.9, 0.3, 2.4, 0.3), lean=0.0, tilt=-0.1), t), henry(t, talk(t), 0.0, 0.7, 0.9, (-0.9, 0.3))); return s
def y_fit(u, b, t):                      # the other side
    s = stuck(h_town(sc(lerp((1.5, 1.2, -20.4), (1.1, 1.45, -19.6), out(u)), (0.0, 2.05, -15.0), night=0.25, portal=1.0, t=t, fl=0.9, shake=0.03), IG, False), t, 1.6); J = stick3d(0.15, -17.0, math.pi, mix(pose('arms', t), pose('cover', t), ez((math.sin(t * 7) + 0.4) * 1.5)), t); B(s, J, insta(t, talk(t, 'ig'), -0.9, 1.0, 1.15)); return h_over(s, lambda c: E.rect(c, 0, 0, E.W, E.H, (0.95, 0.1, 0.5, 0.13)))
def line_town(cam, tgt, t, **k): return h_town(sc(cam, tgt, night=0.15, portal=1.0, t=t, **k), YT)
def y_grab(u, b, t):                     # he grabs it and pulls
    a = ez((t - at('and i pull')) / 0.3); s = stuck(line_town(lerp((3.9, 1.7, -5.6), (3.3, 1.6, -6.4), u), (0.2, 1.75, -10.6), t, fl=0.88), t, 0.5 + a); gang(s, t, 0, 0.15 + 0.85 * a); return s
def y_noth(u, b, t):                     # his face
    s = line_town(lerp((0.9, 1.5, -12.3), (0.7, 1.6, -11.9), u), (0.15, 1.5, -9.2), t, fl=0.95, shake=0.012); J = stick3d(0.2, -9.2, math.pi, ps(0.6, math.sin(t * 30)), t); A(s, J, henry(t, max(0.35, talk(t)), -0.9, 1.0, 0.25 if b < 0.55 else 1.2)); h = hands(J); return nohouse(rope(s, (0.1, 1.5, -13.4), h, (0.3, 0.4, -8.0), (0.5, 0.05, -7.0)))
def join(s, t, n, i, nm, col, t0):
    gang(s, t, n, 0.85); J = s['crowd'][i][0]; s['labels'] = [sign((J[0][0], J[0][1] + 0.75, J[0][2]), nm, col, (t - t0) * 6, 1.5)]; return nohouse(s)
def y_tahj(u, b, t): return join(line_town(lerp((3.0, 1.5, -10.8), (2.6, 1.6, -10.5), u), (0.0, 1.55, -8.5), t, fl=0.92), t, 1, 0, 'TAHJ', '#16a085', at('tahj'))
def y_jax(u, b, t): return join(line_town(lerp((-2.9, 1.5, -9.6), (-2.6, 1.6, -9.2), u), (0.0, 1.55, -7.1), t, fl=0.92), t, 2, 1, 'JAXTON', '#e67e22', at('jaxton'))
def y_all(u, b, t):                      # the whole street on one rope
    s = stuck(line_town(lerp((5.8, 7.0, 1.4), (5.0, 6.4, 0.4), u), (0.0, 1.3, -9.6), t, fl=0.95), t, 1.0); gang(s, t, 5, 0.75); return s
T3 = [a for a, _, w in [(x, 0, w) for (x, _, _), w in zip(WORDS, TEXT)] if w in ('three', 'two', 'one') and at('and the whole') < a < at('pull', 1)]
def y_321(u, b, t):                      # three, two, one
    s = line_town(lerp((1.9, 1.0, -12.4), (1.6, 1.25, -11.8), u), (0.05, 1.5, -8.8), t, fl=0.86, shake=0.01 + 0.02 * u); gang(s, t, 5, 0.3 + 0.3 * u); nohouse(s); i = max([0] + [k for k in range(len(T3)) if t >= T3[k] - 0.03]); k = E.ease_out_back(min(1, max(0.05, (t - T3[i] + 0.03) / 0.2)))
    return h_over(s, lambda c: E.text(c, str(3 - i), 540, 420, 330 * k, "#ffe14d", stroke="#000000", sw=26))
T_P = at('pull', 1)
def y_pull(u, b, t):                     # and it pops out
    v = max(0.0, t - T_P - 0.18); s = line_town(lerp((4.6, 1.6, -4.6), (4.2, 1.4, -5.4), out(u)), (0.0, 2.3 + 0.5 * u, -11.4), t, fl=0.84, shake=0.08 * math.exp(-v * 4) if v > 0 else 0.02); gang(s, t, 3, 1.0)
    if v <= 0: return stuck(s, t, 2.0)
    s['rope'] = s['rope'][1:]; return fly(s, 0.0, PY + 5.0 * v, PZ + 0.4 + 9.0 * v, 0.0, -2.2 * v, 0.24, FK)
def y_over(u, b, t):                     # over his head, right at us
    v = u * 0.85; s = h_town(sc(lerp((0.5, 0.75, -4.2), (0.3, 0.65, -4.4), u), lerp((0.1, 2.4, -10.9), (0.1, 3.4, -10.2), ez(u)), night=0.1, portal=1.0, t=t, fl=0.72, shake=0.02), YT); fly(s, 0.2 * v, 4.6 + 2.6 * v - 1.0 * v * v, -13.0 + 11.0 * v, 0.5 * v, -3.5 * v, 0.6 * v, 1.1)
    A(s, stick3d(0.0, -8.2, 0.0, dict(pose('cover', t), lean=-0.05, bob=-0.18, lL=(0.5, 0.2, -0.4, 0.1), lR=(0.5, 0.2, -0.4, 0.1)), t), henry(t, 0.7, -0.6, -1.0, 1.33, (0, 1.0)))
    for i, x in enumerate((-1.5, 1.5)): C(s, stick3d(x, -9.5, 0.0, pose('arms', t + i), t), folk(i, t, 0.8, -0.4, -0.8, 1.3))
    return s
T_LAND = at('exactly') + 0.1
UP = math.pi + 0.07
def updown(s): return fly(s, HL[0], 1.44, HL[1], 0.0, 0.0, UP, 1.0)
def y_land(u, b, t):                     # exactly where it was...
    v = (t - T_LAND); h = 1.44 + (7.5 * max(0.0, -v / 0.4) ** 1.2 if v < 0 else 0.22 * abs(math.sin(v * 9)) * math.exp(-v * 5)); s = h_town(sc(lerp((-0.3, 1.6, 9.7), (0.3, 1.8, 9.2), u), (2.1, 1.9, 2.8), t=t, fl=0.74, shake=0.12 * math.exp(-v * 5) if v > 0 else 0.0), YT); fly(s, HL[0], h, HL[1], 0.0, 0.0, UP + (0.25 * math.exp(-v * 4) * math.sin(v * 13) if v > 0 else -1.2 * v), 1.0); return s
def y_kind(u, b, t):                     # kind of
    s = updown(h_town(sc(lerp((0.3, 1.6, 11.4), (0.6, 1.7, 10.8), u), (1.45, 1.75, 4.0), t=t, fl=0.95), YT)); A(s, stick3d(0.2, 6.3, 0.1, dict(pose('hips', t), tilt=0.0), t), henry(t, talk(t), 0.3 - 0.7 * u, 0.9, 0.8, (0.9, 0))); return s
def y_note(u, b, t):                     # the note on the door (the door is up there now)
    t1 = at('next time'); s = updown(h_town(sc(lerp((3.6, 2.0, 6.7), (2.9, 2.35, 5.9), u), (2.5, 2.45, 3.5), t=t, fl=0.95), YT)); q = out((t - t1 + 0.35) / 0.35)
    def f(c):
        p = project(s, (HL[0] + 0.02, 2.75, HL[1] + 1.12)); x, y = p[0] + (540 - p[0]) * q, p[1] + (860 - p[1]) * q; k = 0.2 + 0.8 * q; c.save(); c.translate(x, y); c.rotate(-0.12 + 0.08 * q); c.scale(k, k); E.rrect(c, -372, -242, 760, 510, 14); E.src(c, (0, 0, 0, 0.35)); c.fill(); E.rrect(c, -380, -255, 760, 510, 14); E.src(c, "#f1e7cd"); c.fill()
        for i in range(6): E.line(c, [(-330, -180 + 74 * i), (330, -180 + 74 * i)], (0.55, 0.5, 0.4, 0.25), 3)
        for txt, y0, col, sz in (("NEXT TIME,", -120, "#1c1c1c", 104), ("I'M TAKING", 10, "#1c1c1c", 104), ("THE SCHOOL.", 145, "#c0186a", 108)): E.text(c, txt, 0, y0, sz, col)
        c.restore()
    return h_over(s, f)
def y_school(u, b, t):                   # the school, a rope already around the flag pole... no: just the school, and he gulps
    s = h_town(sc(lerp((-9.6, 1.4, -3.6), (-10.4, 1.7, -4.6), u), (-13.0, 2.4, -13.0), night=0.1, t=t, fl=0.85), YT); A(s, stick3d(-11.2, -7.4, 0.35, pose('shock', t), t), henry(t, talk(t), -0.8, -1.0, 1.33, (-0.9, 0))); return s
T_B = at("and i'll build")
def y_sub(u, b, t):                      # your house
    s = h_town(sc(lerp((8.9, 1.7, -3.7), (8.0, 1.75, -4.5), u), lerp((6.2, 1.75, -8.6), (5.7, 1.8, -8.6), u), t=t, fl=0.92), YT); g = grow(t, T_B + 0.35); s['houses'] = s['houses'] + ([(SPOT[0], SPOT[1], 0.95 * g, 5)] if g > 0 else [])
    A(s, stick3d(7.0, -7.6, 0.42, mix(pose('talk', t), pose('present', t), ez((t - T_B) / 0.3)), t), henry(t, talk(t), 0.8, -0.1, 1.08)); s['labels'] = [sign((SPOT[0], 3.8, SPOT[1]), 'YOUR NAME', '#27ae60', (g - 0.6) * 4, 1.5)]; return s
def y_way(u, b, t):                      # evening: he shows us the rope, a gap in the line next to him
    s = nohouse(h_town(sc(lerp((2.2, 1.6, -5.0), (1.6, 1.7, -5.6), u), (0.35, 1.7, -8.2), night=0.65, portal=1.0, t=t, fl=0.95), YT)); J = stick3d(0.4, -8.2, 0.2, pose('hold', t), t); A(s, J, henry(t, talk(t), -0.2, -0.4, 1.1)); h = J[8]; return rope(s, tuple(h), (h[0] - 0.2, 0.7, h[2] - 1.0), (0.0, 0.05, -10.4), (0.0, 0.4, -12.6), (0.0, 1.6, PZ + 0.05))
def y_still(u, b, t):                    # the rope goes into the dark hole
    s = nohouse(h_town(sc(lerp((1.6, 0.6, -8.2), (0.7, 0.9, -9.6), u), (0.0, 1.9, -14.0), night=0.9, portal=1.0, eyes=0.12, t=t, fl=0.92), YT)); return rope(s, (0.5, 0.05, -7.4), (0.0, 0.05, -10.6), (0.05, 0.35, -12.4), (0.0, 1.9, PZ + 0.05), r=0.06)
T_J = at('pulled back') - 0.02
def y_last(u, b, t):                     # it goes tight
    k = ez((t - T_J) / 0.12); v = max(0.0, t - T_J); z = -8.4 - 1.5 * min(0.6, v); s = nohouse(h_town(sc(lerp((3.5, 1.4, -4.6), (3.0, 1.5, -5.2), u), (0.15, 1.8, -9.7), night=0.9, portal=1.0, eyes=0.2 + 0.5 * k, t=t, fl=0.88, shake=0.05 * k * math.exp(-v * 2)), YT))
    J = stick3d(0.3, z, math.pi * k + 0.6 * (1 - k), mix(pose('hold', t), dict(ps(0.7, math.sin(t * 20)), lean=0.25), k), t); A(s, J, henry(t, max(talk(t) * (1 - k), 0.8 * k), -0.8, -1.0, 1.33, (-0.7 * (1 - k), 0))); h = hands(J) if k > 0.5 else tuple(J[8])
    return rope(s, h, (0.15, 0.6 + (1.05 if k > 0.5 else 0), -10.6), (0.0, 0.3 + 1.45 * k, -12.4), (0.0, 1.9, PZ + 0.05), r=0.055)

g_ = 0.04
SHOTS = hook_shots() + [(at(a) - g_, f, w) for a, f, w in (('and last night', y_night, 1), ("he didn't wait", y_wait, 0), ('so this morning', y_morn, 1), ("and i'm about", y_knock, 0), ("and there's no door", y_nodoor, 0), ("there's no house", y_gone, 0), ("and there's a rope", y_rope, 1), ('so i follow', y_follow, 1), ('and there it', y_there, 1), ('stuck', y_stuck, 0), ('halfway in', y_half, 0),
         ('and i can', y_hear, 0), ("why won't it", y_fit, 1), ('so i grab', y_grab, 1), ('nothing', y_noth, 0), ('and then tahj', y_tahj, 1), ('and jaxton', y_jax, 0), ('and the whole', y_all, 0))] + [(T3[0] - g_, y_321, 0), (T_P - g_, y_pull, 0)] + \
        [(at(a) - g_, f, w) for a, f, w in (('and the house flies', y_over, 0), ('and lands', y_land, 1), ('kind of', y_kind, 0), ("and there's a note", y_note, 0), ("i'm taking", y_school, 1), ('so subscribe', y_sub, 1), ('because i need', y_way, 1), ("it's still in", y_still, 0), ('and somebody just', y_last, 0))]
S = {f.__name__: a for a, f, _ in SHOTS}
FX = hook_fx() + [("heartbeat", S['y_night'], 0.7), ("riser", S['y_wait'], 0.4), ("knock", S['y_knock'] + 0.25, 0.25), ("boing", at('door') + 0.05, 0.5), ("boom", S['y_gone'], 0.5), ("ding", at('rope'), 0.3), ("boom", S['y_there'], 0.9), ("creak", S['y_stuck'], 0.7), ("creak", S['y_half'], 0.5), ("boing", S['y_fit'], 0.4), ("creak", S['y_grab'] + 0.5, 0.6), ("boing", S['y_noth'], 0.4), ("pop", at('tahj'), 0.5), ("pop", at('jaxton'), 0.5), ("riser", S['y_all'], 0.5)] + [("tick", x, 0.6) for x in T3] + \
     [("pop", T_P + 0.18, 1.0), ("boom", T_P + 0.2, 0.7), ("whoosh", S['y_over'], 0.9), ("whoosh", S['y_over'] + 0.5, 0.7), ("boom", T_LAND, 1.0), ("boing", S['y_kind'], 0.5), ("whoosh", at('next time') - 0.3, 0.5), ("boom", S['y_school'], 0.6), ("pop", T_B + 0.4, 0.6), ("ding", T_B + 0.8, 0.5), ("heartbeat", S['y_still'], 0.8), ("riser", S['y_still'] + 0.3, 0.5), ("creak", S['y_last'], 0.6), ("boom", T_J, 1.0)]
hud.steps = [(0.0, None)]
STORY = story(SHOTS, FX, 'town3d_story_2026_12_27', lambda x: 1 if x < at('so he snuck') or S['y_morn'] <= x < S['y_there'] or S['y_kind'] <= x < S['y_way'] else 2)
if __name__ == '__main__': print(','.join(str(int(30 * (a + (z - a) * k))) for (a, _, _), z in zip(SHOTS[12:], [s[0] for s in SHOTS[13:]] + [END]) for k in (0.3, 0.85)), END, len(SHOTS))
