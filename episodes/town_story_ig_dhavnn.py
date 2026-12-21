# Sticky Town Stories (Instagram town) - resident Dhavnn (closed twist story, ~40s, regular 2D stickman)
# Kind twist: a phone rings in Dhavnn's house at exactly eight every evening and Dhavnn always says "wrong number"... after an
# hour of talking. The caller is a lonely grandpa who misdialed once, and Dhavnn never had the heart to stop picking up.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
DHA = {'acc': {'hair': '#17110d'}}

STORY = dict(
    slug="town_ig_dhavnn", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'dha': 'am_liam', 'gra': 'bm_lewis'},
    chars={'henry': HENRY, 'dha': DHA, 'gra': {'acc': {'hair': '#d8d8d8', 'hold': 'cane'}}},
    beats=[
        dict(say=[('dha', "Shh! It's eight o'clock. It's going to ring.")], title="IT'S GOING TO RING",
             bg="living_night", props=[("clock", 800, 760, 1.0, dict(txt="8:00"))],
             actors=[dict(c='dha', x=480, pose='freeze', face='shock', s=1.2, pop=1)],
             sfx=[("heartbeat", 0.2, 0.6)], tension=2),
        dict(say="This is Dhavan. Every night at eight, Dhavan's phone rings. Exactly at eight.",
             title="MEET DHAVNN", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='dha', x=540, pose='phone', face='smirk', s=1.2)], tension=1),
        dict(say=[('henry', "Who was that?"), ('dha', "Oh. Wrong number.")], title="WRONG NUMBER?",
             bg="street_day", actors=[dict(c='henry', x=300, pose='shrug', face='neutral'), dict(c='dha', x=760, pose='shrug', face='smirk', dir=-1)],
             sfx=[("boing", 1.2, 0.5)], tension=1),
        dict(say="The same wrong number. Every night. For one whole hour.",
             title="FOR ONE HOUR?!", bg="rays", bgk=dict(col="#2a1016", col2="#451b25"),
             actors=[dict(c='henry', x=540, pose='think', face='worried', s=1.15)],
             sfx=[("boom", 1.6, 0.5)], tension=2),
        dict(say="So one night, Henry listened at the door.",
             title="HENRY LISTENED", bg="hall_dark", props=[("door", 760, 1540, 1.1)],
             actors=[dict(c='henry', x=430, pose='freeze', face='worried', s=1.15)],
             sfx=[("heartbeat", 0.4, 0.7)], tension=2),
        dict(say=[('gra', "Hello? Is this my grandson?"), ('dha', "No, sir. Wrong number. But how was your day?")], title="HOW WAS YOUR DAY?",
             bg="living_night", actors=[dict(c='dha', x=540, pose='phone', face='happy', s=1.15)],
             sfx=[("ding", 0.1, 0.5)], tension=0),
        dict(say="An old man called the wrong house, one time. He sounded lonely. So Dhavan kept picking up.",
             title="HE SOUNDED LONELY", bg="rays", bgk=dict(col="#1a1030", col2="#2c1c48"),
             actors=[dict(c='gra', x=540, pose='stand', face='happy', s=1.15)], tension=0),
        dict(say="Then one night, eight o'clock came. And the phone did not ring.",
             title="NO CALL TONIGHT", bg="living_night", props=[("clock", 800, 760, 1.0, dict(txt="8:00"))],
             actors=[dict(c='dha', x=480, pose='sad', face='worried', s=1.15)],
             sfx=[("heartbeat", 1.2, 0.7)], tension=2),
        dict(say=[('n', "Somebody knocked instead."), ('gra', "Right number this time?")], title="THE RIGHT NUMBER",
             bg="party", bgk=dict(banner="WELCOME GRANDPA"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='gra', x=300, pose='wave', face='grin'), dict(c='dha', x=760, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("knock", 0.1, 0.8), ("ding", 1.8, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='dha', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
