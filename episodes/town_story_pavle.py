# Sticky Town Stories (YouTube town) - resident PavleStevanovic-p2f, "Pavle" (closed twist story, ~40s, regular 2D stickman)
# Wrote in a comment "Can I join". Kind twist: every group in town told him "sorry, we're full" - because the whole town
# was busy secretly getting ready to welcome him.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
PAVLE = {'acc': {'hair': '#3b2a1a'}}
MAY = {'acc': {'hair': '#f1c40f'}}

STORY = dict(
    slug="town_pavle", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'pavle': 'am_liam', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'pavle': PAVLE, 'may': MAY},
    beats=[
        dict(say=[('pavle', "Can I join?")], title="CAN I JOIN?",
             bg="hall_out", props=[("door", 760, 1540, 1.0)],
             actors=[dict(c='pavle', x=420, pose='knock', face='happy', s=1.2, pop=1)],
             sfx=[("knock", 0.1, 0.6), ("pop", 0.5, 0.5)], tension=1),
        dict(say="This is Pavle. He just moved into Sticky Town, and he asked everyone the same thing.",
             title="MEET PAVLE", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='pavle', x=540, pose='wave', face='smirk', s=1.2)], tension=1),
        dict(say=[('may', "Sorry Pavle, the soccer team is full!")], title="FULL",
             bg="street_day", actors=[dict(c='may', x=700, pose='shrug', face='worried', dir=-1), dict(c='pavle', x=360, pose='stand', face='neutral')],
             sfx=[("boing", 0.6, 0.5)], tension=1),
        dict(say="The choir was full. The bakery was full. Even the chess club was full. And it only had two people.",
             title="FULL. FULL. FULL.", bg="street_day", dark_overlay=0.2,
             actors=[dict(c='pavle', x=540, pose='shrug', face='worried', s=1.1)],
             sfx=[("knock", 0.3, 0.5), ("knock", 1.4, 0.5), ("knock", 2.4, 0.5)], tension=2),
        dict(say="That night, Pavle walked home alone. And every window in town was dark.",
             title="ALONE?", bg="living_night", props=[("lamp_glow", 540, 1350, 0.9)],
             actors=[dict(c='pavle', x=540, pose='walk', face='worried')],
             sfx=[("heartbeat", 0.5, 0.6)], tension=2),
        dict(say="He opened his door... and the lights came on.", title="CLICK.",
             bg="hall_dark", props=[("door", 540, 1540, 1.1)],
             actors=[dict(c='pavle', x=540, pose='freeze', face='shock', s=1.15)],
             sfx=[("boom", 0.9, 0.6)], flash=True, tension=2),
        dict(say=[('henry', "Surprise! Welcome to Sticky Town, Pavle!")], title="SURPRISE!",
             bg="party", bgk=dict(banner="WELCOME PAVLE"), props=[("balloons", 180, 700, 1.0), ("cake", 540, 1500, 1.0)],
             actors=[dict(c='henry', x=260, pose='cheer', face='grin'), dict(c='pavle', x=540, pose='shock', face='shock'), dict(c='may', x=820, pose='cheer', face='happy', dir=-1)],
             sfx=[("ding", 0.3, 0.6)], tension=0),
        dict(say="Everyone was full because everyone was here. All week, the whole town had been getting his party ready.",
             title="THEY WERE ALL HERE", bg="party", bgk=dict(banner="WELCOME PAVLE"), props=[("balloons", 900, 700, 1.0)],
             actors=[dict(c='pavle', x=540, pose='cry_happy', face='happy', s=1.1)], tension=0),
        dict(say=[('may', "So, Pavle... can WE join?")], title="CAN WE JOIN?",
             bg="party", bgk=dict(banner="WELCOME PAVLE"),
             actors=[dict(c='may', x=300, pose='point', face='grin'), dict(c='pavle', x=760, pose='cheer', face='grin', dir=-1)],
             sfx=[("boing", 0.6, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='pavle', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
