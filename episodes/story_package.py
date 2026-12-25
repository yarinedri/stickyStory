# Stand-alone mystery short (not Henry): "I got a package from myself, dated tomorrow". Closed time-loop: the last line leads back to the first.
# Run: STICKY_STATE=../state/town3d.json python town3d.py story_package out.mp4
import os
os.environ.setdefault('NARRATION', 'package')
from story_kit import *
MAYA = dict(cols=L((0.93, 0.68, 0.5), (0.46, 0.2, 0.82), (0.16, 0.2, 0.36), (0.2, 0.09, 0.04), WHITE), hair=2)
MAN = dict(cols=L((0.95, 0.72, 0.56), (0.32, 0.36, 0.3), (0.3, 0.24, 0.18), (0.78, 0.78, 0.8), (0.16, 0.1, 0.07)), hair=1)
def maya(t, mouth=0.0, smile=0.2, brow=0.0, eye=1.0, look=(0, 0)): return dict(MAYA, ex=(mouth, smile, brow, eye * blink(t, 3)), look=look)
def man(t, mouth=0.0, smile=0.4, brow=0.1, eye=0.85, look=(0, 0)): return dict(MAN, ex=(mouth, smile, brow, eye * blink(t, 5)), look=look)
IG_LINES += [(at("you're early") - 0.05, at('and he slides') - 0.05), (at('you already know') - 0.05, at('and i look down') - 0.05)]      # the old man speaks
BOX, UMB, SAND, BUS, BENCH, PEN = 1, 2, 3, 4, 5, 6
HX, HZ = -16.5, -25.5; DX, DZ = -16.5, -23.75       # her house and the spot in front of the door
BX, BZ = 3.4, -11.6                                   # the bench
def over(s, f):
    prev = s.get('overlay'); s['overlay'] = lambda c, q, b, t: (prev(c, q, b, t) if prev else None, f(c)); return s
def pp(t, a, d=0.3): return E.ease_out_back(min(1, max(0.01, (t - a) / d))) if t > a else 0
def rain(s, t, k=1.0):
    def f(c):
        r = random.Random(4); c.set_line_width(3)
        for i in range(int(170 * k)):
            x, v, l = r.random() * 1200 - 60, 2300 + 900 * r.random(), 60 + 60 * r.random(); y = (r.random() * 2100 + v * t) % 2100 - 120; E.src(c, (0.8, 0.88, 1, 0.42)); c.move_to(x, y); c.line_to(x - 9, y + l); c.stroke()
    return over(s, f)
import random
def flash(s, *ts):
    def f(c):
        a = max([0] + [math.exp(-(hud.t - q) * 9) for q in ts if hud.t >= q]); E.rect(c, 0, 0, E.W, E.H, (0.9, 0.95, 1, 0.75 * a)) if a > 0.02 else None
    return over(s, f)
def paper(lines, t, k, y=760, rot=-0.05, size=96, tag=False):          # a hand-written note / parcel label
    def f(c):
        if k <= 0: return
        h = 120 + 125 * len(lines); c.save(); c.translate(540, y); c.rotate(rot + 0.01 * math.sin(t * 3)); c.scale(k, k); E.rrect(c, -372, -h / 2 + 12, 760, h, 16); E.src(c, (0, 0, 0, 0.35)); c.fill(); E.rrect(c, -380, -h / 2, 760, h, 16); E.src(c, "#ffffff" if tag else "#fdf3b0"); c.fill()
        for i, (tx, t0, col) in enumerate(lines):
            if t > t0: E.text(c, tx, 0, -h / 2 + 122 + 125 * i, size, col)
        c.restore()
    return f
