# Sticky Town Stories #5 - YouTube resident janelpaul4149 (closed twist story, ~40s, regular 2D stickman)
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
JANEL = {'acc': {'hair': '#c0392b'}}
STREET = [("lamp_glow", 300, 1380, 0.8), ("lamp_glow", 780, 1380, 0.8)]

STORY = dict(
    slug="town_janel", mood="comedy", tag="STICKY TOWN", speed=1.18,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'janel': 'am_eric'},
    pron={'janelpaul4149': 'Janel Paul'},
    chars={'henry': HENRY, 'janel': JANEL},
    beats=[
        dict(say="Someone in Sticky Town walks around at night. Writing down every house.", title="THE SECRET LIST",
             bg="hall_out", dark_overlay=0.4, props=[("shadowman", 620, 1540, 1.0)],
             sfx=[("creak", 0.2, 0.6)], tension=2),
        dict(say=[('henry', "Who keeps a list of us? That is so creepy!")], bg="bedroom_night",
             props=[("bed", 540, 1540), ("clock", 880, 1350, 0.8, dict(txt="1:00"))],
             actors=[dict(c='henry', x=420, y=1520, pose='lie_up', face='worried')], fg=[("blanket", 540, 1540)], tension=1),
        dict(say="So Henry waited outside. Footsteps. A flashlight. Gotcha!", title="GOTCHA!", bg="hall_out", dark_overlay=0.25,
             actors=[dict(c='henry', x=240, pose='point', face='angry'), dict(c='janel', x=600, pose='shock', face='shock', dir=-1)],
             sfx=[("whoosh", 0.9, 0.7)], flash=True, shake=8, tension=2),
        dict(say="It was Janel Paul. Holding a notebook.", title="MEET JANEL",
             bg="rays", bgk=dict(col="#2a0f14", col2="#45161e"),
             actors=[dict(c='janel', x=540, pose='wave', face='worried', s=1.2, pop=1)], sfx=[("boing", 0.2, 0.6)], tension=0),
        dict(say=[('henry', "Why are you writing down our houses?"), ('janel', "Not your houses. The mystery houses. Nobody knows who lives there.")],
             bg="hall_out", dark_overlay=0.15,
             actors=[dict(c='henry', x=260, pose='think', face='neutral'), dict(c='janel', x=780, pose='point', face='smirk', dir=-1)], tension=1),
        dict(say="Next to every mystery house, Janel had written the same thing. Light is on.", title="LIGHT IS ON",
             bg="note", bgk=dict(lines=("House 21: light is on", "House 22: light is on", "House 23: light is on")), tension=0),
        dict(say="Every night, Janel lit a lamp outside each empty house. So nobody comes home to a dark street.",
             title="A LAMP FOR EVERYONE", bg="street_day", dark_overlay=0.35, props=STREET,
             actors=[dict(c='janel', x=540, pose='give', face='happy')], sfx=[("ding", 0.5, 0.5)], tension=0, drop=True),
        dict(say=[('henry', "Who turns on your light?"), ('janel', "Nobody. I'm always out turning on everyone else's.")],
             bg="hall_out", dark_overlay=0.15,
             actors=[dict(c='henry', x=280, pose='stand', face='sad'), dict(c='janel', x=800, pose='shrug', face='happy', dir=-1)], tension=1),
        dict(say="The next night, Janel came home late. And for the first time, the light was already on.", title="THE LIGHT WAS ON",
             bg="street_day", dark_overlay=0.25,
             props=STREET + [("sign", 540, 860, 0.8, dict(txt="WELCOME HOME JANEL", col="#ffe600"))],
             actors=[dict(c='henry', x=260, pose='cheer', face='grin'), dict(c='janel', x=820, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("ding", 2.6, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name. Your light is already on.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='janel', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
