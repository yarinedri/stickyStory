# Sticky Fact 9: three things your body can't do (hum with a closed nose, lift the ring finger, foot circles + a six). Simple 2D, the viewer tries it.
# Chosen from the channel numbers: the tickle fact (your own body, try it now) is the most viewed short (1,346 on 2026-12-27).
# Run from pipeline: python render.py fact_009_cantdo out.mp4 [frame list]
import os, json, math
import engine as E
from engine import circle, line, rect, rrect, src, text, ease_out_back
HERE = os.path.dirname(os.path.abspath(__file__)); LEAD = 0.12
NARR = dict(wav=os.path.join(HERE, '..', 'narration', 'fact_009.wav'), json=os.path.join(HERE, '..', 'narration', 'fact_009.json'), lead=LEAD, tail=0.9)
WORDS = [(a + LEAD, w.lower().strip('.,!?:')) for ch in json.load(open(NARR['json'], encoding='utf-8')) for a, z, w in ch]; TX = [w for _, w in WORDS]
def at(ph, n=0):
    p = ph.split(); hit = [i for i in range(len(TX)) if TX[i:i + len(p)] == p]; assert len(hit) > n, ph; return WORDS[hit[n]][0]
INK, SKIN, SK2 = "#15131c", "#ffd2a6", "#f2b482"
def pop(t, a, d=0.3): return 0.0 if t < a else max(0.001, ease_out_back(min(1, (t - a) / d)))
def ez(u): return E.ease(max(0.0, min(1.0, u)))
def blob(c, x, y, rx, ry, col, lw=12): c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 7); c.restore(); src(c, col); c.fill_preserve(); src(c, INK); c.set_line_width(lw); c.stroke()
def limb(c, pts, w, col): line(c, pts, INK, w + 24); line(c, pts, col, w)
def badge(c, n, t, a, y=330):
    s = pop(t, a)
    if s: c.save(); c.translate(540, y); c.scale(s, s); circle(c, 0, 0, 100, INK); circle(c, 0, 0, 86, "#ffe600"); text(c, str(n), 0, 4, 130, INK); c.restore()
def stamp(c, s, t, a, y, col="#ff3b3b", size=130):
    k = pop(t, a, 0.22)
    if k: c.save(); c.translate(540, y); c.rotate(-0.07); c.scale(k, k); text(c, s, 0, 0, size, col, stroke=INK, sw=26); c.restore()
def note(c, x, y, s, col): c.save(); c.translate(x, y); c.scale(s, s); line(c, [(20, 0), (20, -90), (66, -70)], col, 13); circle(c, 0, 4, 25, col); c.restore()

def head(c, t, hold, hum, stuck):         # Henry's face, big: hold = the hand is on the nose, hum = sound, stuck = no sound, cheeks full
    j = 7 * math.sin(t * 55) if stuck else 0; puff = 1 + 0.16 * stuck + 0.02 * math.sin(t * 9) * stuck; red = stuck
    c.save(); c.translate(540 + j, 1010)
    blob(c, 0, 0, 330 * puff, 320, "#ff9d80" if red > 0.5 else SKIN)
    c.arc(0, -70, 318, math.pi, 0); c.close_path(); src(c, "#f28c28"); c.fill_preserve(); src(c, INK); c.set_line_width(12); c.stroke(); rrect(c, 60, -112, 430, 54, 27); src(c, "#f28c28"); c.fill_preserve(); src(c, INK); c.set_line_width(12); c.stroke()
    for g in (-1, 1):
        blob(c, g * 125, 20, 58, (72 if not stuck else 84), "#ffffff", 9); circle(c, g * 125 + (0 if not stuck else -g * 22), 28, 27 if not stuck else 18, INK)
        if stuck: line(c, [(g * 190, -72), (g * 70, -48)], INK, 15)
        blob(c, g * 235 * puff, 130, 52 * (1 + stuck), 40 * (1 + 0.7 * stuck), "#ff7f6e", 0.01)
    blob(c, 0, 105, 40, 50, SK2, 9)
    line(c, [(-62, 212), (-20, 204), (20, 204), (62, 212)], INK, 17)
    if hold > 0:                           # thumb and finger from the right
        ox = 560 * (1 - ez(hold)); limb(c, [(520 + ox, 430), (300 + ox, 270), (62 + ox, 142)], 62, SK2); limb(c, [(520 + ox, 430), (230 + ox, 170), (34 + ox, 62)], 56, SK2)
    c.restore()
    if hum:
        for i in range(5): u = (t * 0.9 + i / 5) % 1; note(c, 540 + (-1) ** i * (330 + 130 * u), 1130 - 560 * u, 0.7 + 0.7 * math.sin(math.pi * u), ("#ffe600", "#7fd3ff", "#ff8ad0")[i % 3])
