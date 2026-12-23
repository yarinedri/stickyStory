# Sticky Town Stories (YouTube town) - resident ladyskyify, "Marc" (closed twist story, ~40s, regular 2D stickman)
# Kind twist: Marc carries a giant ring of keys to every house in town and people get suspicious. Every neighbor once got locked
# out and Marc sat with them, so they each left Marc a spare. The night Marc gets locked out, the whole street has a key to Marc's.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
MAR = {'acc': {'hair': '#2b2b33'}}

STORY = dict(
    slug="town_ladyskyify", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'mar': 'am_liam', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'mar': MAR, 'may': {'acc': {'hair': '#c0392b'}}},
    beats=[
        dict(say=[('henry', "Why do you have a key to my house?!")], title="MY KEY?!",
             bg="street_day", actors=[dict(c='henry', x=540, pose='point', face='shock', s=1.2, pop=1)],
             sfx=[("boom", 0.1, 0.6)], tension=1),
        dict(say="This is Marc. Marc carries one giant ring of keys. And not one of them is for Marc's own door.",
             title="MEET MARC", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='mar', x=540, pose='wave', face='smirk', s=1.2)], sfx=[("ding", 2.0, 0.4)], tension=1),
        dict(say=[('may', "Marc has my key too!"), ('henry', "Marc has everybody's key!")], title="EVERYBODY'S KEY",
             bg="street_day", actors=[dict(c='may', x=300, pose='point', face='shock', s=0.85), dict(c='henry', x=760, pose='shock', face='shock', dir=-1)],
             sfx=[("boing", 0.2, 0.5)], tension=1),
        dict(say="So that night, Henry followed Marc through the dark. And Marc stopped... at a door that was not Marc's.",
             title="WRONG DOOR", bg="hall_dark", props=[("door", 760, 1540, 1.0)],
             actors=[dict(c='mar', x=420, pose='stand', face='neutral', s=1.15)],
             sfx=[("heartbeat", 0.8, 0.7), ("boom", 3.6, 0.5)], tension=2),
        dict(say=[('henry', "Caught you!"), ('mar', "Shh. May is locked out again.")], title="LOCKED OUT?",
             bg="hall_dark", actors=[dict(c='henry', x=300, pose='point', face='angry'), dict(c='mar', x=760, pose='shrug', face='happy', dir=-1)],
             sfx=[("door", 1.8, 0.6)], flash=True, tension=1),
        dict(say="Everybody in this town got locked out once. And every time, Marc sat outside with them until help came.",
             title="EVERY TIME", bg="rays", bgk=dict(col="#1a1030", col2="#2c1c48"),
             actors=[dict(c='mar', x=540, pose='think', face='happy', s=1.15)], tension=0),
        dict(say="So one by one, they all gave Marc a spare key. Just in case.",
             title="JUST IN CASE", bg="street_day", actors=[dict(c='may', x=300, pose='give', face='happy', s=0.85), dict(c='mar', x=760, pose='hold', face='happy', dir=-1)],
             sfx=[("ding", 0.6, 0.5)], tension=0),
        dict(say=[('n', "Then Marc got home, and reached for the door."), ('mar', "Oh no. I forgot my own key.")], title="OH NO",
             bg="hall_out", props=[("door", 760, 1540, 1.0)], actors=[dict(c='mar', x=420, pose='facepalm', face='worried', s=1.15)],
             sfx=[("knock", 1.6, 0.7)], tension=1),
        dict(say=[('n', "And behind Marc, the whole street held up a key."), ('henry', "We made copies!")], title="WE MADE COPIES",
             bg="party", bgk=dict(banner="WELCOME HOME MARC"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='mar', x=300, pose='cry_happy', face='happy'), dict(c='henry', x=760, pose='cheer', face='grin', dir=-1)],
             sfx=[("pop", 0.5, 0.5), ("ding", 2.4, 0.6)], tension=0),
        dict(say="Subscribe to Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='mar', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
