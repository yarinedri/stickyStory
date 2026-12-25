# "Every light in my town went out" (YouTube town, 2026-12-25): next chapter toward 500. Christmas Eve: Henry hangs lights on every house
# because the eyes hate our lights; the lights die one after the other from the portal outwards, and all the eyes stare at the one empty lot.
# The new neighbor Ryan comes with a tiny lamp, the lights come back... only the empty lot stays dark. That lot is the viewer's.
# Nothing came out and nothing is decided about the ending (ask the user before 500). Real count and the real new neighbor of the day (Ryan).
# User, 2026-12-25: every video opens with "In this town, every new subscriber adds a house", then a short recap of what happened so far.
# Shader extras: xmas (bulbs on the roofs), wout (blackout ring around the portal: dark from radius y to x).
# Run: STICKY_STATE=../state/town3d.json SSAA=2 FPS=60 python town3d.py town3d_story_2026_12_25 out.mp4 [frame list]
import os
os.environ['NARRATION'] = 'story_2026-12-25'
from story_kit import *
import cairo
COUNT = 285; assert TODAY['subscribers'] == COUNT, f'the narration says {COUNT}'

LOT = (3.4, -10.6)                       # the empty lot, right beside the portal
def bulbs(s, on=1.0, dark=0.0, lit=0.0): s['xmas'] = on; s['wout'] = (dark, lit); return s
def empty(s, k=1.0, name='EMPTY LOT', a=0.0):
    s['lots'] = [(LOT[0], LOT[1], k, 0.0)]
    if a > 0: s['labels'] = list(s.get('labels', [])) + [sign((LOT[0] + 0.4, 2.3, LOT[1] + 0.4), name, '#8a0f0f', a, 1.5)]
    return s
def lamp(s, P, k=1.0, R=520):            # a small warm light in the air at P (in front of the picture)
    pr = project(s, P); prev = s.get('overlay')
    def ov(c, q, bt, tt):
        if prev: prev(c, q, bt, tt)
        if not pr or k <= 0.01: return
        z = 6.0 / max(2.0, pr[2]); r = R * z * (1 + 0.03 * math.sin(tt * 13)); g = cairo.RadialGradient(pr[0], pr[1], 0, pr[0], pr[1], r)
        for o, a in ((0, 0.95), (0.10, 0.6), (0.35, 0.22), (1, 0)): g.add_color_stop_rgba(o, 1.0, 0.8, 0.4, a * k)
        c.set_operator(cairo.OPERATOR_SCREEN); c.set_source(g); c.arc(pr[0], pr[1], r, 0, 6.3); c.fill(); c.set_operator(cairo.OPERATOR_OVER)
        w = 17 * z * 1.9; x, y = pr[0], pr[1]                                  # the lantern itself
        E.rrect(c, x - w, y - w * 1.2, 2 * w, 2.4 * w, 0.4 * w); E.src(c, (1.0, 0.9, 0.55)); c.fill_preserve(); E.src(c, (0.1, 0.06, 0.03)); c.set_line_width(0.28 * w); c.stroke()
        E.rrect(c, x - 1.2 * w, y - 1.6 * w, 2.4 * w, 0.5 * w, 0.2 * w); E.src(c, (0.1, 0.06, 0.03)); c.fill()
    s['overlay'] = ov; return s
def flash(s, k):                         # a blink of darkness when a light dies
    prev = s.get('overlay')
    def ov(c, q, bt, tt):
        if prev: prev(c, q, bt, tt)
        if k > 0.01: E.rect(c, 0, 0, E.W, E.H, (0, 0, 0.02, k))
    s['overlay'] = ov; return s

# ---------------------------------------------------------------- when the lights go out
T1, T2, T3 = at('dark') + 0.02, at('and another one') + 0.26, at('and then the whole') + 0.25