T1, T1b, T1c, T1d = at('number one'), at('hold your nose'), at('and hum'), at('it just stops')
def one(c, t):
    st = 1.0 if t >= T1d - 0.05 else 0.0; ex = t >= at('because humming')
    head(c, t, (t - T1b + 0.1) / 0.35 if t > T1b - 0.1 else 0, T1c <= t < T1d - 0.05, st if not ex else 0.6)
    if ex:                                 # both doors locked
        for x, y, a, s in ((200, 640, at('both'), 'MOUTH'), (880, 640, at('doors'), 'NOSE')):
            k = pop(t, a)
            if k: c.save(); c.translate(x, y); c.scale(k, k); c.arc(0, -40, 48, math.pi, 0); src(c, "#cfd6e0"); c.set_line_width(24); c.stroke(); rrect(c, -82, -40, 164, 130, 22); src(c, "#ffc02e"); c.fill_preserve(); src(c, INK); c.set_line_width(9); c.stroke(); circle(c, 0, 18, 17, INK); text(c, s, 0, 138, 52, "#ffffff"); c.restore()
    else: stamp(c, "NO SOUND!", t, T1d, 590)
    badge(c, 1, t, T1)

T2, T2t, T2l, T2g, T2b = at('number two'), at('tuck in'), at('now lift'), at("it's glued"), at('because those')
def two(c, t):
    rect(c, 0, 0, 1080, 1920, "#8a5a35")
    for i in range(9): line(c, [(0, 130 + 230 * i), (1080, 160 + 230 * i)], (0.36, 0.22, 0.12, 0.55), 8)
    k = ez((t - T2) / 0.4); c.save(); c.translate(0, 700 * (1 - k)); tuck = ez((t - T2t) / 0.5); tr = 1.0 if t >= T2l + 0.35 else 0.0; j = 7 * math.sin(t * 60) * tr
    limb(c, [(545, 1960), (545, 1500)], 250, SKIN); limb(c, [(400, 1420), (235, 1220)], 92, SKIN)                    # arm, thumb
    limb(c, [(398, 1230), (352, 800)], 92, SKIN)                                                                    # index
    limb(c, [(500, 1200), (487, 760 + 335 * tuck)], 96, SKIN)                                                        # middle: tucked under
    glow = "#ff8a70" if tr else SKIN; limb(c, [(604, 1210), (622 + j, 790 - 6 * abs(j))], 92, glow); limb(c, [(704, 1250), (760, 930)], 78, SKIN)
    rrect(c, 345, 1160, 412, 440, 120); src(c, SKIN); c.fill(); line(c, [(345, 1290), (345, 1470)], INK, 12); line(c, [(757, 1290), (757, 1470)], INK, 12)
    for (x, y) in ((347, 800), (760, 932)): rrect(c, x - 27, y - 30, 54, 62, 24); src(c, "#ffe9d6"); c.fill()
    rrect(c, 595 + j, 756, 54, 66, 24); src(c, "#ffe9d6"); c.fill()
    if tuck > 0.6: line(c, [(455, 1140), (520, 1140)], (0.5, 0.25, 0.12, 0.7), 9)
    if t >= T2b:                           # the cord inside
        u = ez((t - T2b) / 0.5); p = 0.5 + 0.5 * math.sin(t * 9)
        for a, b in (((487, 1130), (545, 1520)), ((620, 850), (545, 1520))): line(c, [a, (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)], (1, 0.15 + 0.3 * p, 0.2), 24)
        if u > 0.9: line(c, [(505, 1270), (582, 1270)], "#ffe600", 26)
    c.restore()
    if T2l <= t < T2g:
        y = 590 - 40 * abs(math.sin(t * 7)); line(c, [(624, y + 110), (624, y)], "#ffe600", 28); c.move_to(570, y + 12); c.line_to(678, y + 12); c.line_to(624, y - 74); c.close_path(); src(c, "#ffe600"); c.fill()
    if t < T2b: stamp(c, "GLUED!", t, T2g, 600, size=170)
    badge(c, 2, t, T2)

