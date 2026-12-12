# Sticky Town Stories (YouTube town) - resident Amjdscotor, "Amjad" (closed twist story, ~40s, regular 2D stickman)
# Wrote in a comment "my name is Amjad scooter". Kind twist: the missing scooter was borrowed by the town for a surprise.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
AMJAD = {'acc': {'hair': '#2b1d14'}}
MAY = {'acc': {'hair': '#f1c40f'}}

STORY = dict(
    slug="town_amjad", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'amjad': 'am_puck', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'amjad': AMJAD, 'may': MAY},
    beats=[
        dict(say=[('amjad', "Wait... who took my scooter?!")], title="WHO TOOK IT?!",
             bg="street_day", actors=[dict(c='amjad', x=540, pose='freeze', face='shock', s=1.2, pop=1)],
             sfx=[("boom", 0.2, 0.5)], tension=2),
        dict(say="Amjad has the only scooter in Sticky Town. And everybody loves it.",
             title="MEET AMJAD", bg="rays", bgk=dict(col="#10202a", col2="#1c3646"),
             actors=[dict(c='amjad', x=540, pose='point', face='happy', s=1.2)], tension=1),
        dict(say="Late for school? Amjad gives you a ride. Heavy bags? Amjad gives you a ride.",
             bg="street_day", actors=[dict(c='amjad', x=320, pose='wave', face='grin'), dict(c='may', x=760, pose='cheer', face='happy', dir=-1)],
             sfx=[("whoosh", 0.3, 0.6)], tension=1),
        dict(say="But this morning, the scooter was gone. Only one wheel mark was left on the road.",
             title="GONE!", bg="street_day", actors=[dict(c='amjad', x=540, pose='think', face='worried', s=1.1)], tension=2),
        dict(say="Amjad asked Henry. Henry looked at the sky, and whistled.",
             bg="hall_out", props=[("door", 760, 1380, 1.0)],
             actors=[dict(c='henry', x=320, pose='shrug', face='smirk')],
             sfx=[("knock", 0.2, 0.6)], tension=1),
        dict(say=[('may', "Scooter? What scooter? I have never seen a scooter!")], title="SUSPICIOUS...",
             bg="street_day", actors=[dict(c='may', x=300, pose='shrug', face='worried'), dict(c='amjad', x=760, pose='freeze', face='neutral', dir=-1)],
             sfx=[("boing", 0.4, 0.6)], tension=2),
        dict(say="That night, a light was on in the old garage. Amjad slowly opened the door...",
             bg="living_night", dark_overlay=0.35,
             actors=[dict(c='amjad', x=540, pose='freeze', face='worried', s=1.1)],
             sfx=[("creak", 0.4, 0.6), ("heartbeat", 1.2, 0.6)], tension=2),
        dict(say="Surprise! The whole town was there. New paint, new lights, and a second seat for friends!",
             title="SURPRISE!", bg="party", bgk=dict(banner="THANK YOU"),
             props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='henry', x=240, pose='cheer', face='happy'), dict(c='amjad', x=540, pose='freeze', face='shock'), dict(c='may', x=840, pose='cheer', face='grin', dir=-1)],
             sfx=[("riser", 0.0, 0.4), ("boom", 0.3, 0.6), ("ding", 1.6, 0.6)], flash=True, tension=0),
        dict(say=[('henry', "You gave all of us a ride. So we fixed yours."), ('amjad', "Okay... who's first?")],
             bg="party", bgk=dict(banner="AMJAD ROCKS"), props=[("sign", 540, 860, 0.8, dict(txt="AMJAD'S FREE RIDES", col="#ffd23f"))],
             actors=[dict(c='henry', x=300, pose='wave', face='happy'), dict(c='amjad', x=780, pose='cheer', face='grin', dir=-1)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='amjad', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