def phone(day, clock, k, ring="#ff3b30"):
    def f(c):
        if k <= 0: return
        c.save(); c.translate(540, 590 + 1300 * (1 - min(1, k))); c.rotate(0.03); c.scale(0.72, 0.72); E.rrect(c, -270, -500, 540, 1000, 70); E.src(c, "#0c0c10"); c.fill(); E.rrect(c, -245, -475, 490, 950, 50); E.src(c, "#1b2a6b"); c.fill(); E.circle(c, 0, 180, 190, (0.4, 0.3, 0.9, 0.5)); E.circle(c, 60, 260, 130, (0.9, 0.4, 0.7, 0.4))
        E.text(c, clock, 0, -290, 150, "#ffffff"); E.text(c, day, 0, -160, 78, "#ffe600"); c.restore()
    return f
def B_(s, J, c): B(s, J, c)
def S_(cam, tgt, **k): k.setdefault('hall', 0.0); return sc(cam, tgt, **k)
def hold(J, dy=0.02): h = J[8]; return (float(h[0]), float(h[1]) + dy, float(h[2]))
SIT = dict(bob=-0.44, lean=-0.06, aL=(0.35, 0.2, 0.9, 0.0), aR=(0.35, 0.2, 0.9, 0.0), lL=(1.45, 0.08, 0.05, 0.04), lR=(1.45, 0.08, 0.05, 0.04), tilt=0.05)

def p_door(u, b, t):                     # the parcel on the doorstep, the door behind it
    s = S_(lerp((-15.2, 0.55, -20.6), (-15.9, 0.75, -21.9), out(u)), (-16.5, 0.75, -24.0), t=t, fl=1.05, props=[(DX, 0, DZ, BOX, 0.35, 1.15, 0)]); return s
def p_fromme(u, b, t):                   # she crouches over it, reads the label
    s = S_(lerp((-15.6, 1.5, -20.3), (-15.9, 1.6, -20.9), u), (-16.5, 2.0, -23.3), t=t, fl=0.92, props=[(DX - 0.05, 0, DZ + 0.75, BOX, 0.2, 1.15, 0)]); B_(s, stick3d(DX, DZ - 0.05, 0.1, dict(pose('stand', t), lean=0.2, tilt=0.25), t), maya(t, talk(t), -0.1, -0.5, 1.1, (0, -0.9)))
    return over(s, paper([("FROM: ME", 0, "#1c1c1c"), ("TO: ME", 0, "#1c1c1c")], t, pp(t, at('from me') - 0.1), 420, tag=True))
def p_date(u, b, t):
    s = S_(lerp((-16.0, 0.9, -22.0), (-16.3, 0.85, -22.35), u), (-16.5, 0.3, -23.3), t=t, fl=1.05, props=[(DX - 0.05, 0, DZ + 0.4, BOX, 0.1, 1.3, 0)])
    return over(s, paper([("TODAY: MON", 0, "#777777"), ("DATE: TUE", at('was tomorrow') - 0.15, "#c0140c")], t, 1.0, 640, rot=0.04, tag=True))
def p_open(u, b, t):                     # flaps open, light on her face
    o = out(b / 0.7); s = S_(lerp((-16.5, 0.75, -20.7), (-16.5, 1.0, -21.1), u), (-16.5, 1.15, -23.2), t=t, fl=0.98, props=[(DX, 0, DZ + 0.65, BOX, 0.0, 1.35, o)]); B_(s, stick3d(DX, DZ - 0.1, 0.0, dict(pose('stand', t), lean=0.22, tilt=0.3, aL=(0.75, 0.25, 1.1, 0.0), aR=(0.75, 0.25, 1.1, 0.0)), t), maya(t, talk(t), 0.1, -0.7, 1.25, (0, -0.9))); return s
