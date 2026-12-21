# The whole Sticky Town story as a drama (YouTube town, after the 250 reveal): about 20 MOVING shots, one voice take that never stops,
# whip-pans between places, the 2026-12-21 characters (faces, clothes, lip sync). User: moving shots, better stickmen, tell the full
# story (the stranger -> the note -> it is Instagram Henry -> the portal), drama, keep people watching.
# Narration: narration/<name>.wav + .json (word times, tools/narration_align.py + narration_tighten.py). SSAA=2 for the final render.
# Run: STICKY_STATE=../state/town3d.json SSAA=2 python town3d.py town3d_story out.mp4 [frame list]
import os
os.environ.setdefault('NARRATION', 'story_day{day}')
from story_kit import *

T_IG0, T_IG1 = at('because at five hundred') - 0.05, at('then he rips') - 0.08
IG_LINES.append((T_IG0, T_IG1))

# ---------------------------------------------------------------- the shots: f(u 0..1, seconds in the shot, t)
def s_hook(u, b, t):                     # he stands in the middle of the dark road; we rush at him
    s = sc(lerp((7.5, 1.0, 1.5), (7.1, 1.55, -4.9), out(u) * 0.85 + 0.15 * u), (7.0, 1.55, -8.2), night=0.92, t=t, fl=1.15)
    B(s, stick3d(7.0, -8.2, 0.0, pose('stand', t), t, s=1.15), hooded(0.75 + 0.25 * u)); s['glow'] = (7.0, 0.4, -7.2, 0.5); return s
def s_mistake(u, b, t):                  # Henry, straight to us, the portal burning behind him
    s = sc(lerp((-1.0, 1.75, -4.6), (-0.35, 1.82, -5.5), u), (0.1, 1.72, -8.6), night=0.8, portal=1.0, eyes=0.35, t=t)
    A(s, stick3d(0.1, -7.9, -0.12, pose('talk', t), t), henry(t, talk(t), -0.5, -0.75, 1.12)); return s
def s_house(u, b, t):                    # a house springs up, its owner goes wild
    g = grow(b, 0.12); s = sc(lerp((-17.9, 1.3, -18.3), (-16.3, 1.8, -18.2), u), lerp((-16.7, 1.75, -24.6), (-16.4, 1.7, -24.6), u), pop={KEN: g}, t=t, fl=0.84)
    C(s, stick3d(-15.45, -23.0, -0.25, pose('cheer' if b > 0.35 else 'shock', t), t), folk(0, t, 0.8, 1.0, 0, 1.15)); A(s, stick3d(-17.75, -22.8, 0.45, pose('present', t), t), henry(t, 0.5 * talk(t), 0.9, -0.1, 1.05, (0.5, 0)))
    s['labels'] = [sign((KEN[0], 3.7, KEN[1]), 'Ken', '#8e44ad', (b - 0.45) * 5)] ; return s
def s_street(u, b, t):                   # low flight over a street, house after house springs up with its name
    col = sorted((p for p in RES_LOTS if abs(p[0] + 28) < 4), key=lambda p: -p[1]); nm = {p: r for p, r in zip(RES_LOTS, RES)}
    pop = {p: grow(b, 0.05 + 0.055 * i, 0.6) for i, p in enumerate(col)}; z = 38 - 9.5 * u
    s = sc((-28.0 + 1.5 * u, 11.5 - 2.5 * u, z), (-28.0, 0.8, z - 17), pop=pop, t=t, fl=0.95)
    s['labels'] = [sign((p[0], 4.0, p[1]), nm[p].get('say_as') or nm[p]['name'], ["#2f7cf6", "#e67e22", "#16a085", "#c0392b"][i % 4], (pop[p] - 0.6) * 4, 1.9) for i, p in enumerate(col) if nm[p].get('name') and z - 24 < p[1] < z - 8]
    return s
def s_arrive(u, b, t):                   # night falls while he walks out of the dark towards us
    z = -13.0 + 1.5 * b; s = sc((7.9 - 0.5 * u, 0.75 + 0.3 * u, z + 5.2 - 0.9 * u), (7.0, 1.75, z), night=0.45 + 0.5 * ez(b / 0.7), t=t, fl=1.1)
    B(s, stick3d(7.0, z, 0.0, walk(1.5 * b, pose('stand', t), 1.5), t, s=1.15), hooded(0.8)); s['glow'] = (7.0, 0.3, z + 0.9, 0.45); return s
