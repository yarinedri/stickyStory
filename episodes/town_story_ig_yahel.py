# Sticky Town Stories (Instagram town) - resident Yahel (closed twist story, ~40s, regular 2D stickman)
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
YAHEL = {'acc': {'hair': '#2c3e50'}}

STORY = dict(
    slug="town_ig_yahel", mood="comedy", tag="STICKY TOWN", speed=1.18,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'yahel': 'am_eric'},
    chars={'henry': HENRY, 'yahel': YAHEL},
    beats=[
        dict(say="One morning, every yard in Sticky Town had a hole in it. A small, perfect hole.", title="THE MYSTERY HOLES",
             bg="street_day", sfx=[("boom", 0.1, 0.6)], shake=6, tension=2),
        dict(say=[('henry', "Moles? Aliens? Who digs a hole in front of every house?")], bg="street_day",
             actors=[dict(c='henry', x=380, pose='scared', face='worried', s=1.2)], tension=1),
        dict(say="Only one neighbor had muddy shoes. Yahel.", title="MEET YAHEL",
             bg="rays", bgk=dict(col="#14281a", col2="#1f4228"),
             actors=[dict(c='yahel', x=540, pose='wave', face='grin', s=1.2, pop=1)], sfx=[("boing", 0.2, 0.6)], tension=0),
        dict(say="That night, Henry hid behind a lamp. And there was Yahel. With a shovel.", title="CAUGHT!",
             bg="hall_out", dark_overlay=0.3, props=[("lamp_glow", 300, 1380, 0.8)],
             actors=[dict(c='henry', x=240, pose='shock', face='shock'), dict(c='yahel', x=820, pose='hold', face='shock', dir=-1)],
             sfx=[("whoosh", 0.0, 0.6)], flash=True, shake=6, tension=2),
        dict(say=[('henry', "You dug up the whole town?"), ('yahel', "Not dug up. Planted! Wait until morning.")],
             bg="hall_out", dark_overlay=0.3, actors=[dict(c='henry', x=300, pose='angry', face='grumpy'), dict(c='yahel', x=780, pose='shrug', face='smirk', dir=-1)], tension=1),
        dict(say="In the morning, every hole had a tiny tree. One hundred and forty seven trees. One for every neighbor.", title="147 TREES",
             bg="street_day", props=[("plant", 260, 1500, 0.9), ("plant", 540, 1500, 0.9), ("plant", 820, 1500, 0.9)],
             sfx=[("ding", 1.8, 0.5)], tension=0, drop=True),
        dict(say=[('henry', "Why trees?"), ('yahel', "So every new neighbor has something growing with them.")],
             bg="street_day", actors=[dict(c='henry', x=300, pose='think', face='neutral'), dict(c='yahel', x=780, pose='give', face='happy', dir=-1)], tension=0),
        dict(say=[('henry', "And your yard?"), ('yahel', "I used my last seed on yours.")],
             bg="street_day", actors=[dict(c='henry', x=300, pose='stand', face='sad'), dict(c='yahel', x=780, pose='shrug', face='happy', dir=-1)], tension=1),
        dict(say="So that night, the whole town came with shovels. Yahel woke up to the biggest tree in Sticky Town.", title="YAHEL'S TREE",
             bg="street_day", props=[("plant", 540, 1500, 1.6), ("sign", 540, 860, 0.8, dict(txt="THANK YOU YAHEL", col="#ffe600"))],
             actors=[dict(c='henry', x=260, pose='cheer', face='grin'), dict(c='yahel', x=800, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("ding", 3.0, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name. Your tree is already planted.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='yahel', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
