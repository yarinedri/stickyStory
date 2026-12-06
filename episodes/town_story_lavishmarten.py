# Sticky Town Stories - YouTube resident LavishMarten (closed twist story, ~40s, regular 2D stickman)
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
LM = {'acc': {'hair': '#c0392b'}}
STREET = [("lamp_glow", 300, 1380, 0.8), ("lamp_glow", 780, 1380, 0.8)]
import random as _r
_r.seed(71)
_PTS = [(_r.randint(50, 1030), _r.randint(150, 1000), _r.randint(20, 34)) for _ in range(45)]
STARS = [("lamp_glow", x, y, 1, dict(col=(0.7, 0.8, 1), r=r * 3, a=0.35)) for x, y, r in _PTS] + \
        [("lamp_glow", x, y, 1, dict(col=(1, 1, 0.9), r=r, a=1.0)) for x, y, r in _PTS] + \
        [("lamp_glow", 840, 300, 1, dict(col=(1, 1, 0.85), r=150, a=0.9))]
NIGHT = dict(col="#03050f", col2="#0a1430")

STORY = dict(
    slug="town_lavishmarten", mood="comedy", tag="STICKY TOWN", speed=1.28,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'lm': 'am_liam'},
    pron={'LavishMarten': 'Lavish Marten'},
    chars={'henry': HENRY, 'lm': LM},
    beats=[
        dict(say="Every night at exactly three A M, every single light in Sticky Town switched off.", title="LIGHTS OUT",
             bg="hall_out", dark_overlay=0.6, sfx=[("click", 0.2, 0.7), ("boom", 0.5, 0.5)], shake=6, tension=2),
        dict(say=[('henry', "A blackout? Every night? Somebody is doing this on purpose.")], bg="hall_out", dark_overlay=0.4,
             actors=[dict(c='henry', x=420, pose='scared', face='worried', s=1.2)], tension=1),
        dict(say="Only one neighbor was always awake at three. LavishMarten.", title="MEET LAVISHMARTEN",
             bg="rays", bgk=dict(col="#2a1018", col2="#45202a"),
             actors=[dict(c='lm', x=540, pose='wave', face='grin', s=1.2, pop=1)], sfx=[("boing", 0.2, 0.6)], tension=0),
        dict(say="So Henry waited by the power box. Click. And there was LavishMarten, hand on the switch.", title="CAUGHT!",
             bg="hall_out", dark_overlay=0.45, props=STREET,
             actors=[dict(c='henry', x=240, pose='shock', face='shock'), dict(c='lm', x=820, pose='point', face='shock', dir=-1)],
             sfx=[("click", 0.0, 0.7), ("whoosh", 0.4, 0.6)], flash=True, shake=6, tension=2),
        dict(say=[('henry', "You turned off the whole town?"), ('lm', "Shh. Don't look at me. Look up.")],
             bg="hall_out", dark_overlay=0.45, actors=[dict(c='henry', x=300, pose='angry', face='grumpy'), dict(c='lm', x=780, pose='point', face='smirk', dir=-1)], tension=1),
        dict(say="Above Sticky Town, with every lamp off, the sky was full of stars. Thousands of them.", title="THE STARS",
             bg="rays", bgk=NIGHT, props=STARS, sfx=[("riser", 0.0, 0.4), ("ding", 2.4, 0.5)], tension=0, drop=True),
        dict(say=[('lm', "I've been making a map. One star for every neighbor. Seventy one stars."), ('henry', "That one is mine?")],
             bg="rays", bgk=NIGHT, props=STARS, actors=[dict(c='henry', x=300, pose='think', face='happy'), dict(c='lm', x=780, pose='point', face='happy', dir=-1)], tension=0),
        dict(say=[('henry', "Which one is yours?"), ('lm', "I gave them all away. I didn't keep one.")],
             bg="rays", bgk=NIGHT, props=STARS, actors=[dict(c='henry', x=300, pose='stand', face='sad'), dict(c='lm', x=780, pose='shrug', face='happy', dir=-1)], tension=1),
        dict(say="The next night, the whole town switched off their lights together, and named the brightest star after LavishMarten.", title="LAVISH'S STAR",
             bg="rays", bgk=NIGHT, props=STARS + [("sign", 540, 860, 0.8, dict(txt="LAVISH'S STAR", col="#ffe600"))],
             actors=[dict(c='henry', x=260, pose='cheer', face='grin'), dict(c='lm', x=800, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("ding", 3.0, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. Your star is already waiting.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='lm', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
