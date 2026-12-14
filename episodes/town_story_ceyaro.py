# Sticky Town Stories (YouTube town) - resident ceyarovandijck2161, "Ceyaro" (closed twist story, ~40s, regular 2D stickman)
# Wrote in a comment "Me pls day 100 of asking". Kind twist: every time Ceyaro asked, Henry laid one more brick.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
CEYARO = {'acc': {'hair': '#2b2b2b'}}
MAY = {'acc': {'hair': '#f1c40f'}}

STORY = dict(
    slug="town_ceyaro", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'ceyaro': 'am_liam', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'ceyaro': CEYARO, 'may': MAY},
    beats=[
        dict(say=[('ceyaro', "Day one hundred of asking. Can I have a house?")], title="DAY 100 OF ASKING",
             bg="street_day", actors=[dict(c='ceyaro', x=540, pose='wave', face='worried', s=1.2, pop=1)],
             sfx=[("pop", 0.2, 0.6)], tension=1),
        dict(say="This is Ceyaro. One hundred days, the same question.",
             title="MEET CEYARO", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='ceyaro', x=540, pose='shrug', face='smirk', s=1.2)], tension=1),
        dict(say="And every single day, Henry gave the same strange answer.",
             bg="street_day", actors=[dict(c='ceyaro', x=300, pose='wave', face='happy'), dict(c='henry', x=780, pose='think', face='neutral', dir=-1)], tension=1),
        dict(say=[('henry', "Hmm. Ask me again tomorrow!")], title="TOMORROW?!",
             bg="street_day", actors=[dict(c='henry', x=540, pose='point', face='smirk', s=1.2)],
             sfx=[("boing", 0.4, 0.6)], tension=1),
        dict(say="Then Henry ran away, with something heavy under one arm. Every time!",
             title="WHAT IS HE HIDING?", bg="hall_out", dark_overlay=0.3,
             actors=[dict(c='henry', x=540, pose='run', face='worried', acc={'hold': 'briefcase'})],
             sfx=[("whoosh", 0.3, 0.6), ("heartbeat", 1.6, 0.6)], tension=2),
        dict(say="So on day one hundred, Ceyaro followed him. Around the corner. Past the park. And then...",
             title="FOLLOW HIM...", bg="street_day", dark_overlay=0.35,
             actors=[dict(c='ceyaro', x=540, pose='walk', face='worried', s=1.1)],
             sfx=[("riser", 0.6, 0.6)], tension=2),
        dict(say="A house. With one brick missing.", title="ONE BRICK MISSING",
             bg="hall_out", props=[("door", 760, 1380, 1.0)],
             actors=[dict(c='ceyaro', x=320, pose='freeze', face='shock')],
             sfx=[("boom", 0.2, 0.6)], flash=True, tension=2),
        dict(say=[('henry', "Every time you asked, I added one brick. This is number one hundred.")], title="100 DAYS = 100 BRICKS",
             bg="hall_out", props=[("door", 900, 1380, 1.0)],
             actors=[dict(c='henry', x=300, pose='give', face='happy'), dict(c='ceyaro', x=650, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("ding", 1.8, 0.6)], tension=0),
        dict(say="Ceyaro put in the last brick. And the whole town cheered.",
             title="WELCOME HOME!", bg="party", bgk=dict(banner="WELCOME HOME"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='may', x=240, pose='cheer', face='happy'), dict(c='ceyaro', x=540, pose='cheer', face='grin'), dict(c='henry', x=840, pose='cheer', face='grin', dir=-1)],
             sfx=[("ding", 0.4, 0.6)], tension=0),
        dict(say=[('ceyaro', "Day one of asking. Can I have a pool?")], title="DAY 1 OF ASKING...",
             bg="party", bgk=dict(banner="WELCOME HOME"),
             actors=[dict(c='ceyaro', x=300, pose='wave', face='grin'), dict(c='henry', x=780, pose='facepalm', face='neutral', dir=-1)],
             sfx=[("boing", 0.8, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='ceyaro', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
