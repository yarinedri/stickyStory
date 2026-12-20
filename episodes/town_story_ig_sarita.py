# Sticky Town Stories (Instagram town) - resident Sarita (closed twist story, ~40s, regular 2D stickman)
# Kind twist: a light blinks in Sarita's window every night and the town thinks it is a secret code. It is a code: a good
# night message to a kid across the street who is afraid of the dark... and the whole street starts answering.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
SAR = {'acc': {'hair': '#2a1a12'}}

STORY = dict(
    slug="town_ig_sarita", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'sar': 'af_heart', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'sar': SAR, 'may': {'acc': {'hair': '#c0392b'}}},
    beats=[
        dict(say=[('henry', "There it is again! Three blinks!")], title="THREE BLINKS?!",
             bg="living_night", props=[("window_night", 760, 800, 1.0)],
             actors=[dict(c='henry', x=420, pose='point', face='shock', s=1.2, pop=1)],
             sfx=[("ding", 0.1, 0.6)], tension=1),
        dict(say="This is Sarita. Every night at nine, the lamp in Sarita's window blinks three times.",
             title="MEET SARITA", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='sar', x=540, pose='wave', face='smirk', s=1.2)], tension=1),
        dict(say=[('henry', "It's a secret code. Sarita is a spy!")], title="A SPY?!",
             bg="street_day", actors=[dict(c='henry', x=300, pose='point', face='shock'), dict(c='sar', x=760, pose='shrug', face='smirk', dir=-1)],
             sfx=[("boing", 0.4, 0.5)], tension=1),
        dict(say="So at nine o'clock, Henry hid in the dark and watched. One blink. Two blinks. Three.",
             title="9 O'CLOCK", bg="living_night", props=[("lamp_glow", 540, 1000, 0.8)],
             actors=[dict(c='henry', x=540, pose='think', face='worried', s=1.1)],
             sfx=[("heartbeat", 0.5, 0.7), ("pop", 3.6, 0.5)], tension=2),
        dict(say="And then, from the dark house across the street... something blinked back.",
             title="SOMETHING BLINKED BACK", bg="hall_dark", props=[("door", 540, 1540, 1.1)],
             actors=[dict(c='henry', x=540, pose='scared', face='shock', s=1.15)],
             sfx=[("boom", 2.6, 0.7), ("heartbeat", 1.0, 0.7)], flash=True, tension=2),
        dict(say="It was little May, with a tiny flashlight. May was afraid of the dark.",
             title="IT WAS LITTLE MAY", bg="bedroom_night",
             actors=[dict(c='may', x=540, pose='wave', face='happy', s=0.9)],
             sfx=[("ding", 0.4, 0.5)], tension=1),
        dict(say=[('may', "Three blinks means: I'm here. Good night.")], title="I'M HERE. GOOD NIGHT.",
             bg="bedroom_night", actors=[dict(c='may', x=540, pose='cheer', face='grin', s=0.9)], tension=0),
        dict(say="Sarita had never missed a single night. So the next evening, at nine, Henry tried it too.",
             title="NEVER MISSED ONE", bg="living_night", props=[("lamp_glow", 540, 1000, 0.8)],
             actors=[dict(c='henry', x=360, pose='cheer', face='happy'), dict(c='sar', x=740, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("pop", 3.0, 0.5)], tension=0),
        dict(say="Then the next house. And the next. Until the whole street was blinking good night.",
             title="THE WHOLE STREET", bg="party", bgk=dict(banner="GOOD NIGHT MAY"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='sar', x=300, pose='cheer', face='grin'), dict(c='may', x=760, pose='cry_happy', face='happy', dir=-1, s=0.8)],
             sfx=[("pop", 0.5, 0.5), ("pop", 1.3, 0.5), ("ding", 2.4, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='sar', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