# ---------------------------------------------------------------- the shots
def s_adds(u, b, t):                     # the fixed opening: house after house springs up along a sunny street
    col = sorted((p for p in RES_LOTS if abs(p[0] + 28) < 4), key=lambda p: -p[1]); nm = {p: r for p, r in zip(RES_LOTS, RES)}
    pop = {p: grow(b, 0.12 + 0.13 * i, 0.6) for i, p in enumerate(col)}; z = 38 - 9.5 * u
    s = sc((-28.0 + 1.5 * u, 11.5 - 2.5 * u, z), (-28.0, 0.8, z - 17), pop=pop, t=t, fl=0.95)
    s['labels'] = [sign((p[0], 4.0, p[1]), nm[p].get('say_as') or nm[p]['name'], ["#2f7cf6", "#e67e22", "#16a085", "#c0392b"][i % 4], (pop[p] - 0.6) * 4, 1.9) for i, p in enumerate(col) if nm[p].get('name') and z - 24 < p[1] < z - 8]
    return s
def s_sofar(u, b, t):                    # Henry to us
    s = sc(lerp((6.0, 1.55, -4.5), (6.7, 1.75, -5.4), u), (7.0, 1.74, -8.4), night=0.1, t=t, fl=1.08)
    A(s, stick3d(7.0, -7.9, -0.08, pose('talk', t), t), henry(t, talk(t), 0.5, 0.3, 1.08)); return s
def s_stranger(u, b, t):                 # recap: he walks out of the dark
    z = -12.0 + 1.5 * b; s = sc((7.9 - 0.5 * u, 0.75 + 0.3 * u, z + 5.2 - 0.9 * u), (7.0, 1.75, z), night=0.5 + 0.45 * ez(b / 0.5), t=t, fl=1.1)
    B(s, stick3d(7.0, z, 0.0, walk(1.5 * b, pose('stand', t), 1.5), t, s=1.15), hooded(0.85)); s['glow'] = (7.0, 0.3, z + 0.9, 0.45); return s
def s_hood(u, b, t):                     # recap: the hand goes to the hood
    s = sc(lerp((12.7, 1.5, -5.4), (13.6, 1.95, -6.9), u), (14.0, 2.05, -9.9), night=0.75, t=t, fl=1.15)
    B(s, stick3d(14.0, -9.9, -0.05, mix(pose('stand', t), pose('hood', t), ez((b - 0.7) / 0.7)), t, s=1.15), hooded(0.85)); s['glow'] = (14.0, 0.4, -8.6, 0.5); return s
def s_him(u, b, t):                      # recap: Henry from Instagram
    k = out(b / 0.5); s = sc(lerp((14.0, 2.0, -6.6), (14.2, 1.95, -7.3), out(b / 0.35) * 0.8 + 0.2 * u), (14.0, 1.93, -9.9), night=0.75 * (1 - k), t=t, fl=1.1, shake=0.05 * math.exp(-b * 5))
    B(s, stick3d(14.0, -9.9, 0.05, mix(pose('arms', t), pose('hips', t), ez((b - 0.35) / 0.4)), t, s=1.15 - 0.15 * k), insta(t, 0, 0.95, 0.55, 0.95), dark=1.0 - k)
    s['labels'] = [sign((14.0, 2.75, -9.9), 'HENRY FROM INSTAGRAM', '#e1306c', (b - 0.45) * 5, 1.1)]; return s
def s_rip(u, b, t):                      # recap: the portal tears open
    o = grow(b, 0.25, 0.8); s = sc(lerp((0.7, 1.1, -3.3), (0.1, 1.7, -4.3), u), (0.15, 2.75, -14.0), night=0.8, portal=max(0.0, o), t=t, fl=0.92, shake=0.10 * math.exp(-max(0, b - 0.25) * 2.0) if b > 0.25 else 0.0)
    B(s, stick3d(-0.95, -9.9, math.pi, mix(pose('stand', t), pose('arms', t), ez(b / 0.3)), t), insta(t)); return s
def s_walkin(u, b, t):                   # recap: he strolls in
    z = -10.6 - 2.4 * b; s = sc(lerp((-2.6, 1.5, -6.6), (-1.7, 1.9, -8.6), u), (0.1, 2.3, -14.0), night=0.8, portal=1.0, t=t, fl=0.92)
    if z > PZ - 0.9: B(s, stick3d(0.2, z, math.pi, walk(2.4 * b, pose('stand', t), 2.0), t), insta(t))
    return s
