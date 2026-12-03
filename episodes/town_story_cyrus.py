# Sticky Town Stories #4 - YouTube resident CyrusSo-i5m (closed twist story, ~40s, regular 2D stickman)
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
CYRUS = {'acc': {'hair': '#2f7cf6'}}
PARK = [("plant", x, 1540, 1.1) for x in (150, 345, 735, 930)]

STORY = dict(
    slug="town_cyrus", mood="comedy", tag="STICKY TOWN", speed=1.12,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'cyrus': 'am_liam'},
    pron={'CyrusSo-i5m': 'Cyrus So'},
    chars={'henry': HENRY, 'cyrus': CYRUS},
    beats=[
        dict(say="Someone in Sticky Town is stealing water. Every single night.", title="THE WATER THIEF",
             bg="hall_out", dark_overlay=0.35, props=[("shadowman", 620, 1540, 1.0)],
             sfx=[("boom", 0.1, 0.6)], tension=1),
        dict(say=[('henry', "My bucket is empty. Again!")], bg="living",
             actors=[dict(c='henry', x=540, pose='facepalm', face='grumpy', s=1.2)], tension=1),
        dict(say="Only one neighbor had wet shoes. Cyrus So.", title="MEET CYRUS",
             bg="rays", bgk=dict(col="#0f1e3a", col2="#17305a"),
             actors=[dict(c='cyrus', x=540, pose='wave', face='grin', s=1.2, pop=1)], sfx=[("boing", 0.2, 0.6)], tension=0),
        dict(say="So at midnight, Henry followed the footprints. Into the dark.", title="FOLLOW THE FOOTPRINTS",
             bg="hall_out", dark_overlay=0.45, actors=[dict(c='henry', x=400, pose='walk', face='worried')],
             sfx=[("creak", 1.4, 0.6)], tension=2),
        dict(say="And there was Cyrus. Surrounded by tiny green plants.", title="WHAT IS THAT?!",
             bg="street_day", dark_overlay=0.3, props=PARK,
             actors=[dict(c='henry', x=240, pose='shock', face='shock'), dict(c='cyrus', x=820, pose='hold', face='shock', dir=-1)],
             sfx=[("whoosh", 0.0, 0.6)], flash=True, shake=6, tension=2),
        dict(say=[('henry', "You stole my water for plants?"), ('cyrus', "They're not plants. They're trees. They're just new here.")],
             bg="street_day", props=PARK,
             actors=[dict(c='henry', x=300, pose='angry', face='grumpy'), dict(c='cyrus', x=780, pose='shrug', face='smirk', dir=-1)], tension=1),
        dict(say="Cyrus had planted one tree for every neighbor in town.", title="ONE TREE PER NEIGHBOR",
             bg="street_day", props=PARK + [("sign", 540, 820, 0.8, dict(txt="THE PARK", col="#3fdf7b"))],
             actors=[dict(c='cyrus', x=540, pose='point', face='happy')],
             sfx=[("ding", 0.4, 0.5)], tension=0, drop=True),
        dict(say=[('henry', "And where is your tree?"), ('cyrus', "I ran out of seeds. So I gave mine to the next neighbor.")],
             bg="street_day", props=PARK,
             actors=[dict(c='henry', x=300, pose='think', face='neutral'), dict(c='cyrus', x=780, pose='shrug', face='happy', dir=-1)], tension=0),
        dict(say="The next night, Henry's bucket was empty again. But this time, Henry poured it. On a brand new tree, named Cyrus.",
             title="A TREE NAMED CYRUS", bg="street_day", dark_overlay=0.2,
             props=[("lamp_glow", 540, 1350, 0.9), ("plant", 540, 1540, 1.8), ("sign", 540, 900, 0.8, dict(txt="CYRUS", col="#ffe600"))],
             actors=[dict(c='henry', x=240, pose='give', face='happy'), dict(c='cyrus', x=840, pose='cheer', face='grin', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("ding", 4.0, 0.6)], tension=1),
        dict(say="Follow Sticky Town and comment your name. Your tree is already planted.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='cyrus', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
