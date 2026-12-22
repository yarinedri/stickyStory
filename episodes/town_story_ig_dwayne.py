# Sticky Town Stories (Instagram town) - resident Dwayne (closed twist story, ~40s, regular 2D stickman)
# Kind twist: Dwayne digs in the yard every night and the town is sure there is treasure down there. There is no treasure:
# Dwayne heard the kids say they never had a pool... so Dwayne was building one, for the whole street.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
DWA = {'acc': {'hair': '#17110d'}}

STORY = dict(
    slug="town_ig_dwayne", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'dwa': 'am_liam', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'dwa': DWA, 'may': {'acc': {'hair': '#c0392b'}}},
    beats=[
        dict(say=[('henry', "Why is there a giant hole in your yard?!")], title="A GIANT HOLE?!",
             bg="street_day", actors=[dict(c='henry', x=540, pose='point', face='shock', s=1.2, pop=1)],
             sfx=[("boom", 0.1, 0.6)], tension=1),
        dict(say="This is Dwayne. Every night, when the whole town is asleep, Dwayne digs.",
             title="MEET DWAYNE", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='dwa', x=540, pose='wave', face='smirk', s=1.2)], tension=1),
        dict(say=[('henry', "What are you looking for?"), ('dwa', "Nothing. Go back to bed.")], title="NOTHING?",
             bg="living_night", actors=[dict(c='henry', x=300, pose='shrug', face='worried'), dict(c='dwa', x=760, pose='shrug', face='smirk', dir=-1)],
             sfx=[("boing", 1.6, 0.5)], tension=1),
        dict(say="Nothing? Nobody digs for nothing. By morning, the whole street was talking about treasure.",
             title="TREASURE!", bg="rays", bgk=dict(col="#2a1016", col2="#451b25"),
             actors=[dict(c='henry', x=540, pose='think', face='smirk', s=1.15)],
             sfx=[("ding", 3.2, 0.6)], tension=1),
        dict(say="So that night, Henry sneaked in to look. The hole was huge. And it was completely empty.",
             title="EMPTY?!", bg="hall_dark",
             actors=[dict(c='henry', x=540, pose='scared', face='shock', s=1.15)],
             sfx=[("heartbeat", 0.5, 0.7), ("boom", 3.4, 0.6)], flash=True, tension=2),
        dict(say=[('henry', "There's no treasure!"), ('dwa', "I never said there was.")], title="NO TREASURE",
             bg="living_night", actors=[dict(c='henry', x=300, pose='shrug', face='shock'), dict(c='dwa', x=760, pose='stand', face='happy', dir=-1)],
             tension=1),
        dict(say="Weeks ago, Dwayne heard little May say one thing.", title="ONE LITTLE WISH", bg="street_day", dark_overlay=0.25,
             actors=[dict(c='dwa', x=540, pose='think', face='happy', s=1.15)], tension=0),
        dict(say=[('may', "I wish our street had a pool.")], title="A POOL",
             bg="bedroom_night", actors=[dict(c='may', x=540, pose='sad', face='worried', s=0.9)],
             sfx=[("ding", 0.3, 0.5)], tension=0),
        dict(say="The next night, Dwayne came out to dig. And the whole street was already there. With shovels.",
             title="WITH SHOVELS", bg="party", bgk=dict(banner="EVERYBODY'S POOL"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='dwa', x=300, pose='cry_happy', face='happy'), dict(c='may', x=760, pose='cheer', face='grin', dir=-1, s=0.8)],
             sfx=[("pop", 0.5, 0.5), ("ding", 3.4, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='dwa', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
