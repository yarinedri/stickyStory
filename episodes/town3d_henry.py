# HANRY_VIDEO - Henry's "state of the town" episode (3D), same animation as the latest growth episode.
# Reuses the scenes of town3d_daily (the newest Henry episode) and reads state/town3d.json (newest row of days).
# Run: STICKY_STATE=../state/town3d.json python town3d.py town3d_henry out.mp4 [frame list]
import os
import town3d_daily as D
from town3d_daily import (s1, s2, s3, s4, s5, base, henry, henry_tag, ghosts_all, name_labels,
                          MID_CAM, MID_TGT, RES_LOTS, RES, GHOSTS, FAR, STATE, TODAY)

SUBS = TODAY['subscribers']
PEOPLE = TODAY['residents']                     # houses on screen = people in Sticky Town
GOALS = STATE['goals']
BUILT = [g for g in GOALS if SUBS >= g['followers']]
NEXT = next((g for g in GOALS if SUBS < g['followers']), None)

def a_an(w): return ("an " if w[0].lower() in "aeiou" else "a ") + w

def say_list(items):
    if len(items) == 1: return items[0]
    return ", ".join(items[:-1]) + " and " + items[-1]

def built_labels():
    out = []
    for g in GHOSTS:
        if any(b['name'] == g['kind'] for b in BUILT):
            out.append(((g['x'], (8.5 if g['kind'] == 'school' else 5.5) if g['kind'] in D.BUILD else g['ly'] * g['sc'], g['z']), f"{g['kind'].upper()}: BUILT!", dict(bg="#27ae60", size=32, s=2.0)))
    return out

def s_houses(bt, d, tt):     # all houses + every name, built buildings highlighted
    hs = [(x, z, 1.0, 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
    gh, _ = ghosts_all(alpha=0.35, labels=False)
    for g in gh:
        if any(b['name'] == g['kind'] for b in BUILT): g['a'] = 1.0
    return base(MID_CAM, MID_TGT, A=henry('cheer', tt), hs=hs, gh=gh,
                labels=name_labels() + built_labels() + [henry_tag(s=1.6)], fog=FAR)

def s_story(bt, d, tt):      # "one random follower gets their own story": names light up one by one
    hs = [(x, z, 1.0, 1 + i) for i, (x, z) in enumerate(RES_LOTS)]
    gh, _ = ghosts_all(alpha=0.35, labels=False)
    labs = name_labels(a=0.55)
    if labs:
        k = int(bt * 5) % len(labs) if bt < d * 0.7 else (len(labs) - 1) // 2
        P, txt, st = labs[k]
        labs[k] = (P, txt, dict(st, bg="#e67e22", s=2.1, a=1.0))
    return base(MID_CAM, MID_TGT, A=henry('wave', tt), hs=hs, gh=gh, labels=labs + [henry_tag(s=1.6)], fog=FAR)

people_word = "person" if PEOPLE == 1 else "people"
houses_word = "house" if PEOPLE == 1 else "houses"
line3 = f"That means {PEOPLE} new {houses_word}!"
if BUILT:
    line3 += f" And the town already has {say_list([a_an(b['label'].lower()) for b in BUILT])}!"

beats = [
    dict(say="Hi! This is Henry, and this is Sticky Town.", title="THIS IS HENRY", scene=s1,
         sfx=[("pop", 0.1, 0.4)], tension=0, min=2.2),
    dict(say=f"Right now, Sticky Town has {PEOPLE} {people_word}.", title=f"POPULATION: {PEOPLE}", scene=s2,
         sfx=[("whoosh", 0.0, 0.6), ("pop", 2.0, 0.5)], tension=1, min=3.0),
    dict(say=line3, title=f"{PEOPLE} NEW {houses_word.upper()}", scene=s_houses, sfx=[("ding", 0.2, 0.5)], tension=1, min=2.4),
    dict(say="Every new follower gets a house here in Sticky Town.", title="1 FOLLOWER = 1 HOUSE", scene=s3,
         sfx=[("pop", 0.3, 0.4)], tension=1, min=2.6),
    dict(say="And once a day, one random follower is picked to get their own story on our page.",
         title="DAILY STORY: YOU?", scene=s_story, sfx=[("ding", 0.3, 0.5)], tension=1, drop=True, min=3.6),
    dict(say="Help Henry grow the town!", title="HELP HENRY GROW THE TOWN", scene=s1, tension=1, min=1.8),
]
if NEXT:
    beats.append(dict(say=f"Right now, we're working on the {NEXT['label'].lower()}, which needs {NEXT['followers']:,} followers. Can we make it?",
                      title=f"NEXT: {NEXT['label']} · {NEXT['followers']:,}", scene=s4, tension=2, min=3.8))
beats.append(dict(say="Follow, and write your name in the comments to find out!", title="FOLLOW + COMMENT YOUR NAME",
                  scene=s5, sfx=[("whoosh", 0.4, 0.6)], tension=1, post=1.2, min=4.2))

STORY = dict(D.STORY, slug=f"henry_video_{TODAY['date']}", tag="STICKY TOWN", population=PEOPLE, beats=beats)
