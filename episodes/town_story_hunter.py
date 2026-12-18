# Sticky Town Stories (YouTube town) - resident HunterMoore-c4t, "Hunter" (closed twist story, ~40s, regular 2D stickman)
# Kind twist: Hunter hunts a "monster" that steals one sock from every house each night... the thief is a street dog
# building a warm bed for her puppies. Hunter gives up the last pair too.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
HUNTER = {'acc': {'hair': '#6b4423'}}

STORY = dict(
    slug="town_hunter", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'hunter': 'am_liam'},
    chars={'henry': HENRY, 'hunter': HUNTER},
    beats=[
        dict(say=[('hunter', "Somebody stole my sock. Just one!")], title="ONE SOCK?!",
             bg="hall_out", props=[("door", 760, 1540, 1.0)],
             actors=[dict(c='hunter', x=420, pose='freeze', face='shock', s=1.2, pop=1)],
             sfx=[("boing", 0.2, 0.6)], tension=1),
        dict(say="This is Hunter. And in Sticky Town, every night, one sock disappears from another house.",
             title="MEET HUNTER", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='hunter', x=540, pose='wave', face='smirk', s=1.2)], tension=1),
        dict(say=[('henry', "It's a sock monster. You're called Hunter. So... go hunt it!")], title="GO HUNT IT!",
             bg="street_day", actors=[dict(c='henry', x=300, pose='point', face='grin'), dict(c='hunter', x=760, pose='shrug', face='worried', dir=-1)],
             sfx=[("pop", 0.4, 0.5)], tension=1),
        dict(say="That night, Hunter left one sock outside as bait... and waited in the dark.",
             title="THE TRAP", bg="living_night", props=[("lamp_glow", 540, 1350, 0.9)],
             actors=[dict(c='hunter', x=540, pose='think', face='worried', s=1.1)],
             sfx=[("heartbeat", 0.5, 0.6)], tension=2),
        dict(say="Scratch. Scratch. Something grabbed the sock... and ran!",
             title="IT'S HERE!", bg="hall_dark", props=[("door", 540, 1540, 1.1)],
             actors=[dict(c='hunter', x=540, pose='scared', face='shock', s=1.15)],
             sfx=[("scratch", 0.1, 0.7), ("boom", 1.6, 0.6)], flash=True, tension=2),
        dict(say="Hunter followed the trail of socks, all the way behind the old bakery.",
             title="FOLLOW THE SOCKS", bg="street_day", dark_overlay=0.45,
             actors=[dict(c='hunter', x=540, pose='walk', face='worried')],
             sfx=[("whoosh", 0.3, 0.5), ("heartbeat", 1.2, 0.6)], tension=2),
        dict(say="And there was the monster. A little street dog... with five tiny puppies, sleeping in a bed made of socks.",
             title="THE MONSTER", bg="rays", bgk=dict(col="#1a1030", col2="#2c1c48"),
             actors=[dict(c='hunter', x=540, pose='cry_happy', face='happy', s=1.1)],
             sfx=[("ding", 1.4, 0.6)], tension=1),
        dict(say="Hunter didn't catch anyone. Hunter took off both socks, and put them on the pile.",
             title="TAKE MINE TOO", bg="street_day", dark_overlay=0.3,
             actors=[dict(c='hunter', x=540, pose='hold', face='happy', s=1.15)],
             sfx=[("pop", 1.6, 0.5)], tension=0),
        dict(say=[('henry', "Did you catch the monster?"), ('hunter', "Yes. And we're keeping all six.")], title="ALL SIX!",
             bg="party", bgk=dict(banner="WELCOME PUPPIES"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='henry', x=300, pose='cheer', face='grin'), dict(c='hunter', x=760, pose='cheer', face='grin', dir=-1)],
             sfx=[("ding", 0.3, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='hunter', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