def s_eyes(u, b, t):                     # around his head, into the eyes
    a = 0.95 - 0.95 * out(u); r = 3.0 - 1.35 * u; s = sc((7.0 + r * math.sin(a), 2.25 + 0.05 * u, -8.5 + r * math.cos(a)), (7.0, 2.25, -8.5), night=0.95, t=t, fl=1.15)
    B(s, stick3d(7.0, -8.5, 0.0, pose('stand', t), t, s=1.15), hooded(0.55 + 0.6 * u)); s['glow'] = (7.0, 1.0, -7.3, 0.5); return s
T_NOTE = at('at two fifty')
def note(c, bt, t, xy):                  # the paper flies from his hand up to us
    u = out((t - (T_NOTE - 0.35)) / 0.45)
    if u <= 0: return
    x, y = xy[0] + (540 - xy[0]) * u, xy[1] + (800 - xy[1]) * u; k = 0.12 + 0.88 * u
    c.save(); c.translate(x, y); c.rotate(-0.5 + 0.44 * u + 0.012 * math.sin(t * 3)); c.scale(k, k)
    E.rrect(c, -362, -232, 740, 500, 14); E.src(c, (0, 0, 0, 0.35)); c.fill(); E.rrect(c, -370, -245, 740, 490, 14); E.src(c, "#f1e7cd"); c.fill()
    for i in range(6): E.line(c, [(-320, -165 + 70 * i), (320, -165 + 70 * i)], (0.55, 0.5, 0.4, 0.25), 3)
    for txt, y0, col, t0 in (("AT 250", -95, "#1c1c1c", T_NOTE), ("YOU'LL SEE", 20, "#8a0f0f", at("you'll see my face")), ("MY FACE.", 130, "#8a0f0f", at("you'll see my face") + 0.35)):
        if t > t0: E.text(c, txt, 0, y0, 104, col)
    c.restore()
def s_note(u, b, t):                     # over Henry's shoulder: the hand comes out of the cloak
    h = (7.0, -6.6); g = (7.0, -8.6); s = sc(lerp((8.5, 2.0, -3.9), (8.0, 1.95, -4.5), u), (7.0, 1.75, -8.0), night=0.88, t=t, fl=1.05)
    J = stick3d(g[0], g[1], 0.0, mix(pose('stand', t), pose('hold', t), ez(b / 0.45)), t, s=1.15); B(s, J, hooded(0.8))
    A(s, stick3d(h[0] - 0.55, h[1], math.pi - 0.25, pose('stand', t), t), henry(t, 0, -0.4, -0.7, 1.15)); s['glow'] = (7.0, 0.5, -7.4, 0.45)
    pr = project(s, tuple(J[8])); s['overlay'] = lambda c, q, bt, tt: note(c, bt, t, pr[:2]); return s
def s_250(u, b, t):                      # the party on the plaza
    s = sc(lerp((8.6, 1.3, -4.9), (13.0, 2.6, -4.2), ez(u) * 0.7 + 0.3 * u), lerp((13.4, 2.6, -11.0), (14.0, 2.9, -11.5), u), t=t, fl=0.95, overlay=PARTS.confetti(-0.7))
    A(s, stick3d(14.0, -9.2, -0.15, pose('cheer', t), t), henry(t, 0.9, 1.0, -0.1, 1.1)); crowd5(s, t, -10.2, (12.2, 15.8, 11.1, 16.9), 'cheer'); return s
def s_hood(u, b, t):                     # the party stops. he reaches for the hood
    s = sc(lerp((12.7, 1.5, -5.4), (13.6, 1.95, -6.9), u), (14.0, 2.05, -9.9), night=0.75 * ez(b / 0.4), t=t, fl=1.15)
    B(s, stick3d(14.0, -9.9, -0.05, mix(pose('stand', t), pose('hood', t), ez((b - 0.1) / 0.7)), t, s=1.15), hooded(0.85)); s['glow'] = (14.0, 0.4, -8.6, 0.5); return s
T_ME = at("it's me")
def s_me(u, b, t):                       # the dark burns off: my own face
    k = out(b / 0.55); s = sc(lerp((14.0, 2.05, -7.2), (14.25, 2.0, -7.75), out(b / 0.35) * 0.8 + 0.2 * u), (14.0, 1.93, -9.9), night=0.75 * (1 - k), t=t, fl=1.15, shake=0.05 * math.exp(-b * 5))
    B(s, stick3d(14.0, -9.9, 0.05, mix(pose('arms', t), pose('hips', t), ez((b - 0.35) / 0.4)), t, s=1.15 - 0.15 * k), insta(t, 0, 0.95, 0.55, 0.95), dark=1.0 - k); return s
