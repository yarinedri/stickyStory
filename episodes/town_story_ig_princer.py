# Sticky Town Stories (Instagram town) - resident Princer (closed twist story, ~40s, regular 2D stickman)
# Kind twist: a golden crown appears at Princer's door, and the town decides Princer is secret royalty. The truth is better:
# the school kids made it, because Princer fixes the broken swing for them every morning.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
PRI = {'acc': {'hair': '#3a2416'}}

STORY = dict(
    slug="town_ig_princer", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'pri': 'am_liam'},
    chars={'henry': HENRY, 'pri': PRI},
    beats=[
        dict(say=[('pri', "Who left a golden crown at my door?!")], title="A CROWN?!",
             bg="hall_out", props=[("door", 760, 1540, 1.0)],
             actors=[dict(c='pri', x=420, pose='freeze', face='shock', s=1.2, pop=1)],
             sfx=[("ding", 0.1, 0.7)], tension=1),
        dict(say="This is Princer. A completely normal neighbor in Sticky Town. Or so we thought.",
             title="MEET PRINCER", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='pri', x=540, pose='wave', face='smirk', s=1.2)], tension=1),
        dict(say=[('henry', "A crown? And your name is Princer? You're a secret prince!")], title="SECRET ROYALTY?!",
             bg="street_day", actors=[dict(c='henry', x=300, pose='point', face='shock'), dict(c='pri', x=760, pose='facepalm', face='worried', dir=-1)],
             sfx=[("boing", 0.4, 0.5)], tension=1),
        dict(say="By lunch, the whole town was bowing. Somebody even rolled out a red carpet.",
             title="YOUR MAJESTY", bg="street_day",
             actors=[dict(c='pri', x=540, pose='shrug', face='worried', s=1.15)],
             sfx=[("pop", 0.6, 0.5)], tension=1),
        dict(say="But Princer wanted the truth. So that night, Princer put the crown back outside... and hid.",
             title="WHO IS IT?", bg="living_night", props=[("lamp_glow", 540, 1350, 0.6)],
             actors=[dict(c='pri', x=540, pose='think', face='worried', s=1.1)],
             sfx=[("heartbeat", 0.5, 0.7)], tension=2),
        dict(say="Footsteps. Small ones. A lot of them.", title="FOOTSTEPS...",
             bg="hall_dark", props=[("door", 540, 1540, 1.1)],
             actors=[dict(c='pri', x=540, pose='scared', face='shock', s=1.15)],
             sfx=[("knock", 0.2, 0.6), ("heartbeat", 1.0, 0.7)], flash=True, tension=2),
        dict(say="It was the kids from the school. And the crown... was only painted cardboard.",
             title="JUST CARDBOARD", bg="rays", bgk=dict(col="#1a1030", col2="#2c1c48"),
             actors=[dict(c='pri', x=540, pose='hold', face='happy', s=1.15)],
             sfx=[("ding", 1.4, 0.6)], tension=1),
        dict(say="Every morning, before anyone wakes up, Princer fixes their broken swing. They saw it. Every single time.",
             title="THEY SAW IT", bg="street_day", dark_overlay=0.25,
             actors=[dict(c='pri', x=540, pose='cry_happy', face='happy', s=1.15)],
             tension=0),
        dict(say=[('henry', "So you're not a prince?"), ('pri', "No. This is much better.")], title="MUCH BETTER",
             bg="party", bgk=dict(banner="THANK YOU PRINCER"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='henry', x=300, pose='shrug', face='grin'), dict(c='pri', x=760, pose='cheer', face='grin', dir=-1)],
             sfx=[("ding", 0.3, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='pri', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