T3, T3c, T3s, T3f = at('number three'), at('clockwise'), at('now draw'), at('just switched')
SIX = [(1.0 * math.cos(a), 1.0 * math.sin(a)) for a in ()]
def six(u):                                # the path of a 6: the curve down, then the loop (counter-clockwise)
    if u < 0.45: v = u / 0.45; a = -math.pi / 2 - 0.35 - v * (math.pi / 2 - 0.35); return 70 + 205 * math.cos(a) * 1.0, 40 + 330 * math.sin(a)
    v = (u - 0.45) / 0.55; a = math.pi - v * 2 * math.pi; return 135 * math.cos(a), 40 + 125 * math.sin(a)
def three(c, t):
    sw = t >= T3f; d = -1 if sw else 1; ph = (t - T3) * 4.6 if not sw else (T3f - T3) * 4.6 - (t - T3f) * 5.4; fx, fy = 540 + 120 * math.cos(ph), 1290 + 62 * math.sin(ph); col = "#ff3b3b" if sw else "#3ddc84"
    limb(c, [(540, 2050), (540, 1700), (fx, fy + 90)], 150, "#2f5bd0"); 
    c.save(); c.translate(fx, fy); c.rotate(0.12 * math.cos(ph)); limb(c, [(0, 70), (0, -70)], 150, SKIN)
    for i, (x, r) in enumerate(((-58, 38), (-16, 29), (20, 26), (50, 23), (76, 20))): blob(c, x, -160 + 9 * i, r, r * 1.15, SKIN, 9)
    c.restore()
    R = 330; c.save(); c.translate(540, 1270); c.scale(1, 0.72)                                                     # the direction arrow
    a0 = t * 2.2 * d
    for q in (0, math.pi):
        a, b = a0 + q, a0 + q + 1.9 * d; (c.arc if d > 0 else c.arc_negative)(0, 0, R, a, b); src(c, col); c.set_line_width(34); c.stroke()
        x, y = R * math.cos(b), R * math.sin(b); g = b + d * math.pi / 2; c.move_to(x + 78 * math.cos(g), y + 78 * math.sin(g)); c.line_to(x + 62 * math.cos(g + 2.2), y + 62 * math.sin(g + 2.2)); c.line_to(x + 62 * math.cos(g - 2.2), y + 62 * math.sin(g - 2.2)); c.close_path(); src(c, col); c.fill()
    c.restore()
    if t >= T3s:                           # a finger draws the six in the air
        u = min(1.0, (t - T3s) / max(0.6, (T3f - T3s) * 0.75)); c.save(); c.translate(540, 660); c.scale(0.8, 0.8); n = max(2, int(60 * u)); pts = [six(i / 60) for i in range(n)]; line(c, pts, INK, 62); line(c, pts, "#ffe600", 40)
        if u < 1: x, y = pts[-1]; limb(c, [(x + 330, y + 300), (x + 24, y + 24)], 50, SK2)
        c.restore()
    if sw: stamp(c, "WAIT, WHAT?!", t, T3f, 925, size=100)
    elif t >= T3c and t < T3s: stamp(c, "CLOCKWISE", t, T3c, 660, "#3ddc84", 120)
    badge(c, 3, t, T3, 300 if t < T3s else 250)