def s_eyes(u, b, t):
    s = sc(lerp((0.7, 2.6, -8.6), (0.05, 2.9, -10.6), out(u)), (0.0, 2.95, -14.0), night=0.95, portal=1.0, eyes=0.1 + 0.75 * ez(b / 0.6), t=t, fl=1.0); return s
def s_take(u, b, t):                     # low over the roofs toward the hole
    s = sc(lerp((5.5, 8.0, 15.5), (1.5, 6.0, 8.0), u), (0.0, 2.4, -14.0), night=0.85, portal=1.0, pr=PR * (1 + 0.4 * u), eyes=0.8, t=t, fl=0.95, shake=0.02 + 0.03 * u); return s
def s_hate(u, b, t):
    s = sc(lerp((7.8, 1.5, -5.1), (7.25, 1.7, -5.8), out(u)), (7.0, 1.75, -8.0), night=0.6, t=t, fl=1.12)
    A(s, stick3d(7.0, -7.9, 0.05, pose('fists', t), t), henry(t, talk(t), 0.9, 0.8, 1.15)); return s
def s_perfect(u, b, t):                  # Christmas Eve, a bundle of lights on his shoulder
    s = sc(lerp((5.4, 1.0, 9.6), (6.4, 1.5, 9.9), u), (7.0, 1.6, 6.4), night=0.6, t=t, fl=1.0)
    A(s, stick3d(7.0, 6.5, -0.15, mix(pose('talk', t), pose('hips', t), ez((b - 1.9) / 0.3)), t), henry(t, talk(t), 0.8, 0.5, 1.05)); return bulbs(s, 0.0)
T_L = at('lights on every')
def s_lights(u, b, t):                   # house after house gets its lights, low flight over the street
    z = 37 - 9.0 * u; s = sc((-26.0 + 2.5 * u, 8.5 - 2.0 * u, z), (-28.0, 1.2, z - 15), night=0.78, t=t, fl=0.95); d = 24 + 62 * out(b / 1.1); return bulbs(s, 1.0, 200, d)
def s_shut(u, b, t):                     # all the eyes are shut
    k = ez((t - at('are shut')) / 0.4); s = sc(lerp((-0.7, 2.7, -8.6), (0.2, 2.8, -9.8), u), (0.0, 2.95, -14.0), night=0.85, portal=1.0, eyes=0.85 * (1 - k), t=t, fl=1.0); return bulbs(s)
def s_sing(u, b, t):                     # he sings and dances in front of the glowing houses, neighbors join in
    w = math.sin(t * 8.5); s = sc(lerp((5.7, 1.0, 14.2), (8.0, 1.2, 14.0), u), (7.0, 1.75, 9.6), night=0.6, t=t, fl=0.95); p = pose('stand', t)
    p.update(aL=(0.3, 1.6 + 0.5 * w, 0.4, 2.4 + 0.5 * w), aR=(0.3, 1.6 - 0.5 * w, 0.4, 2.4 - 0.5 * w), lL=(0.35 * max(0, w), 0.2, -0.3 * max(0, w), 0.1), lR=(0.35 * max(0, -w), 0.2, -0.3 * max(0, -w), 0.1), tilt=0.22 * w, bob=0.09 * abs(w))
    A(s, stick3d(7.0, 10.2, 0.3 * w, p, t), henry(t, 0.35 + 0.65 * talk(t), 1.0, 0.7, 1.0))
    for i, x in enumerate((5.75, 8.25)): C(s, stick3d(x, 9.0, 0.1 * w, pose('cheer', t + 0.2 * i), t), folk(i + 1, t, 0.7, 1.0))
    return bulbs(s)