def p_umb(u, b, t):                      # the umbrella pops open in her hand
    k = pp(t, at('an umbrella') - 0.05, 0.35); J = stick3d(-16.5, -22.7, 0.1, dict(pose('stand', t), aR=(0.8, 0.35, 2.3, 0.1)), t); h = hold(J)
    s = S_(lerp((-15.2, 1.2, -19.0), (-15.8, 1.5, -19.4), u), (-16.3, 1.75, -22.8), t=t, fl=0.9, props=[(DX + 1.0, 0, DZ + 0.6, BOX, 0.0, 1.2, 1)] + ([(h[0], h[1], h[2], UMB, 0, max(0.05, k), 0)] if k else [])); B_(s, J, maya(t, talk(t), 0.6, -0.4, 1.2, (-0.5, 0.6))); return s
def p_note(u, b, t):
    s = S_(lerp((-16.2, 1.6, -20.4), (-16.4, 1.7, -20.9), u), (-16.5, 2.3, -22.7), t=t, fl=1.0); B_(s, stick3d(-16.5, -22.7, 0.0, pose('hold', t), t), maya(t, 0, -0.3, -0.7, 1.15, (0, -0.8)))
    return over(s, paper([("DON'T TAKE", at("don't take"), "#1c1c1c"), ("THE BUS.", at("don't take") + 0.35, "#c0140c")], t, pp(t, at('and a note') + 0.1), 480))
def p_funny(u, b, t):                    # sunny. she rolls her eyes
    s = S_(lerp((-15.7, 1.65, -19.9), (-16.1, 1.72, -20.4), u), (-16.5, 1.72, -22.6), t=t, fl=1.08); B_(s, stick3d(-16.5, -22.6, 0.05, mix(pose('hips', t), pose('shrug', t), ez((t - at("it's sunny")) / 0.25)), t), maya(t, talk(t), 0.5, 0.4, 0.85, (0.7 * math.sin(t * 4), 0.9))); return s
def p_walk(u, b, t):                     # she walks, the umbrella over her shoulder; the bus passes
    z = -21.6; x = -10.5 + 1.7 * b; J = stick3d(x, z, math.pi / 2, dict(walk(1.7 * b, pose('stand', t), 1.7), aR=(0.5, 0.3, 2.5, 0.1)), t); h = hold(J)
    s = S_((x + 3.9, 1.25, z + 1.9), (x - 0.4, 1.5, z), t=t, fl=0.9, props=[(h[0], h[1], h[2], UMB, 0, 0.9, 0), (x - 13 + 12.0 * b, 0, z - 0.2 + 1.9, BUS, math.pi / 2, 0.9, 0)]); B_(s, J, maya(t, talk(t), 0.7, 0.0, 1.0)); return s
T_SKY = at('the sky just')
def p_sky(u, b, t):                      # the storm breaks in one second
    k = ez((t - T_SKY - 0.1) / 0.25); x = -4.0 + 1.3 * b; z = -21.4; J = stick3d(x, z, 0.45, dict(walk(1.3 * b, pose('stand', t), 1.3), aR=(0.75, 0.3, 2.35, 0.1)), t); h = hold(J)
    s = S_(lerp((x + 1.2, 0.6, z + 4.7), (x + 0.8, 0.8, z + 4.2), u), (x, 2.0, z), night=0.62 * k, t=t, fl=0.9, props=[(h[0], h[1], h[2], UMB, 0, 1.0, 0)], shake=0.05 * k * math.exp(-max(0, t - T_SKY) * 2)); B_(s, J, maya(t, 0.4 * k, -0.4 * k, -0.9 * k, 1 + 0.25 * k, (0, 0.8)))
    return flash(rain(s, t, k) if k > 0.05 else s, T_SKY + 0.12, T_SKY + 0.75)
def smoke(s, P0, t):
    def f(c):
        q = project(s, P0)
        if q:
            for i in range(9): v = (t * 0.55 + i / 9) % 1; E.circle(c, q[0] + 70 * math.sin(i * 2.3 + t) * v + 60 * v, q[1] - 420 * v, 40 + 150 * v, (0.25, 0.25, 0.28, 0.5 * (1 - v)))
    return over(s, f)
