# Sticky Town Stories (YouTube town) - resident mumuchen6286, "Jayden" (closed twist story, ~40s, regular 2D stickman)
# Kind twist: Jayden buys one hundred umbrellas on the sunniest day of the year. Everybody laughs... but Jayden had seen
# the crack in the school roof, and kept the school play dry.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
JAY = {'acc': {'hair': '#1d1d1d'}}
JAYU = {'acc': {'hair': '#1d1d1d', 'hold': 'umbrella'}}

STORY = dict(
    slug="town_jayden", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'jay': 'am_liam'},
    chars={'henry': HENRY, 'jay': JAY, 'jayu': JAYU},
    beats=[
        dict(say=[('jay', "One hundred umbrellas, please.")], title="100 UMBRELLAS?!",
             bg="store_in", actors=[dict(c='jay', x=540, pose='point', face='happy', s=1.2, pop=1)],
             sfx=[("ding", 0.1, 0.6)], tension=1),
        dict(say="This is Jayden. And it was the sunniest day of the year in Sticky Town.",
             title="MEET JAYDEN", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='jay', x=540, pose='wave', face='smirk', s=1.2)], tension=1),
        dict(say=[('henry', "Umbrellas? There isn't a single cloud!")], title="NOT ONE CLOUD",
             bg="street_day", actors=[dict(c='henry', x=300, pose='facepalm', face='grin'), dict(c='jay', x=760, pose='shrug', face='neutral', dir=-1)],
             sfx=[("boing", 0.4, 0.5)], tension=1),
        dict(say="Jayden didn't explain. But that night, Henry saw Jayden sneak into the dark school... with all one hundred.",
             title="INTO THE SCHOOL", bg="hall_dark", props=[("door", 540, 1540, 1.1)],
             actors=[dict(c='jay', x=540, pose='walk', face='worried', s=1.1)],
             sfx=[("heartbeat", 0.8, 0.7)], tension=2),
        dict(say="The next evening, the whole town came to the school play. And then... boom. Thunder.",
             title="THUNDER!", bg="party", bgk=dict(banner="SCHOOL PLAY"),
             actors=[dict(c='henry', x=540, pose='scared', face='shock', s=1.15)],
             sfx=[("boom", 3.2, 0.8)], flash=True, tension=2),
        dict(say="The rain poured down. And the old school roof started to leak. Everywhere.",
             title="THE ROOF IS LEAKING", bg="hall_dark",
             actors=[dict(c='henry', x=540, pose='freeze', face='worried', s=1.15)],
             sfx=[("hiss", 0.3, 0.6), ("heartbeat", 1.4, 0.6)], tension=2),
        dict(say=[('jay', "Everybody, look under your chair!")], title="UNDER YOUR CHAIR",
             bg="party", bgk=dict(banner="SCHOOL PLAY"),
             actors=[dict(c='jay', x=540, pose='point', face='grin', s=1.2)],
             sfx=[("pop", 0.6, 0.6)], tension=1),
        dict(say="One hundred chairs. One hundred umbrellas. Jayden saw the crack in the roof first... and didn't want to scare the kids.",
             title="ONE FOR EVERYONE", bg="rays", bgk=dict(col="#1a1030", col2="#2c1c48"),
             actors=[dict(c='jayu', x=540, pose='hold', face='happy', s=1.15)],
             sfx=[("ding", 1.4, 0.6)], tension=0),
        dict(say=[('henry', "Best play ever. And tomorrow, we all fix the roof.")], title="BEST PLAY EVER",
             bg="party", bgk=dict(banner="THANK YOU JAYDEN"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='henry', x=300, pose='cheer', face='grin'), dict(c='jay', x=760, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("ding", 0.3, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='jay', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
