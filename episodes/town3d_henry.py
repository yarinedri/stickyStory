# HANRY_VIDEO - Henry's "state of the town" episode (3D), same animation as the latest growth episode.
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

people_word = "person" if PEOPLE == 1 else "people"
goal_say = ", ".join(f"{b['label'].lower()}, done" for b in BUILT)
goal_title = (" + ".join(b['label'] for b in BUILT) + ": DONE") if BUILT else ""
if NEXT:
    goal_say = (goal_say + "! " if goal_say else "") + f"Next... the {NEXT['label'].lower()}, at {NEXT['followers']:,}."
    goal_title = (goal_title + " · " if goal_title else "") + f"NEXT: {NEXT['label']} {NEXT['followers']:,}"

beats = [
    # fixed opening for every Henry video: the town, its goal, the population, the rule, the goals
    dict(say="This is Sticky Town!", title="STICKY TOWN", scene=s1, sfx=[("pop", 0.1, 0.4)], tension=1, min=1.3),
    dict(say="Our goal? Grow the town as big as we can!", title="GOAL: GROW THE TOWN", scene=s2,
         sfx=[("whoosh", 0.0, 0.5)], tension=1, min=2.0),
    dict(say=f"Right now, {PEOPLE} {people_word} live here.", title=f"POPULATION: {PEOPLE}", scene=s_houses,
         sfx=[("pop", 0.2, 0.4)], tension=1, min=1.8),
    dict(say=f"And every new {FOL1} adds a house!", title=f"+1 {FOL1.upper()} = +1 HOUSE", scene=s2,
         sfx=[("ding", 0.3, 0.5)], tension=1, min=1.8),
    dict(say=goal_say, title=goal_title, scene=with_stranger(s4), sfx=[("pop", 0.2, 0.4)], tension=1, min=2.6),
    # the stranger on the 250 lot
    dict(say="Wait... who is THAT?", title="WAIT... WHO IS THAT?", scene=e7, sfx=[("boom", 0.0, 0.6), ("heartbeat", 0.4, 0.7)],
         tension=2, min=1.8),
    dict(say="Nobody knows. He just showed up... right where the town hall goes.", title="NO NAME. NO FACE.", scene=e11,
         sfx=[("hiss", 0.2, 0.5)], tension=2, min=2.6),
]
if NEXT and NEXT['followers'] == 250:
    beats.append(dict(say="At 250, the whole town changes... and we see his face!", title="250 = EVERYTHING CHANGES",
                      scene=e8, sfx=[("scratch", 0.2, 0.5)], tension=2, min=3.0))
    beats.append(dict(say=f"{250 - SUBS} to go! {FOLLOW} and get your house!", title=f"{250 - SUBS} TO GO · {FOLLOW.upper()}!",
                      scene=with_stranger(s5), sfx=[("whoosh", 0.3, 0.6)], tension=1, post=1.0, min=2.6))
else:
    beats.append(dict(say=f"{FOLLOW} and get your house!", title=f"{FOLLOW.upper()} = YOUR HOUSE",
                      scene=with_stranger(s5), sfx=[("whoosh", 0.3, 0.6)], tension=1, post=1.0, min=2.4))

STORY = dict(D.STORY, slug=f"henry_video_{TODAY['date']}", tag="STICKY TOWN", population=PEOPLE, beats=beats,
             voices={'n': os.environ.get('HENRY_VOICE', 'am_puck')}, speed=float(os.environ.get('HENRY_SPEED', '1.15')),
             pitch=float(os.environ.get('HENRY_PITCH', '1.25')))