def p_bus(u, b, t):                      # the bus, dead across the road
    s = S_(lerp((3.9, 0.9, -2.6), (5.2, 1.4, -4.2), u), (8.0, 1.8, -10.0), night=0.62, t=t, fl=0.92, props=[(7.2, 0, -11.2, BUS, 0.5, 1.0, 0)]); smoke(s, (7.9, 2.2, -8.4), t); rain(s, t, 0.9); return flash(s, at('dead') - 0.02, at('smoke') + 0.1)
def p_dry(u, b, t):                      # and she stands there, dry
    J = stick3d(4.6, -6.3, 0.35, dict(pose('stand', t), aR=(0.8, 0.3, 2.35, 0.1)), t); h = hold(J); s = S_(lerp((5.6, 1.4, -2.4), (5.3, 1.6, -3.3), u), (4.9, 1.75, -6.6), night=0.6, t=t, fl=0.95, props=[(h[0], h[1], h[2], UMB, 0, 1.0, 0), (8.2, 0, -13.0, BUS, 0.5, 1.0, 0)]); B_(s, J, maya(t, talk(t), -0.5, -0.9, 1.3, (0.2, 0))); return rain(s, t)
def p_second(u, b, t):                   # the next morning: another one
    s = S_(lerp((-17.4, 0.9, -18.9), (-16.9, 1.1, -19.8), out(u)), (-16.05, 1.2, -24.0), t=t, fl=0.95, props=[(DX, 0, DZ, BOX, -0.3, 1.15, 0)]); B_(s, stick3d(-15.45, -23.5, -0.2, pose('shock', t), t), maya(t, 0.2, -0.3, -0.8, 1.3, (-0.6, -0.8))); return s
def p_sand(u, b, t):
    g = pp(t, at('a sandwich') - 0.05); s = S_(lerp((-16.0, 1.2, -21.3), (-16.3, 1.25, -21.7), u), (-16.5, 0.75, -23.3), t=t, fl=1.0, props=[(DX, 0, DZ + 0.5, BOX, 0, 1.35, 1)] + ([(DX, 0.62 + 0.25 * min(1, g), DZ + 0.5, SAND, t * 1.6, 1.5 * g, 0)] if g else [])); return s
def p_note2(u, b, t):
    s = S_(lerp((-16.7, 1.6, -20.4), (-16.6, 1.7, -20.9), u), (-16.5, 2.35, -22.7), t=t, fl=1.0); B_(s, stick3d(-16.5, -22.7, 0.0, pose('hold', t), t), maya(t, 0, 0.0, -0.4, 1.05, (0, -0.8)))
    return over(s, paper([("GIVE THIS TO", at('give this'), "#1c1c1c"), ("THE MAN ON", at('the man on'), "#1c1c1c"), ("THE BENCH.", at('the man on') + 0.35, "#c0140c")], t, pp(t, at('and the note') - 0.05), 480))
def bench(s, t, extra=()): s['props'] = [(BX, 0, BZ, BENCH, 0, 1.0, 0)] + list(extra); return s
def p_give(u, b, t):                     # she walks up; he sits there as if he had been waiting
    d = min(1.0, b / max(0.6, at('and he looks at the') - at('so i do') - 0.25)); x = BX + 3.2 - 1.75 * d; J = stick3d(x, BZ + 1.15, -math.pi / 2 - 0.35, mix(walk(1.9 * d, pose('hold', t), 1.6), pose('hold', t), ez((d - 0.85) / 0.15)), t); h = hold(J, 0.05)
    s = S_(lerp((BX + 0.9, 1.3, BZ + 6.3), (BX + 0.6, 1.5, BZ + 5.6), u), (BX + 0.75, 1.3, BZ), t=t, fl=0.92); bench(s, t, [(h[0], h[1], h[2], SAND, 0.4, 0.95, 0)]); B_(s, J, maya(t, 0, 0.3, -0.4, 1.05, (-0.4, -0.3))); A(s, stick3d(BX - 0.3, BZ + 0.02, 0.35, SIT, t), man(t, 0, 0.3, 0.0, 0.8, (0.6, 0.2))); return s
