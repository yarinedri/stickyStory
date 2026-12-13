# Sticky Town Stories (YouTube town) - resident alhanofalgasim, "Al Hanof" (closed twist story, ~40s, regular 2D stickman)
# Wrote in a comment "Me please". Kind twist: "me please" was always for the jobs nobody wanted - so the town says it back.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
HANOF = {'acc': {'hair': '#4a2c17'}}
MAY = {'acc': {'hair': '#f1c40f'}}

STORY = dict(
    slug="town_alhanofalgasim", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'hanof': 'af_heart', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'hanof': HANOF, 'may': MAY},
    beats=[
        dict(say=[('hanof', "Me, please! Me, please! Me, please!")], title="ME, PLEASE!",
             bg="street_day", actors=[dict(c='hanof', x=540, pose='cheer', face='grin', s=1.2, pop=1)],
             sfx=[("boing", 0.2, 0.6)], tension=1),
        dict(say="In Sticky Town, Al Hanof says two words more than anyone else. Me, please.",
             title="MEET AL HANOF", bg="rays", bgk=dict(col="#2a1638", col2="#3f2254"),
             actors=[dict(c='hanof', x=540, pose='wave', face='happy', s=1.2)], tension=1),
        dict(say=[('henry', "Who wants to paint the fence in the rain?"), ('hanof', "Me, please!")],
             bg="street_day", actors=[dict(c='henry', x=300, pose='shrug', face='worried'), dict(c='hanof', x=760, pose='cheer', face='grin', dir=-1)], tension=1),
        dict(say=[('may', "Who wants to find my cat? At midnight?"), ('hanof', "Me, please!")],
             bg="street_day", dark_overlay=0.45, actors=[dict(c='may', x=300, pose='shrug', face='sad'), dict(c='hanof', x=760, pose='cheer', face='grin', dir=-1)], tension=1),
        dict(say="Then one morning, Henry asked a question. And for the first time... nobody heard those two words.",
             title="SILENCE...", bg="street_day", actors=[dict(c='henry', x=540, pose='think', face='worried', s=1.1)],
             sfx=[("heartbeat", 1.6, 0.6)], tension=2),
        dict(say="Henry ran to the house, and knocked on the door.",
             title="WHERE IS AL HANOF?", bg="hall_out", props=[("door", 760, 1380, 1.0)],
             actors=[dict(c='henry', x=320, pose='run', face='worried')],
             sfx=[("knock", 1.0, 0.8)], tension=2),
        dict(say=[('hanof', "Sorry, Henry. Today... I'm too tired to help.")],
             bg="living", actors=[dict(c='hanof', x=540, pose='sit', face='sleepy', s=1.1)], tension=1),
        dict(say=[('henry', "Who wants to help Al Hanof today?")], title="WHO WANTS TO HELP?",
             bg="street_day", actors=[dict(c='henry', x=540, pose='point', face='neutral', s=1.2)],
             sfx=[("riser", 0.0, 0.5)], tension=2),
        dict(say="And every single door in town opened. Me, please! Me, please! Me, please!",
             title="ME, PLEASE!", bg="party", bgk=dict(banner="ME, PLEASE!"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='may', x=240, pose='cheer', face='happy'), dict(c='hanof', x=540, pose='freeze', face='shock'), dict(c='henry', x=840, pose='cheer', face='grin', dir=-1)],
             sfx=[("boom", 0.2, 0.5), ("ding", 1.6, 0.6)], flash=True, tension=0),
        dict(say=[('henry', "You never let us do the hard things alone. Now it's our turn.")], title="NOW IT'S OUR TURN",
             bg="party", bgk=dict(banner="THANK YOU"),
             actors=[dict(c='henry', x=300, pose='point', face='happy'), dict(c='hanof', x=780, pose='cry_happy', face='happy', dir=-1)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='hanof', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
