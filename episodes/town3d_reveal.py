# Sticky Town 250 milestone (YouTube town): the town hall is built, the hooded stranger is unmasked - he is INSTAGRAM HENRY -
# and a portal opens on the empty downtown lot: at 500 they all come through (the new hype, chosen by the user 2026-12-20).
# Refuses to run before the town really has 250; REVEAL_DEMO=1 renders a private demo for the user (never publish that one).
# Run: STICKY_STATE=../state/town3d.json python town3d.py town3d_reveal out.mp4 [frame list]
import os, math
import numpy as np
import engine as E
import town3d_daily as D
from town3d import stick3d, ez
from town3d_daily import base, henry, MID_CAM, MID_TGT, RES_LOTS, FAR, NEAR, TODAY, STATE
from town3d_ep1 import v3
from town3d_hype_mystery import red_pulse
from town_life import alive, cut
import town3d_henry_parts as P

assert STATE.get('platform') != 'instagram', "this reveal is for the YouTube town only"
SUBS = TODAY['subscribers']
DEMO = os.environ.get('REVEAL_DEMO') == '1'
assert SUBS >= 250 or DEMO, f"the town has {SUBS}: never fake a milestone"

HALLX, HALLZ = 14.0, -14.0
BX, BZ = 14.0, -9.9                      # where the stranger stands: the plaza in front of the town hall
PX, PZ, PR = 0.0, -14.0, 2.5             # portal on the empty downtown lot (the 500 goal)
HOUSES = [(x, z, 1.0, 1 + i) for i, (x, z) in enumerate(RES_LOTS)]

def sc_(cam, tgt, A=None, B=None, dark=1.0, cap=0, n=0.0, hall=1.0, portal=0.0, eyes=0.0, crack=0.0, labels=None, overlay=None, fog=NEAR, q=0.0, tt=0.0):
    if q: cam = (cam[0] + q * math.sin(tt * 61), cam[1] + q * math.sin(tt * 47 + 1), cam[2] + q * math.sin(tt * 53 + 2))
    s = base(cam, tgt, A=A, hs=HOUSES, labels=labels, fog=fog)
    s['lots'] = []; s['build'] = dict(s['build'], townhall=hall); s['night'] = n
    if B is not None: s['B'] = B; s['bdark'] = dark; s['bcap'] = cap
    if portal > 0: s['portal'] = (PX, PZ, PR, portal); s['portal_eyes'] = eyes
    if crack: s['crack'] = (BX, 0.0, BZ, crack)
    if overlay: s['overlay'] = overlay
    return s

def hood(J, k, tt):                      # his hand goes up to the hood
    J = [np.array(j, float) for j in J]
    head, sh = J[0], J[6]; out = (sh - J[3]) / np.linalg.norm(sh - J[3])
    hand = J[8] * (1 - k) + (head + out * 0.36 + np.array([0, 0.12 + 0.015 * math.sin(tt * 9), 0])) * k
    J[7] = J[7] * (1 - k) + ((sh + hand) / 2 + out * 0.34 + np.array([0, -0.06, 0])) * k; J[8] = hand
    return J

def r_open(bt, d, tt):                   # cold open: the eyes
    u = ez(bt / d)
    return sc_(v3((BX - 1.6, 2.7, BZ + 3.4), (BX - 0.7, 2.75, BZ + 1.9), u), (BX, 2.72, BZ), B=stick3d(BX, BZ, -0.3, 'stand', tt, s=1.3),
               n=1.0, hall=0.0, crack=7.5, overlay=red_pulse)

def r_party(bt, d, tt):
    u = ez(bt / d); s = sc_(v3((D.HX + 0.4, 1.9, D.HZ + 5.4), (D.HX + 0.4, 1.75, D.HZ + 4.2), u), (D.HX, 1.8, D.HZ - 0.3), A=henry('cheer', tt), hall=0.0, overlay=P.confetti(0.0))
    return s

def r_hall(bt, d, tt):                   # the town hall rises out of the ground
    u = ez(bt / d); p = min(1.0, max(0.0, (bt - 0.35) / 1.5)); p = 1 - (1 - p) ** 3
    s = sc_(v3((6.5, 11.0, 7.0), (8.0, 7.0, 3.0), u), (HALLX - 0.6, 3.6, HALLZ), hall=max(0.002, p), q=0.22 * (1 - p) if bt > 0.35 else 0, tt=tt, overlay=P.confetti(1.5))
    return s

