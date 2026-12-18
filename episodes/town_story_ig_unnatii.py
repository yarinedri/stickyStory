# Sticky Town Stories (Instagram town) - resident Unnatii (closed twist story, ~40s, regular 2D stickman)
# Kind twist: Unnatii's new doorbell plays music all night and nobody is ever at the door... every neighbor was
# sneaking over to press it, because the song made them happy. So the town dances together.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
UNN = {'acc': {'hair': '#2b1d14'}}

STORY = dict(
    slug="town_ig_unnatii", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'unn': 'af_sarah'},
    chars={'henry': HENRY, 'unn': UNN},
    beats=[
        dict(say=[('unn', "Who keeps ringing my doorbell?!")], title="DING DONG?!",
             bg="hall_out", props=[("door", 760, 1540, 1.0)],
             actors=[dict(c='unn', x=420, pose='shrug', face='shock', s=1.2, pop=1)],
             sfx=[("ding", 0.1, 0.7), ("ding", 0.6, 0.6)], tension=1),
        dict(say="This is Unnatii. The proud owner of the only musical doorbell in Sticky Town.",
             title="MEET UNNATII", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='unn', x=540, pose='wave', face='smirk', s=1.2)], tension=1),
        dict(say="But every night, it rings. Unnatii opens the door... and nobody is there.",
             title="NOBODY THERE", bg="hall_dark", props=[("door", 540, 1540, 1.1)],
             actors=[dict(c='unn', x=540, pose='freeze', face='worried', s=1.15)],
             sfx=[("ding", 0.6, 0.6), ("heartbeat", 1.8, 0.6)], tension=2),
        dict(say=[('henry', "A ghost! Definitely a ghost.")], title="A GHOST?!",
             bg="street_day", actors=[dict(c='henry', x=300, pose='scared', face='worried'), dict(c='unn', x=760, pose='facepalm', face='neutral', dir=-1)],
             sfx=[("boing", 0.4, 0.5)], tension=1),
        dict(say="So that night, Unnatii sat behind the door. Lights off. One hand on the handle.",
             title="WAITING...", bg="living_night", props=[("lamp_glow", 540, 1350, 0.6)],
             actors=[dict(c='unn', x=540, pose='think', face='worried', s=1.1)],
             sfx=[("heartbeat", 0.4, 0.7)], tension=2),
        dict(say=[('unn', "Got you!")], title="GOT YOU!",
             bg="hall_out", props=[("door", 540, 1540, 1.1)],
             actors=[dict(c='unn', x=540, pose='point', face='shock', s=1.2)],
             sfx=[("ding", 0.0, 0.6), ("boom", 0.4, 0.6)], flash=True, tension=2),
        dict(say="It was Henry. And behind Henry... half the town, standing in a line, in pajamas.",
             title="HENRY?!", bg="street_day", dark_overlay=0.4,
             actors=[dict(c='henry', x=540, pose='freeze', face='shock', s=1.1)],
             sfx=[("boing", 0.5, 0.6)], tension=1),
        dict(say=[('henry', "We can't sleep without your song. It makes everybody happy.")], title="YOUR SONG",
             bg="street_day", dark_overlay=0.3,
             actors=[dict(c='henry', x=300, pose='shrug', face='happy'), dict(c='unn', x=760, pose='cry_happy', face='happy', dir=-1)],
             tension=0),
        dict(say="Now, every evening, Unnatii opens the door, rings the bell once... and the whole street dances.",
             title="EVERYBODY DANCE", bg="party", bgk=dict(banner="UNNATII'S SONG"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='henry', x=300, pose='cheer', face='grin'), dict(c='unn', x=760, pose='cheer', face='grin', dir=-1)],
             sfx=[("ding", 2.0, 0.7)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='unn', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