T4 = at('so how many')
def intro(c, t):
    for i, x in enumerate((230, 540, 850)):
        k = 1 + 0.12 * math.exp(-max(0, t - 0.12 * i) * 8) * math.sin(max(0, t - 0.12 * i) * 30)
        if not k: continue
        c.save(); c.translate(x, 1000 + 16 * math.sin(t * 5 + i)); c.scale(k, k); rrect(c, -140, -200, 280, 400, 40); src(c, ("#e8453c", "#2f7cf6", "#27ae60")[i]); c.fill_preserve(); src(c, INK); c.set_line_width(12); c.stroke(); text(c, str(i + 1), 0, -20, 220, "#ffffff"); text(c, ("HUM", "FINGER", "FOOT")[i], 0, 140, 54, "#ffffff"); c.restore()
    s = 1 + 0.02 * math.sin(t * 8); c.save(); c.translate(540, 520); c.scale(s, s); text(c, "YOUR BODY", 0, -75, 135, "#ffffff", stroke=INK, sw=26); text(c, "CAN'T DO THIS", 0, 75, 125, "#ff5a4a", stroke=INK, sw=26); c.restore()
    stamp(c, "TRY IT NOW", t, at('try them'), 1360, "#ffe600", 130)
def score(c, t):
    for i, w in enumerate(('zero', 'one', 'two', 'three')):
        a = next(x for x, q in WORDS if x > T4 and q == w); k = pop(t, a)
        if k: x, y = 330 + 420 * (i % 2), 880 + 330 * (i // 2); c.save(); c.translate(x, y); c.rotate(0.03 * math.sin(t * 6 + i)); c.scale(k, k); rrect(c, -175, -135, 350, 270, 44); src(c, ("#7a7f8c", "#e8453c", "#2f7cf6", "#27ae60")[i]); c.fill_preserve(); src(c, INK); c.set_line_width(12); c.stroke(); text(c, f"{i}/3", 0, 0, 150, "#ffffff"); c.restore()
    c.save(); s = 1 + 0.03 * math.sin(t * 7); c.translate(540, 500); c.scale(s, s); text(c, "YOUR SCORE?", 0, 0, 120, "#ffe600", stroke=INK, sw=24); c.restore(); stamp(c, "COMMENT IT!", t, at('be honest'), 1480, "#ffffff", 105)
SEG = [(0.0, intro, ("#2b1055", "#3d1a78")), (T1 - 0.05, one, ("#0d3a5c", "#14507d")), (T2 - 0.05, two, None), (T3 - 0.05, three, ("#3a1457", "#52207a")), (T4 - 0.05, score, ("#14323a", "#1d4a55"))]
def draw(c, tt, bt, dur):
    a, f, bg = [s for s in SEG if s[0] <= tt + 1e-6][-1]; z = 1 + 0.07 * math.exp(-(tt - a) * 9)
    if bg: E.BGS['rays'](c, tt, col=bg[0], col2=bg[1], bt=bt, dur=dur)
    c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-540, -960); f(c, tt); c.restore()
FX = [("pop", 0.05, .5), ("pop", 0.2, .5), ("ding", at('try them'), .5)] + [("whoosh", s[0] - 0.1, .6) for s in SEG[1:]] + [("boing", T1d, .7), ("click", at('both'), .9), ("click", at('doors'), .9), ("pop", T2t, .5), ("boing", T2g, .7), ("ding", T2b + 0.4, .4), ("ding", T3c, .4), ("boom", T3f, .8)] + [("pop", next(x for x, q in WORDS if x > T4 and q == w), .6) for w in ('zero', 'one', 'two', 'three')]
STORY = dict(slug='fact_009_cantdo', mood='comedy', tag='STICKY FACTS', voices={'n': 'am_adam'}, speed=1.0, tail=0.0, narration=NARR, music_gain=0.6, tension_at=lambda x: 1, beats=[dict(say=[], bg='solid', draw=draw, cam=(1, 1, 540, 960), punch=False, vig=0.25, sfx=FX)])
if __name__ == '__main__':
    B = [T1c + 0.3, T1d + 0.3, at('doors') + 0.4, T2 + 0.6, T2t + 0.7, T2l + 0.7, T2g + 0.4, T2b + 1.0, T3 + 1.0, T3c + 0.3, T3s + 0.6, T3f - 0.2, T3f + 0.4, T3f + 1.2, T4 + 1.0, WORDS[-1][0]]; print(','.join(str(int(30 * b)) for b in [0.05, 0.5, 1.6, T1 + 0.4] + B))