def s_same(u, b, t):                     # the two of us, nose to nose; the camera circles
    a = -0.42 + 0.84 * u; s = sc((14.0 + 4.7 * math.sin(a), 1.85, -9.9 + 4.7 * math.cos(a)), (14.0, 1.6, -9.9), t=t, fl=1.05)
    A(s, stick3d(13.28, -9.9, math.pi / 2 - 0.5, pose('shock', t), t), henry(t, 0.3, -0.5, -0.9, 1.3, (0.8, 0))); B(s, stick3d(14.72, -9.9, -math.pi / 2 + 0.5, pose('hips', t), t), insta(t, 0, 1.0, 0.5, 0.9, (-0.7, 0))); return s
def s_insta(u, b, t):                    # his hero shot
    s = sc(lerp((12.9, 0.7, -6.9), (13.7, 0.95, -6.5), u), (14.0, 1.85, -9.9), t=t, fl=1.0)
    B(s, stick3d(14.0, -9.9, -0.15, pose('hips', t), t), insta(t, 0, 0.9, 0.6, 0.85)); s['labels'] = [sign((14.0, 2.75, -9.9), 'HENRY FROM INSTAGRAM', '#e1306c', b * 5, 1.25)]; return s
def tint(col, a):
    def f(c, q, bt, tt): E.rect(c, 0, 0, E.W, E.H, col + (a,))
    return f
def s_town(u, b, t):                     # his town: the same streets in pink light
    s = sc(lerp((-52, 15, 40), (-34, 11, 33), u), lerp((-26, 0, 6), (-18, 0, 4), u), night=0.35, hall=0.0, t=t, fl=0.95, fog=FAR); s['build'] = {}
    s['overlay'] = tint((0.95, 0.1, 0.5), 0.26); B(s, stick3d(0, 60, 0, 'stand', t), insta(t)); s['labels'] = [sign((-28, 9.0, 8), 'INSTAGRAM TOWN', '#e1306c', b * 5, 2.2)]; return s
def s_count(u, b, t):                    # every night: he watches the houses, the numbers light up
    s = sc(lerp((0.1, 3.5, 12.6), (-0.2, 3.0, 11.3), u), (-0.1, 1.9, 1.0), night=0.86, t=t, fl=0.92)
    B(s, stick3d(0.55, 7.7, math.pi + 0.15, mix(pose('stand', t), pose('point', t), ez((b - 0.5) / 0.4)), t, s=1.15), hooded()); s['glow'] = (0.5, 0.5, 6.9, 0.45)
    ls = [(-2.5, 2.5), (2.5, 2.5), (-2.3, -2.5), (2.3, -2.5)]; s['labels'] = [sign((x, 4.0 if z > 0 else 5.6, z), str(247 + i), '#8a0f0f', (b - 0.7 - 0.42 * i) * 7, 1.7) for i, (x, z) in enumerate(ls)]; return s
def s_why(u, b, t):
    s = sc(lerp((12.5, 1.75, -7.4), (12.75, 1.78, -7.9), u), (13.2, 1.72, -9.9), night=0.2, t=t, fl=1.1)
    A(s, stick3d(13.2, -9.9, -0.2, mix(pose('talk', t), pose('shrug', t), ez((b - 0.25) / 0.3)), t), henry(t, talk(t), -0.3, -0.8, 1.2)); return s
def s_smile(u, b, t):                    # he smiles. he talks. it gets darker and closer
    k = (t - T_SMILE) / (T_PORTAL - T_SMILE); s = sc(lerp((15.3, 1.72, -7.3), (14.45, 1.84, -8.55), k), (14.0, 1.83, -9.9), night=0.75 * ez(k * 1.2), t=t, fl=1.1)
    m = talk(t, 'ig'); B(s, stick3d(14.0, -9.9, 0.32, mix(pose('hips', t), pose('talk', t), ez((t - T_IG0) / 0.3) * 0.5), t), insta(t, m, 0.3 + 0.7 * ez(b / 0.7), 0.35 + 0.6 * k, 0.95 - 0.25 * k)); return s
