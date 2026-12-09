# HANRY_VIDEO - Henry's "state of the town" episode (3D), same animation as the latest growth episode.
# v2 (2026-12-09): hook first ("every follower = a house"), the hooded stranger is the main tension,
# "at 250 the whole town changes", smoother voice (slower Kokoro, am_michael instead of fast am_fenrir).
# Only 250 matters for the stranger: he is unmasked at 250, nothing happens before.
# Run: STICKY_STATE=../state/town3d.json python town3d.py town3d_henry out.mp4 [frame list]
import os
import town3d_daily as D
from town3d_daily import s2, s4, s5, base, henry, henry_tag, ghosts_all, name_labels, MID_CAM, MID_TGT, RES_LOTS, GHOSTS, FAR, STATE, TODAY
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
                labels=[l for l in name_labels() if l[1].strip() != '?'] + built_labels() + [henry_tag(s=1.6)], fog=FAR)

people_word = "person" if PEOPLE == 1 else "people"
built_names = [b['label'].lower() for b in BUILT]
if built_names:
    built_line = f"We already built the {say_list(built_names)}!"
    built_title = " + ".join(b['label'] for b in BUILT) + ": BUILT!"
else:
    built_line, built_title = "Every house makes the town bigger.", "THE TOWN IS GROWING"

beats = [
    # hook: the rule of the town, in the first two seconds
    dict(say=f"Every new {FOL1} gets a house in this town.", title=f"1 {FOL1.upper()} = 1 HOUSE", scene=s2,
         sfx=[("whoosh", 0.0, 0.6), ("pop", 1.2, 0.5)], tension=1, min=2.4),
    dict(say=f"Right now, {PEOPLE} {people_word} live in Sticky Town.", title=f"POPULATION: {PEOPLE}", scene=s_houses,
         sfx=[("pop", 0.3, 0.4)], tension=1, min=2.6),
    dict(say=built_line, title=built_title, scene=with_stranger(s_houses), sfx=[("ding", 0.2, 0.5)], tension=1, min=2.4),
    # the stranger
    dict(say="But someone else moved in too.", title="WHO IS HE?", scene=e7, sfx=[("heartbeat", 0.0, 0.7)], tension=2, min=2.6),
    dict(say="No name. No face. He's just waiting.", title="NO NAME. NO FACE.", scene=e11, sfx=[("hiss", 0.2, 0.5)], tension=2, min=3.0),
]
if NEXT and NEXT['followers'] == 250:
    beats.append(dict(say=f"At 250 {FOL}, the whole town changes... and we finally see his face.",
                      title="250 = EVERYTHING CHANGES", scene=e8, sfx=[("scratch", 0.3, 0.5)], tension=2, min=4.2))
    beats.append(dict(say=f"Only {250 - SUBS} to go.", title=f"{250 - SUBS} TO GO", scene=with_stranger(s4), tension=2, min=1.8))
elif NEXT:
    beats.append(dict(say=f"Next, the {NEXT['label'].lower()} at {NEXT['followers']:,} {FOL}. Only {NEXT['followers'] - SUBS} to go.",
                      title=f"NEXT: {NEXT['label']} · {NEXT['followers']:,}", scene=with_stranger(s4), tension=2, min=3.6))
beats.append(dict(say=f"{FOLLOW} to get your house, and comment your name to move in!", title=f"{FOLLOW.upper()} = YOUR HOUSE",
                  scene=with_stranger(s5), sfx=[("whoosh", 0.4, 0.6)], tension=1, post=1.2, min=4.2))

STORY = dict(D.STORY, slug=f"henry_video_{TODAY['date']}", tag="STICKY TOWN", population=PEOPLE, beats=beats,
             voices={'n': os.environ.get('HENRY_VOICE', 'am_michael')}, speed=float(os.environ.get('HENRY_SPEED', '1.05')))
