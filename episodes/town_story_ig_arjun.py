# Sticky Town Stories (Instagram town) - resident notur.arjun2, "Arjun" (closed twist story, ~40s, regular 2D stickman)
# Kind twist: Arjun keeps losing the town's paper-plane contest - every plane flies backwards. In the end the wind
# carries his last plane straight to a kid who was stuck alone on the roof... and the backwards plane saves the day.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
ARJUN = {'acc': {'hair': '#2b1d14'}}
MAY = {'acc': {'hair': '#f1c40f'}}

STORY = dict(
    slug="town_ig_arjun", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'arjun': 'am_liam', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'arjun': ARJUN, 'may': MAY},
    beats=[
        dict(say=[('arjun', "Why does it always fly backwards?!")], title="BACKWARDS?!",
             bg="street_day",
             actors=[dict(c='arjun', x=540, pose='facepalm', face='worried', s=1.2, pop=1)],
             sfx=[("whoosh", 0.1, 0.6), ("boing", 0.6, 0.5)], tension=1),
        dict(say="This is Arjun. Every year, Sticky Town holds a paper plane contest. And every year, Arjun's plane flies the wrong way.",
             title="MEET ARJUN", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='arjun', x=540, pose='wave', face='smirk', s=1.2)], tension=1),
        dict(say=[('henry', "Three, two, one... throw!")], title="THROW!",
             bg="street_day", actors=[dict(c='henry', x=300, pose='point', face='grin'), dict(c='arjun', x=720, pose='swing', face='happy', dir=-1)],
             sfx=[("whoosh", 0.5, 0.6)], tension=1),
        dict(say="Everyone's plane flew forward. Arjun's did a loop... and landed on his own head.",
             title="BONK.", bg="street_day",
             actors=[dict(c='arjun', x=540, pose='shrug', face='worried', s=1.1)],
             sfx=[("boing", 0.6, 0.6)], tension=1),
        dict(say="Then everyone heard a small voice. Little May was stuck on the bakery roof, and the ladder had fallen.",
             title="HELP!", bg="street_day", dark_overlay=0.25,
             actors=[dict(c='may', x=760, pose='scared', face='worried', s=0.8, dir=-1), dict(c='arjun', x=320, pose='freeze', face='shock')],
             sfx=[("heartbeat", 0.4, 0.6)], tension=2),
        dict(say=[('arjun', "I have one plane left. Write: hold on, help is coming!")], title="ONE LAST PLANE",
             bg="street_day", actors=[dict(c='arjun', x=540, pose='hold', face='grin', s=1.15)],
             sfx=[("scratch", 0.3, 0.5)], tension=2),
        dict(say="He threw it away from the roof... and of course, it flew backwards. Straight up. Right into May's hands.",
             title="STRAIGHT TO HER", bg="rays", bgk=dict(col="#1a1030", col2="#2c1c48"),
             actors=[dict(c='may', x=540, pose='cheer', face='happy', s=1.0)],
             sfx=[("whoosh", 0.2, 0.6), ("ding", 2.6, 0.6)], flash=True, tension=2),
        dict(say="May smiled and waited calmly, while the whole town carried the ladder back. She was down in a minute.",
             title="SAFE!", bg="party", bgk=dict(banner="ARJUN'S PLANE"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='henry', x=260, pose='cheer', face='grin'), dict(c='may', x=540, pose='cheer', face='happy', s=0.8), dict(c='arjun', x=820, pose='cry_happy', face='happy', dir=-1)],
             tension=0),
        dict(say=[('henry', "New contest rule: the best plane is the one that flies where it's needed.")], title="NEW RULE",
             bg="party", bgk=dict(banner="ARJUN'S PLANE"),
             actors=[dict(c='henry', x=300, pose='point', face='grin'), dict(c='arjun', x=760, pose='cheer', face='grin', dir=-1)],
             sfx=[("pop", 0.5, 0.5)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='arjun', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