T_PORTAL, T_SMILE = at('then he rips'), at('and he just')
def s_rip(u, b, t):                      # the sky goes dark, the portal tears open
    o = grow(b, 0.45, 0.9); s = sc(lerp((0.7, 1.1, -3.3), (0.1, 1.7, -4.3), u), (0.15, 2.75, -14.0), night=0.8, portal=max(0.0, o), t=t, fl=0.92, shake=0.10 * math.exp(-max(0, b - 0.45) * 2.0) if b > 0.45 else 0.0)
    B(s, stick3d(-0.95, -9.9, math.pi, mix(pose('stand', t), pose('arms', t), ez(b / 0.4)), t), insta(t)); A(s, stick3d(1.25, -8.6, math.pi + 0.55, pose('cover' if b > 0.5 else 'stand', t), t), henry(t, 0.5, -0.8, -1, 1.3)); return s
def s_walkin(u, b, t):                   # he strolls in, one last look back
    z = -10.2 - 2.4 * b; fc = math.pi + 0.0; s = sc(lerp((-2.6, 1.5, -6.6), (-1.7, 1.9, -8.6), u), (0.1, 2.3, -14.0), night=0.8, portal=1.0, t=t, fl=0.92)
    if z > PZ - 0.9: B(s, stick3d(0.2, z, fc, walk(2.4 * b, pose('stand', t), 2.0), t), insta(t))
    A(s, stick3d(1.35, -10.3, math.pi + 0.35, pose('shock', t), t), henry(t, 0.3, -0.8, -1, 1.3)); return s
T_SOME = at('something in there')
def s_night(u, b, t):                    # last night. alone with it
    z = -7.6 - 0.75 * b; s = sc(lerp((1.0, 2.1, -4.6), (0.6, 2.3, -6.4), u), (0.0, 2.7, -14.0), night=0.95, portal=1.0, t=t, fl=1.0)
    A(s, stick3d(0.15, z, math.pi, walk(0.75 * b, pose('stand', t), 0.8), t), henry(t, 0, -0.5, -0.8, 1.1)); return s
def s_scared(u, b, t):                   # his face, pink light, something moves in his eyes
    s = sc(lerp((0.5, 1.72, -11.9), (0.05, 1.82, -11.0), u), (-0.3, 1.8, -9.3), night=0.85, t=t, fl=1.15, portal=1.0); s['portal'] = (PX, PZ, PR, 1.0)
    A(s, stick3d(-0.3, -9.3, math.pi - 0.1, pose('stand', t), t), henry(t, 0.15 + 0.5 * ez((b - 0.35) / 0.2), -0.9, -1.0, 1.0 + 0.33 * ez((b - 0.3) / 0.15), (0.0, 0.5))); return s
def s_look(u, b, t):                     # hundreds of eyes open
    s = sc(lerp((0.5, 2.6, -8.4), (0.1, 2.9, -10.4), out(u)), (0.0, 2.95, -14.0), night=0.95, portal=1.0, eyes=0.1 + 0.7 * ez((b - 0.1) / 0.7), t=t, fl=1.0); return s
def s_wide(u, b, t):                     # the whole town around the glowing hole
    a = 0.35 - 0.5 * u; s = sc((30 * math.sin(a), 13 + 3 * u, -14 + 32 * math.cos(a)), (0.5, 1.0, -11), night=0.62, portal=1.0, eyes=0.6, t=t, fl=1.0, fog=FAR * 2); return s
def s_lock(u, b, t):                     # Ken runs home
    d = min(3.9 * b, 4.6); x, z = -20.3 + d * 0.82, -22.0 - max(0, d - 2.6) * 0.95; s = sc((x - 3.4 + 1.4 * u, 1.25, z + 3.7), (x + 0.7, 1.45, z), night=0.7, t=t, fl=0.95)
    C(s, stick3d(x, z, 1.35 + 0.9 * ez((d - 2.3) / 0.9), walk(d, pose('stand', t), 3.9), t), folk(0, t, 0.7, -0.8, -1.0, 1.25)); s['labels'] = [sign((KEN[0], 3.7, KEN[1]), 'Ken', '#8e44ad', 1.0)]; return s
GAG = (3.4, -10.6)
def s_you(u, b, t):                      # Henry to us; your house springs up behind him
    g = grow(b, at('tell me your name') - T_YOU - 0.1); s = sc(lerp((8.9, 1.7, -3.7), (7.9, 1.75, -4.5), u), lerp((6.4, 1.75, -8.6), (6.0, 1.8, -8.6), u), night=0.42, portal=1.0, eyes=0.5, t=t, fl=0.98, extra=[(GAG[0], GAG[1], 0.95 * g, 5)] if g > 0 else None)
    A(s, stick3d(7.0, -7.4, 0.42, pose('talk', t), t), henry(t, talk(t), 0.1, -0.2, 1.08)); s['labels'] = [sign((GAG[0], 3.7, GAG[1]), 'YOUR NAME', '#27ae60', (g - 0.6) * 4, 1.5)]; return s