def r_hood(bt, d, tt):                   # he is standing on the plaza; the sky goes dark; hand to the hood
    u = ez(bt / d)
    J = hood(stick3d(BX, BZ, -0.25, 'stand', tt, s=1.3), ez((bt - 0.5) / 0.8), tt)
    return sc_(v3((BX - 4.6, 2.6, BZ + 7.2), (BX - 2.0, 2.5, BZ + 4.2), u), (BX, 2.2, BZ), B=J, n=0.8 * ez(bt / 0.8), crack=7.5, overlay=red_pulse)

def r_unmask(bt, d, tt):                 # the darkness burns off him from the top down
    k = ez((bt - 0.15) / 1.25); u = ez(bt / d)
    J = stick3d(BX, BZ, -0.1, 'shrug' if k < 0.9 else 'wave', tt, s=1.3 - 0.2 * k)
    return sc_(v3((BX - 0.9, 2.4, BZ + 4.6), (BX - 0.3, 2.2, BZ + 3.7), u), (BX, 2.0, BZ), B=J, dark=1.0 - k, cap=1, n=0.8 * (1 - k), crack=7.5 * (1 - k), q=0.05 * (1 - k), tt=tt)

def two(bt, d, tt, pa='shock', pb='wave', tags=True):   # both Henrys face to face on the plaza
    u = ez(bt / d); x0, z0 = BX - 1.15, BZ + 0.5
    A = stick3d(x0, z0, 0.75, 'shrug' if pa == 'shock' else pa, tt); B = stick3d(BX + 0.75, BZ + 0.3, -0.6, pb, tt + 1, s=1.0)
    labs = [((x0, 2.5, z0), "YOUTUBE HENRY", dict(bg="#e6281e", size=30, s=0.95)), ((BX + 0.75, 2.5, BZ + 0.3), "INSTAGRAM HENRY", dict(bg="#e1306c", size=30, s=0.95))] if tags else []
    return sc_(v3((BX - 0.6, 2.5, BZ + 8.0), (BX - 0.3, 2.4, BZ + 6.9), u), (BX - 0.15, 1.95, BZ), A=A, B=B, dark=0.0, cap=1, labels=labs)

def r_two(bt, d, tt): return two(bt, d, tt)

def r_talk(bt, d, tt):                   # he talks to the camera
    u = ez(bt / d)
    return sc_(v3((BX + 0.5, 2.0, BZ + 4.0), (BX + 0.25, 1.95, BZ + 3.2), u), (BX, 1.8, BZ), B=stick3d(BX, BZ, 0.1, 'point' if bt > d * 0.45 else 'shrug', tt, s=1.0), dark=0.0, cap=1, n=0.35 * u)

PCAM0, PCAM1 = (5.0, 10.5, 9.0), (2.0, 8.5, 4.5)
def r_portal(bt, d, tt):                 # the portal tears open on the empty downtown lot
    u = ez(bt / d); o = min(1.0, max(0.0, (bt - 0.35) / 0.7)); o = E.ease_out_back(o) if o > 0 else 0.0
    return sc_(v3(PCAM0, PCAM1, u), (PX, 3.0, PZ), n=0.75 * ez(bt / 0.5), portal=o, q=0.3 * math.exp(-max(0, bt - 0.35) * 1.8) if bt > 0.35 else 0, tt=tt)

def r_leave(bt, d, tt):                  # Instagram Henry walks into it; our Henry watches
    u = ez(bt / d); z = PZ + 4.2 - 5.4 * min(1.0, bt / (d * 0.75))
    B = stick3d(PX, z, math.pi, 'walk', tt, s=1.0) if z > PZ - 1.0 else None
    A = stick3d(PX + 2.6, PZ + 5.2, math.pi + 0.45, 'shrug', tt)
    return sc_(v3((PX + 3.6, 5.6, PZ + 14.5), (PX + 1.6, 5.0, PZ + 12.8), u), (PX + 0.3, 2.6, PZ), A=A, B=B, dark=0.0, cap=1, n=0.75, portal=1.0)