def p_looks(u, b, t):                    # the sandwich... her... 
    k = ez((t - at('and he looks at me')) / 0.3); s = S_(lerp((BX + 0.5, 1.3, BZ + 3.0), (BX + 0.1, 1.38, BZ + 2.45), u), (BX - 0.25, 1.28, BZ), t=t, fl=1.08); bench(s, t, [(BX - 0.2, 0.92, BZ + 0.62, SAND, 0.3, 0.95, 0)]); A(s, stick3d(BX - 0.3, BZ, 0.1, dict(SIT, aL=(0.7, 0.1, 1.3, -0.35), aR=(0.7, 0.1, 1.3, -0.35)), t), man(t, 0, 0.1, 0.4 * k, 0.8 + 0.15 * k, (0.75 * k, -0.95 * (1 - k)))); return s
def p_early(u, b, t):
    s = S_(lerp((BX + 0.35, 1.3, BZ + 2.4), (BX + 0.05, 1.33, BZ + 1.95), u), (BX - 0.27, 1.33, BZ), night=0.3 * ez(b / 0.5), t=t, fl=1.15); bench(s, t); A(s, stick3d(BX - 0.3, BZ, 0.2, SIT, t), man(t, talk(t, 'ig'), 0.7, 0.5, 0.85, (0.5, 0.1))); return s
def p_box(u, b, t):                      # he slides over an empty box
    k = out((b - 0.1) / 0.8); s = S_(lerp((BX + 1.9, 1.7, BZ + 3.6), (BX + 1.4, 1.65, BZ + 2.9), u), (BX + 0.45, 0.8, BZ + 0.1), t=t, fl=1.0); bench(s, t, [(BX - 0.05 + 0.8 * k, 0.53, BZ + 0.05, BOX, 0.15, 0.95, 1)]); A(s, stick3d(BX - 0.45, BZ, 0.45, dict(SIT, aL=(0.75, 0.6 + 0.3 * k, 1.2, 0.7), aR=(0.35, 0.2, 0.9, 0.0)), t), man(t, 0, 0.5, 0.2, 0.85, (0.7, -0.5))); return s
def p_pen(u, b, t):                      # the pen... and MY umbrella
    g = pp(t, at('a pen') - 0.05, 0.25); k = pp(t, at('my umbrella') - 0.05, 0.3); s = S_(lerp((BX + 1.1, 1.55, BZ + 2.9), (BX + 1.0, 1.75, BZ + 3.9), u), (BX + 0.8, 0.95, BZ + 0.1), t=t, fl=0.95)
    bench(s, t, [(BX + 0.75, 0.53, BZ + 0.05, BOX, 0.15, 0.95, 1)] + ([(BX + 0.12, 0.55, BZ + 0.22, PEN, 0.5, 1.5 * g, 0)] if g else []) + ([(BX + 1.35, 0.15, BZ - 0.15, UMB, 0, 0.8 * k, 0)] if k else [])); return s
def p_what(u, b, t):
    s = S_(lerp((BX + 0.7, 1.65, BZ + 4.1), (BX + 1.1, 1.72, BZ + 3.7), u), (BX + 1.5, 1.72, BZ + 1.2), night=0.2, t=t, fl=1.0); B_(s, stick3d(BX + 1.5, BZ + 1.2, -0.25, pose('shrug', t), t), maya(t, talk(t), -0.4, -0.8, 1.25)); return s
def p_smiles(u, b, t):                   # he smiles, and says it
    k = ez(b / 0.7); s = S_(lerp((BX + 0.15, 1.28, BZ + 2.7), (BX - 0.15, 1.32, BZ + 1.75), u), (BX - 0.28, 1.33, BZ), night=0.55 * k, t=t, fl=1.15); bench(s, t); A(s, stick3d(BX - 0.3, BZ, 0.1, SIT, t), man(t, talk(t, 'ig'), 0.2 + 0.8 * k, 0.45, 0.85, (0.1, 0.1))); return s