def s_first(u, b, t):                    # one house: click, dark (the back row near the portal goes first)
    s = sc(lerp((-8.2, 3.0, 2.2), (-7.2, 2.8, 1.6), u), (-2.6, 1.9, -2.6), night=0.8, t=t, fl=1.0); return flash(bulbs(s, 1.0, 14.2 if t >= T1 else 0.0), 0.7 * math.exp(-(t - T1) * 9) if t >= T1 else 0.0)
def s_second(u, b, t):
    s = sc(lerp((-14.4, 2.1, 9.6), (-13.3, 2.0, 8.8), u), (-11.6, 1.9, 2.5), night=0.8 + 0.08 * (t >= T2), t=t, fl=0.95); s = bulbs(s, 1.0, 200.0 if t >= T2 else 0.0); return flash(s, 0.75 * math.exp(-(t - T2) * 9) if t >= T2 else 0.0)
def s_street(u, b, t):                   # the dark runs up the street towards us
    s = sc((1.5 - 1.5 * u, 9.0 - 1.0 * u, 42 - 3.0 * u), (0.0, 0.8, 20), night=0.78 + 0.15 * ez((t - T3) / 1.2), portal=1.0, eyes=0.3, t=t, fl=0.95, fog=FAR); return bulbs(s, 1.0, 16 + 48 * ez((t - T3) / 1.25))
def s_quiet(u, b, t):                    # Henry alone in the dark
    s = sc(lerp((1.2, 1.7, -4.3), (0.55, 1.78, -5.4), u), (0.3, 1.8, -8.3), night=0.93, portal=0.0, t=t, fl=1.05)
    A(s, stick3d(0.3, -8.0, 0.0, pose('stand', t), t), henry(t, 0.6 * talk(t), -0.6, -0.8, 1.3, (0.8 * math.sin(t * 2.6), 0))); return bulbs(s, 1.0, 200)
def s_turn(u, b, t):                     # he turns around... over his shoulder: every eye is open
    k = ez(b / 0.45); s = sc(lerp((1.6, 2.1, -5.4), (0.95, 2.15, -6.6), u), (0.0, 2.75, -14.0), night=0.95, portal=1.0, eyes=0.95 * ez((t - at('and every eye')) / 0.35), t=t, fl=0.98)
    A(s, stick3d(0.05, -8.9, math.pi * k, pose('stand', t), t), henry(t, 0, -0.8, -1, 1.3)); s['glow'] = (0.0, 2.2, -12.4, 0.35); return bulbs(s, 1.0, 200)
def s_notme(u, b, t):                    # his face: not at me?
    s = sc(lerp((-0.5, 1.74, -11.1), (-0.05, 1.8, -10.6), u), (0.0, 1.78, -9.0), night=0.88, t=t, fl=1.18)
    A(s, stick3d(0.0, -9.0, math.pi, mix(pose('stand', t), pose('shrug', t), ez((b - 0.5) / 0.3)), t), henry(t, talk(t), -0.7, -0.6, 1.3, (-0.85 * ez((b - 0.75) / 0.25), 0))); s['glow'] = (0.0, 1.6, -11.6, 0.6); return bulbs(s, 1.0, 200)
T_LOT = at('one empty lot')
def s_lot(u, b, t):                      # from the portal: down to the empty lot
    s = sc(lerp((-2.2, 3.6, -5.2), (0.6, 2.6, -5.4), ez(u)), lerp((0.3, 2.8, -14.0), (3.8, 1.5, -10.9), ez(b / 0.9)), night=0.9, portal=1.0, eyes=0.95, t=t, fl=0.95); s['glow'] = (LOT[0], 1.6, LOT[1] + 1.0, 0.55); return empty(bulbs(s, 1.0, 200), a=(t - T_LOT) * 6)
def s_nobody(u, b, t):                   # around the empty lot
    a = 0.75 - 0.7 * u; s = sc((LOT[0] + 0.6 + 4.4 * math.sin(a), 1.1 + 0.4 * u, LOT[1] + 4.4 * math.cos(a)), (LOT[0] + 0.5, 1.15, LOT[1]), night=0.86, portal=1.0, eyes=0.95, t=t, fl=0.95); s['glow'] = (LOT[0], 1.4, LOT[1] + 1.2, 0.6); return empty(bulbs(s, 1.0, 200))
