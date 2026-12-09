# HANRY_VIDEO - Henry's "state of the town" episode (3D), same animation as the latest growth episode.
# v4 (2026-12-09): one clear story: 1 follower = 1 house -> a stranger moved in -> at 250 we see his face -> follow.
# Natural voice (af_heart, no pitch shift), normal pace, few words on screen.
# v3 (2026-12-09): fixed opening (town + goal + population + 1 follower = 1 house + goals), fast and weird,
# no follower names on screen, the stranger stands on the 250 (town hall) lot, younger voice (am_puck, pitch up).
# v2 (2026-12-09): hook first ("every follower = a house"), the hooded stranger is the main tension,
# "at 250 the whole town changes", smoother voice (slower Kokoro, am_michael instead of fast am_fenrir).
# Only 250 matters for the stranger: he is unmasked at 250, nothing happens before.
# Run: STICKY_STATE=../state/town3d.json python town3d.py town3d_henry out.mp4 [frame list]
import os
import town3d_daily as D
from town3d_daily import s1, s2, s4, s5, base, henry, henry_tag, ghosts_all, name_labels, MID_CAM, MID_TGT, RES_LOTS, GHOSTS, FAR, STATE, TODAY
from town3d_day_stranger import with_stranger, e7, e8, e11, FOL, FOLLOW

SUBS = TODAY['subscribers']
PEOPLE = TODAY['residents']                     # houses on screen = people in Sticky Town
GOALS = STATE['goals']
BUILT = [g for g in GOALS if SUBS >= g['followers']]
NEXT = next((g for g in GOALS if SUBS < g['followers']), None)
FOL1 = FOL[:-1]                                  # subscriber / follower

def say_list(items):
    if len(items) == 1: return items[0]
    return ", ".join(items[:-1]) + " and " + items[-1]

def built_labels():
    out = []
    for g in GHOSTS:
        if any(b['name'] == g['kind'] for b in BUILT):
            out.append(((g['x'], (8.5 if g['kind'] == 'school' else 5.5) if g['kind'] in D.BUILD else g['ly'] * g['sc'], g['z']),
                        f"{g['kind'].upper()}: BUILT!", dict(bg="#27ae60", size=32, s=2.0)))
    return out

def s_houses(bt, d, tt):     # all houses + every name, built buildings highlighted
    hs = [(x, z, 1.0, 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
    gh, _ = ghosts_all(alpha=0.35, labels=False)
    for g in gh:
        if any(b['name'] == g['kind'] for b in BUILT): g['a'] = 1.0
    return base(MID_CAM, MID_TGT, A=henry('cheer', tt), hs=hs, gh=gh,
                labels=built_labels() + [henry_tag(s=1.6)], fog=FAR)

to_go = (NEXT['followers'] - SUBS) if NEXT else 0

def s_end(bt, d, tt):        # second half of the CTA zoom-out only (its start flies through a roof)
    return s5(d * 0.5 + bt * 0.5, d, tt)

beats = [
    dict(say=f"In Sticky Town, every new {FOL1} gets a house.", title=f"1 {FOL1.upper()} = 1 HOUSE", scene=s2,
         sfx=[("pop", 0.6, 0.4), ("pop", 1.4, 0.4)], tension=1, min=3.0),
    dict(say=f"{PEOPLE} people live here now.", title=f"{PEOPLE} HOUSES", scene=s_houses, sfx=[("ding", 0.3, 0.5)],
         tension=1, min=2.4),
    dict(say="But a few days ago... someone strange moved in.", title="SOMEONE STRANGE MOVED IN", scene=e7,
         sfx=[("boom", 0.2, 0.6), ("heartbeat", 0.8, 0.7)], tension=2, pre=0.3, min=3.4),
    dict(say="Nobody knows who he is.", title="WHO IS HE?", scene=e11, sfx=[("hiss", 0.2, 0.5)], tension=2, min=2.6),
    dict(say=f"He left one note. At 250 {FOL}... we see his face.", title="250 = WE SEE HIS FACE", scene=e8,
         sfx=[("scratch", 0.3, 0.5)], tension=2, min=4.4),
    dict(say=f"We're at {SUBS}. Only {250 - SUBS} to go.", title=f"{SUBS} / 250", scene=with_stranger(s4), tension=2, min=3.0),
    dict(say=f"{FOLLOW} to get your house... and to see who he is!", title=f"{FOLLOW.upper()} + SEE WHO HE IS", scene=with_stranger(s_end),
         sfx=[("whoosh", 0.3, 0.6)], tension=1, post=1.2, min=3.6),
]
if SUBS >= 250:
    raise SystemExit("250 reached: the stranger reveal is a milestone video, not this script")

STORY = dict(D.STORY, slug=f"henry_video_{TODAY['date']}", tag="STICKY TOWN", population=PEOPLE, beats=beats,
             voices={'n': os.environ.get('HENRY_VOICE', 'af_heart')}, speed=float(os.environ.get('HENRY_SPEED', '1.0')))