T_YES = at("and it's yesterday")
def p_phone(u, b, t):                    # her phone. monday. again
    s = S_(lerp((BX + 1.2, 1.7, BZ + 4.0), (BX + 1.45, 1.76, BZ + 3.1), u), (BX + 1.5, 2.4, BZ + 1.2), night=0.5, t=t, fl=1.0); B_(s, stick3d(BX + 1.5, BZ + 1.2, 0.0, pose('hold', t), t), maya(t, 0.0, -0.5, -0.8, 1.1 + 0.2 * ez((t - T_YES) / 0.2), (0, -0.9))); k = out((b - 0.15) / 0.4)
    return over(s, phone("MONDAY" if t > T_YES - 0.12 else "", "7:02", k)) if k > 0 else s
def p_loop(u, b, t):                     # back at the door: the same first picture
    s = S_(lerp((-15.9, 0.75, -21.9), (-15.2, 0.55, -20.6), u), (-16.5, 0.75, -24.0), t=t, fl=1.05, props=[(DX, 0, DZ, BOX, 0.35, 1.15, 0)]); return s

g = 0.04
SHOTS = [(0.0, p_door, 0), (at('from me') - g, p_fromme, 0), (at('and the date') - g, p_date, 0), (at('so i open') - g, p_open, 0), (at("there's an umbrella") - g, p_umb, 1), (at('and a note') - g, p_note, 0), (at("and i'm like") - g, p_funny, 1), (at('but i walk') - g, p_walk, 1), (T_SKY - 0.25, p_sky, 0),
         (at('and the bus i') - g, p_bus, 1), (at("and i'm standing") - g, p_dry, 1), (at('so the next') - g, p_second, 1), (at("it's a sandwich") - g, p_sand, 0), (at('and the note') - g, p_note2, 0), (at('so i do') - g, p_give, 1), (at('and he looks at the') - g, p_looks, 0), (at("you're early") - g - 0.05, p_early, 0),
         (at('and he slides') - g, p_box, 0), (at('next to it') - g, p_pen, 0), (at("and i'm like", 1) - g, p_what, 1), (at('and he just') - g, p_smiles, 1), (at('and i look') - g, p_phone, 0), (END - 0.62, p_loop, 1)]
FX = [("knock", 0.15, 0.6), ("ding", at('from me'), 0.35), ("boom", at('was tomorrow'), 0.7), ("creak", at('so i open'), 0.5), ("pop", at('an umbrella'), 0.6), ("whoosh", at('and a note') + 0.1, 0.4), ("boing", at("it's sunny"), 0.35), ("engine", at('but i walk'), 0.45), ("boom", T_SKY + 0.1, 1.1), ("boom", T_SKY + 0.75, 0.6), ("hiss", T_SKY + 0.3, 0.5),
      ("boom", at('dead'), 0.8), ("hiss", at('smoke'), 0.6), ("knock", at('so the next') + 0.2, 0.6), ("pop", at('a sandwich'), 0.6), ("whoosh", at('and the note'), 0.4), ("heartbeat", at('and he looks at the'), 0.7), ("boom", at("you're early"), 0.7), ("scratch", at('and he slides') + 0.2, 0.5), ("pop", at('a pen'), 0.4), ("boom", at('my umbrella'), 0.7),
      ("heartbeat", at('and he just'), 0.8), ("riser", at('and i look') - 0.1, 0.8), ("boom", T_YES, 1.1), ("knock", END - 0.55, 0.7)]
STORY = story(SHOTS, FX, 'story_package', lambda x: 1 if x < T_SKY else 2); STORY['tag'] = 'STICKY STORY'