def s_steps(u, b, t):                    # footsteps: he freezes; a small light comes closer behind him
    z = -17.5 + 1.55 * b; s = sc(lerp((6.1, 1.75, -4.4), (6.3, 1.8, -5.1), u), (6.62, 1.75, -9.0), night=0.93, hall=1.0, t=t, fl=1.08)
    A(s, stick3d(6.98, -7.9, 0.0, pose('stand', t), t), henry(t, 0.4 * talk(t), -0.8, -1.0, 1.33, (-0.8 * ez((b - 0.4) / 0.3), 0))); J = stick3d(5.95, z, 0.0, walk(1.55 * b, pose('hold', t), 1.55), t); C(s, J, folk(3, t, 0, 0.2)); h = J[8]
    s = bulbs(s, 1.0, 200); return lamp(s, (h[0], h[1] - 0.12, h[2] + 0.08), min(1.0, b / 0.3))
def s_ryan(u, b, t):                     # it's Ryan
    s = sc(lerp((6.0, 1.25, -4.9), (6.7, 1.55, -5.5), out(u)), (7.0, 1.72, -8.4), night=0.72, t=t, fl=1.05); J = stick3d(7.0, -8.4, -0.05, pose('hold', t), t); C(s, J, folk(3, t, 0.7, 1.0, 0.1, 1.1)); h = J[8]
    s['labels'] = [sign((7.0, 2.62, -8.4), 'RYAN', '#16a085', b * 6, 1.6)]; s = bulbs(s, 1.0, 200); return lamp(s, (h[0], h[1] - 0.12, h[2] + 0.08))
def s_two(u, b, t):                      # the two of them with the lamp against the eyes
    s = sc(lerp((2.6, 1.9, -4.7), (1.6, 2.0, -5.6), u), (0.2, 2.5, -14.0), night=0.9, portal=1.0, eyes=0.95, t=t, fl=0.95)
    J = stick3d(1.15, -8.9, math.pi + 0.05, pose('hold', t), t); C(s, J, folk(3, t, 0, 0.3)); A(s, stick3d(-0.35, -8.6, math.pi - 0.2, pose('stand', t), t), henry(t, 0, 0, -0.5, 1.2)); h = J[8]; return lamp(bulbs(s, 1.0, 200), (h[0], h[1] - 0.05, h[2] - 0.1), 1.0, 620)
T_BLINK, T_BACK = at('blink'), at('comes back')
def s_blink(u, b, t):
    e = 0.95 * (1 - ez((t - T_BLINK) / 0.10) + ez((t - T_BLINK - 0.22) / 0.10) * 0.9) if t < T_BLINK + 0.42 else 0.9 * (1 - ez((t - T_BLINK - 0.42) / 0.12)); s = sc(lerp((0.6, 2.4, -8.8), (0.1, 2.8, -10.0), u), (0.0, 2.95, -14.0), night=0.92, portal=1.0, eyes=max(0.0, min(0.95, e)), t=t, fl=1.0); return bulbs(s, 1.0, 200)
def s_back(u, b, t):                     # the light runs back through the whole town
    a = -0.5 + 0.35 * u; s = sc((34 * math.sin(a), 15 + 3 * u, -14 + 36 * math.cos(a)), (0.0, 0.8, -8), night=0.9 - 0.25 * ez(b / 1.0), portal=1.0, t=t, fl=0.95, fog=FAR * 2); return bulbs(s, 1.0, 200, 100 * ez((b - 0.15) / 1.3))
def s_still(u, b, t):                    # but that lot
    s = sc(lerp((8.6, 1.5, -4.6), (7.2, 1.6, -5.4), u), (3.9, 1.35, -10.8), night=0.75, portal=1.0, eyes=0.15 + 0.5 * ez((b - 0.7) / 0.5), t=t, fl=0.95); s['glow'] = (LOT[0], 1.4, LOT[1] + 1.2, 0.35); return empty(bulbs(s), a=(b - 0.15) * 6)
