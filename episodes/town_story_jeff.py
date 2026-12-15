# Sticky Town Stories (YouTube town) - resident jeffofficial2810, "Jeff" (closed twist story, ~40s, regular 2D stickman)
# Wrote in a comment "My house pls". Kind twist: his house had no number, so every lost letter in town came to him,
# and he walked each one to the right door. Then one letter came with HIS name on it: the town's thank-you.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
JEFF = {'acc': {'hair': '#6b3e1f'}}
MAY = {'acc': {'hair': '#f1c40f'}}

STORY = dict(
    slug="town_jeff", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'jeff': 'am_liam', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'jeff': JEFF, 'may': MAY},
    beats=[
        dict(say=[('jeff', "Another letter? That's not even mine!")], title="NOT MY LETTER",
             bg="hall_out", props=[("door", 540, 1540, 1.1), ("sign", 540, 760, 1.0, dict(txt="#???", col="#ffe600"))],
             actors=[dict(c='jeff', x=540, pose='shrug', face='worried', s=1.2, pop=1)],
             sfx=[("knock", 0.1, 0.6), ("pop", 0.5, 0.5)], tension=1),
        dict(say="This is Jeff. His new house had one tiny problem. No house number.",
             title="MEET JEFF", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='jeff', x=540, pose='shrug', face='smirk', s=1.2)], tension=1),
        dict(say="So every lost letter in Sticky Town ended up at his door. Ten a day. Then twenty.",
             title="20 LETTERS A DAY", bg="hall_out", props=[("door", 760, 1540, 1.0)],
             actors=[dict(c='jeff', x=380, pose='hold', face='shock')],
             sfx=[("knock", 0.3, 0.5), ("knock", 1.2, 0.5), ("knock", 1.8, 0.5)], tension=1),
        dict(say="Jeff could have thrown them away. Instead, he put on his shoes.",
             title="WHAT WOULD YOU DO?", bg="street_day",
             actors=[dict(c='jeff', x=540, pose='think', face='neutral', s=1.1)], tension=2),
        dict(say="Every evening he walked each letter to the right door. Even in the rain.",
             title="EVERY. SINGLE. ONE.", bg="street_day", dark_overlay=0.3,
             actors=[dict(c='jeff', x=540, pose='walk', face='happy')],
             sfx=[("whoosh", 0.3, 0.5)], tension=2),
        dict(say="Then one night, a letter came that nobody had to carry. It said: Jeff.",
             title="A LETTER FOR JEFF", bg="hall_out", dark_overlay=0.35, props=[("door", 760, 1540, 1.0)],
             actors=[dict(c='jeff', x=380, pose='freeze', face='shock')],
             sfx=[("heartbeat", 0.4, 0.6), ("boom", 2.2, 0.5)], flash=True, tension=2),
        dict(say=[('may', "Open it, Jeff!")], title="OPEN IT!",
             bg="street_day", actors=[dict(c='may', x=540, pose='point', face='grin', s=1.1)],
             sfx=[("riser", 0.2, 0.6)], tension=2),
        dict(say=[('henry', "Thank you for carrying our letters. Now everybody knows where you live.")],
             title="THANK YOU, JEFF", bg="hall_out",
             props=[("door", 900, 1540, 1.0), ("sign", 760, 760, 1.0, dict(txt="JEFF'S HOUSE", col="#3fdf7b"))],
             actors=[dict(c='henry', x=300, pose='give', face='happy'), dict(c='jeff', x=620, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("ding", 1.6, 0.6)], tension=0),
        dict(say="The whole town had painted his name over the door. Every neighbor he helped signed it.",
             title="SIGNED BY EVERYONE", bg="party", bgk=dict(banner="THANK YOU JEFF"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='may', x=240, pose='cheer', face='happy'), dict(c='jeff', x=540, pose='cheer', face='grin'), dict(c='henry', x=840, pose='cheer', face='grin', dir=-1)],
             sfx=[("ding", 0.4, 0.6)], tension=0),
        dict(say=[('jeff', "Great. So who gets all the lost letters now?")], title="UH OH...",
             bg="party", bgk=dict(banner="THANK YOU JEFF"),
             actors=[dict(c='jeff', x=300, pose='shrug', face='grin'), dict(c='henry', x=780, pose='facepalm', face='neutral', dir=-1)],
             sfx=[("boing", 0.8, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='jeff', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