def s_open(u, b, t):                     # it is getting bigger
    s = sc(lerp((-2.6, 0.7, -6.2), (-1.4, 1.0, -5.2), u), (0.0, 3.4, -14.0), night=0.95, portal=1.0, pr=PR * (1 + 0.45 * ez(u)), eyes=0.85, t=t, fl=0.85, shake=0.03 + 0.05 * u); return s
def s_team(u, b, t):                     # everybody steps up behind Henry
    k = out(b / 0.7); s = sc(lerp((13.1, 0.8, -4.9), (13.9, 1.1, -5.7), u), (14.0, 1.75, -9.6), night=0.35, t=t, fl=0.92)
    A(s, stick3d(14.0, -8.8, -0.05, pose('fists', t), t), henry(t, talk(t), -0.35, 0.95, 0.95)); crowd5(s, t, -10.4 + 0.7 * k, (12.75, 15.25, 11.7, 16.3), 'fists', -0.3, 0.0, 0.9); return s

T_YOU = at("and if you don't")
SHOTS = [(0.0, s_hook, 0), (at('and it was the worst') - 0.05, s_mistake, 0), (at('so every time') - 0.05, s_house, 1), (at('they get a house') - 0.35, s_street, 0), (at('and then one night'), s_arrive, 1),
         (at('black hood') - 0.05, s_eyes, 0), (at('he just hands') - 0.05, s_note, 0), (at('so we hit') - 0.05, s_250, 1), (at('he takes off') - 0.05, s_hood, 0), (T_ME - 0.04, s_me, 0), (at('same face') + 0.1, s_same, 0),
         (at("it's the henry") - 0.03, s_insta, 0), (at("he's got his") - 0.03, s_town, 1), (at("and he's been") - 0.03, s_count, 1), (at("and i'm like") - 0.03, s_why, 1), (T_SMILE - 0.03, s_smile, 0), (T_PORTAL - 0.05, s_rip, 1),
         (at('walks in') - 0.25, s_walkin, 0), (at('and last night') - 0.03, s_night, 0), (T_SOME - 0.03, s_scared, 0), (at('looked back') - 0.03, s_look, 0), (at('so right now') - 0.03, s_wide, 1),
         (at("if you've already") - 0.03, s_lock, 1), (T_YOU - 0.03, s_you, 1), (at('because when that') - 0.03, s_open, 1), (at('i am not') - 0.12, s_team, 0)]
BND = [s[0] for s in SHOTS] + [END]
FX = [("boom", 0.05, 0.6), ("riser", 0.2, 0.3), ("pop", BND[2] + 0.15, 0.5), ("ding", BND[2] + 0.6, 0.35)] + [("pop", BND[3] + 0.2 + 0.25 * i, 0.3) for i in range(5)] + \
     [("heartbeat", BND[4] + 0.2, 0.7), ("boom", BND[5], 0.5), ("whoosh", T_NOTE - 0.4, 0.5), ("ding", BND[7] + 0.1, 0.4), ("heartbeat", BND[8], 0.8), ("riser", BND[8] - 0.2, 0.6), ("boom", T_ME, 0.95), ("boing", BND[10] + 0.1, 0.35),
      ("boom", BND[11], 0.4)] + [("tick", BND[13] + 0.7, 0.5), ("heartbeat", T_IG0, 0.7), ("boom", T_PORTAL + 0.4, 1.0), ("whoosh", T_PORTAL + 0.35, 0.8), ("hiss", BND[17] + 0.9, 0.5), ("heartbeat", BND[18], 0.8), ("riser", BND[19] - 0.4, 0.5),
      ("boom", BND[20], 0.8), ("door", BND[22] + 1.25, 0.8), ("knock", BND[22] + 0.1, 0.25), ("pop", at('tell me your name'), 0.5), ("riser", BND[24], 0.7), ("boom", BND[25] + 0.05, 0.8)]
def tens(x): return 0 if BND[2] <= x < BND[4] or BND[7] <= x < BND[8] else 1 if x < 1 or BND[10] <= x < BND[15] or BND[21] <= x < BND[24] else 2
hud.steps = [(at('two hundred and fifty'), 250), (at('so right now'), TODAY['subscribers'])]
STORY = story(SHOTS, FX, 'town3d_story', tens)