def s_count(u, b, t):
    a = 0.5 - 0.4 * u; s = sc((30 * math.sin(a), 14 - 2 * u, -14 + 31 * math.cos(a)), (0.5, 0.8, -12), night=0.7, portal=1.0, eyes=0.4, t=t, fl=1.0, fog=FAR * 2); return bulbs(s)
def s_need(u, b, t):
    s = sc(lerp((13.0, 0.9, -4.8), (13.8, 1.1, -5.6), u), (14.0, 1.75, -9.6), night=0.4, t=t, fl=0.92)
    A(s, stick3d(14.0, -8.8, -0.05, pose('talk', t), t), henry(t, talk(t), 0.0, 0.4, 1.05)); crowd5(s, t, -10.0, (12.75, 15.25, 11.7, 16.3), 'stand', 0.5, 0.0, 0.2); return bulbs(s)
T_YOU, T_HOUSE = at('so subscribe'), at("and i'll build")
def s_you(u, b, t):                      # your house springs up on the empty lot and its light goes on
    g = grow(t, T_HOUSE + 0.1); s = sc(lerp((8.9, 1.7, -3.7), (7.8, 1.75, -4.5), u), lerp((6.4, 1.75, -8.6), (5.9, 1.8, -8.6), u), night=0.6, portal=1.0, eyes=0.6 * (1 - ez((t - T_HOUSE - 0.5) / 0.3)), t=t, fl=0.98, extra=[(LOT[0], LOT[1], 0.95 * g, 5)] if g > 0 else None)
    A(s, stick3d(7.0, -7.4, 0.42, pose('talk' if t < T_HOUSE else 'present', t), t), henry(t, talk(t), 0.6, 0.0, 1.08))
    if g <= 0: empty(s)
    s['labels'] = [sign((LOT[0], 3.7, LOT[1]), 'YOUR NAME', '#27ae60', (g - 0.6) * 4, 1.5)]; return bulbs(s)
def s_again(u, b, t):                    # the eyes open again, closer
    s = sc(lerp((0.5, 2.2, -8.0), (0.05, 2.8, -10.3), ez(u)), (0.0, 2.95, -14.0), night=0.95, portal=1.0, pr=PR * (1 + 0.3 * ez(u)), eyes=0.95 * ez((b - 0.15) / 0.5), t=t, fl=0.92, shake=0.02); return bulbs(s)
def s_stare(u, b, t):                    # the dark lot, the eyes behind it
    s = sc(lerp((6.2, 0.9, -5.2), (5.2, 1.15, -6.1), u), lerp((2.6, 1.9, -12.0), (2.9, 1.9, -12.2), u), night=0.92, portal=1.0, pr=PR * 1.25, eyes=0.95, t=t, fl=0.9, shake=0.02 + 0.03 * u); s['glow'] = (LOT[0], 1.4, LOT[1] + 1.2, 0.5 + 0.4 * u); return empty(bulbs(s, 1.0, 200), name='YOUR LOT', a=(b - 0.35) * 5)