def r_eyes(bt, d, tt):                   # then the eyes light up inside
    u = ez(bt / d)
    return sc_(v3((PX + 1.0, 3.4, PZ + 11.5), (PX, 3.2, PZ + 8.0), u), (PX, 3.0, PZ), n=0.9, portal=1.0, eyes=0.7 * min(1.0, max(0.0, (bt - 0.4) / 1.4)))

def r_town(bt, d, tt):                   # the whole town with the glowing portal in the middle
    u = ez(bt / d)
    s = sc_(v3((PX + 4, 22, PZ + 34), (PX + 2, 40, PZ + 58), u), (PX + 2, 0, PZ + 4), A=henry('stand', tt), n=0.55, portal=1.0, eyes=0.7, fog=FAR)
    s['labels'] = [((HALLX - 1.5, 9.6, HALLZ + 1), "TOWN HALL", dict(bg="#27ae60", size=32, s=1.7))]
    return s

def r_defend(bt, d, tt):                 # new houses = the defence; comment box on top
    s = P.s_yourhouse(bt, d, tt); s['build'] = dict(s['build'], townhall=1.0); return s

beats = [
    dict(say="Two hundred and fifty subscribers!", title="WE HIT 250!", scene=lambda bt, d, tt: r_open(bt, 0.7, tt) if bt < 0.7 else r_party(bt - 0.7, d - 0.7, tt),
         sfx=[("boom", 0.0, 0.6), ("ding", 0.75, 0.5)], tension=1, pre=0.5, min=2.6),
    dict(say="So we built the town hall!", title="TOWN HALL!", scene=r_hall, sfx=[("boom", 0.3, 0.6), ("riser", 0.2, 0.4), ("ding", 1.7, 0.5)], tension=1, min=3.0),
    dict(say="And now... we finally see his face.", title="WHO IS HE?", scene=r_hood, sfx=[("heartbeat", 0.2, 0.7), ("hiss", 0.9, 0.5)], tension=2, min=2.8),
    dict(say="Wait... what?!", scene=r_unmask, sfx=[("riser", 0.0, 0.6), ("boom", 1.3, 0.8)], tension=2, pre=1.2, min=2.5),
    dict(say="It's Instagram Henry! He was spying on us!", title="INSTAGRAM HENRY?!", title_box="#e1306c", title_col="#ffffff", scene=r_two,
         sfx=[("boom", 0.0, 0.6)], flash=True, tension=1, min=3.0),
    dict(say=[('ig', "I only came to count you."), ('ig', "At five hundred... we are all coming.")], title="HE CAME TO COUNT US", scene=r_talk, sfx=[("heartbeat", 1.6, 0.6)], tension=2, min=3.6),
    dict(say="Then a portal opened in our town!", title="A PORTAL?!", title_box="#8a0f5c", title_col="#ffffff", scene=cut(r_portal, r_leave),
         sfx=[("boom", 0.3, 0.9), ("whoosh", 0.4, 0.7)], tension=2, drop=True, min=4.6),
    dict(say="And something is looking at us from inside.", title="DON'T LOOK INSIDE", scene=r_eyes, sfx=[("hiss", 0.4, 0.5), ("heartbeat", 1.0, 0.7)], tension=2, min=2.9),
    dict(say="At 500 subscribers, they come through. Every new house helps us defend the town!", title="500 = THE INVASION", title_box="#8a0f5c", title_col="#ffffff",
         scene=r_town, sfx=[("riser", 0.0, 0.5), ("boom", 1.9, 0.6)], tension=2, min=4.0),
    dict(say="Subscribe, and write your name to join us!", title="SUBSCRIBE + WRITE YOUR NAME", scene=P.with_comment(r_defend),
         sfx=[("pop", 0.3, 0.5), ("ding", 2.0, 0.5)], tension=1, post=1.2, min=4.0),
]

STORY = dict(D.STORY, slug="town3d_reveal_250", tag="STICKY TOWN", population=TODAY['residents'], beats=beats, voices={'n': 'am_adam', 'ig': 'am_echo'}, speed=1.08)