SHOTS = [(0.0, s_adds, 0), (at("and here's what") - 0.05, s_sofar, 1), (at('a stranger') - 0.05, s_stranger, 1), (at('at two hundred') - 0.05, s_hood, 0), (at('and it was henry') - 0.04, s_him, 0),
         (at('he ripped') - 0.05, s_rip, 1), (at('walked in') - 0.12, s_walkin, 0), (at("and it's full") - 0.04, s_eyes, 0), (at('and at five') - 0.04, s_take, 1), (at('but they hate') - 0.04, s_hate, 1),
         (at("so last night") - 0.04, s_perfect, 1), (T_L - 0.05, s_lights, 1), (at('and the eyes are') - 0.04, s_shut, 1), (at("i'm literally") - 0.05, s_sing, 1), (at('and then one') - 0.02, s_first, 0), (at('and another one') - 0.06, s_second, 0),
         (at('and then the whole') - 0.04, s_street, 0), (at('and it gets') - 0.04, s_quiet, 0), (at('so i turn') - 0.04, s_turn, 0), (at("but they're not") - 0.04, s_notme, 0), (at("they're looking at one") - 0.04, s_lot, 0), (at('no house') - 0.04, s_nobody, 0),
         (at('and then i hear') - 0.04, s_steps, 0), (at("it's ryan") - 0.04, s_ryan, 1), (at('with one tiny') - 0.04, s_two, 0), (at('and the eyes blink') - 0.04, s_blink, 0), (at('and every light') - 0.04, s_back, 1), (at('but that empty') - 0.04, s_still, 1),
         (at('so right now') - 0.04, s_count, 1), (at('and i need') - 0.04, s_need, 1), (T_YOU - 0.04, s_you, 1), (at('because the eyes') - 0.04, s_again, 1), (at('and they are') - 0.04, s_stare, 0)]
S = {f.__name__: a for a, f, _ in SHOTS}
FX = [("pop", 0.18 + 0.26 * i, 0.4) for i in range(7)] + [("ding", 0.1, 0.4), ("heartbeat", S["s_stranger"], 0.7), ("riser", S["s_hood"], 0.6), ("boom", S["s_him"], 0.9), ("boom", S["s_rip"] + 0.2, 1.0), ("whoosh", S["s_rip"] + 0.15, 0.8), ("riser", S['s_eyes'] - 0.4, 0.5), ("heartbeat", S['s_eyes'], 0.6), ("riser", S['s_take'], 0.5), ("ding", S['s_hate'] + 0.05, 0.4)] + [("pop", T_L + 0.15 + 0.16 * i, 0.4) for i in range(6)] + \
     [("ding", T_L + 0.1, 0.5), ("ding", S['s_sing'] + 0.1, 0.4), ("ding", S['s_sing'] + 0.55, 0.3)] + [x for k in (T1, T2) for x in (("click", k, 1.0), ("boom", k, 0.6))] + [("whoosh", T3, 0.7), ("boom", T3 + 1.1, 0.9), ("heartbeat", S['s_quiet'] + 0.1, 0.8),
      ("riser", S['s_turn'] - 0.1, 0.6), ("boom", at('and every eye'), 0.9), ("hiss", S['s_lot'] + 0.2, 0.5), ("heartbeat", S['s_nobody'], 0.8)] + [("knock", S['s_steps'] + 0.35 + 0.44 * i, 0.22 + 0.06 * i) for i in range(5)] + \
     [("ding", S['s_ryan'] + 0.05, 0.6), ("pop", S['s_ryan'] + 0.12, 0.5), ("click", T_BLINK, 0.6), ("click", T_BLINK + 0.42, 0.6), ("whoosh", T_BACK - 0.6, 0.6), ("ding", T_BACK, 0.7), ("boom", S['s_still'] + 0.1, 0.4), ("pop", T_HOUSE + 0.15, 0.6), ("ding", T_HOUSE + 0.6, 0.5),
      ("riser", S['s_again'] - 0.1, 0.7), ("heartbeat", S['s_again'], 0.8), ("boom", S['s_stare'], 0.9)]
def tens(x): return 0 if x < S['s_stranger'] or S['s_hate'] <= x < S['s_first'] or S['s_ryan'] <= x < S['s_two'] or S['s_back'] <= x < S['s_still'] else 1 if S['s_him'] <= x < S['s_rip'] or S['s_still'] <= x < S['s_again'] else 2
hud.steps = [(at('two hundred and fifty'), 250), (at('he ripped'), None), (at("we're at"), COUNT)]
STORY = story(SHOTS, FX, 'town3d_story_2026_12_25', tens)
if __name__ == '__main__': print(','.join(str(int(30 * (a + (z - a) * k))) for (a, _, _), z in zip(SHOTS, [s[0] for s in SHOTS[1:]] + [END]) for k in (0.3, 0.8))); print([(f.__name__, round(a, 2)) for a, f, _ in SHOTS], END)
