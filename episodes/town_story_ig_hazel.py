# Sticky Town Stories (Instagram town) - resident Hazel (closed twist story, ~40s, regular 2D stickman)
# Kind twist: every night one more front door turns yellow and nobody knows why. Hazel is painting them: grandpa Lou can't see
# well at night any more and kept losing the way, so the yellow doors show the way home.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
HAZ = {'acc': {'hair': '#7a4a21'}}
LOU = {'acc': {'hair': '#d9d9d9'}}

STORY = dict(
    slug="town_ig_hazel", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'haz': 'af_sarah', 'lou': 'bm_lewis'},
    chars={'henry': HENRY, 'haz': HAZ, 'lou': LOU},
    beats=[
        dict(say=[('henry', "Who painted my door yellow?!")], title="YELLOW?!",
             bg="street_day", actors=[dict(c='henry', x=540, pose='point', face='shock', s=1.2, pop=1)],
             sfx=[("boom", 0.1, 0.6)], tension=1),
        dict(say="The next morning, a second yellow door. Then a third. Every night, one more.",
             title="ONE MORE EVERY NIGHT", bg="hall_out", props=[("door", 760, 1540, 1.0)],
             actors=[dict(c='henry', x=420, pose='think', face='worried', s=1.15)],
             sfx=[("pop", 1.2, 0.5), ("pop", 2.2, 0.5), ("pop", 3.2, 0.5)], tension=1),
        dict(say="So Henry stayed up late, and waited in the dark.", title="STAKEOUT",
             bg="hall_dark", actors=[dict(c='henry', x=540, pose='scared', face='worried', s=1.15)],
             sfx=[("heartbeat", 0.4, 0.7)], tension=2),
        dict(say=[('henry', "Hazel?! It was you?"), ('haz', "Shh. Two more doors to go.")], title="HAZEL?!",
             bg="hall_dark", actors=[dict(c='henry', x=300, pose='point', face='shock'), dict(c='haz', x=760, pose='hold', face='smirk', dir=-1)],
             sfx=[("boing", 0.2, 0.5)], flash=True, tension=1),
        dict(say="This is Hazel. And Hazel had seen something nobody else did.",
             title="MEET HAZEL", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='haz', x=540, pose='wave', face='happy', s=1.2)], tension=1),
        dict(say="Old Lou's eyes were getting weak. Every evening, he walked right past his own street.",
             title="LOST EVERY EVENING", bg="street_day", dark_overlay=0.35,
             actors=[dict(c='lou', x=540, pose='sad', face='worried', s=1.1)], tension=0),
        dict(say=[('lou', "All the doors look the same to me now.")], title="ALL THE SAME",
             bg="living_night", actors=[dict(c='lou', x=540, pose='shrug', face='sad', s=1.1)], tension=0),
        dict(say="So Hazel made him a path. One bright door after another, all the way to his house.",
             title="A YELLOW PATH", bg="rays", bgk=dict(col="#4a3a08", col2="#6b5510"),
             actors=[dict(c='haz', x=540, pose='cheer', face='happy', s=1.15)],
             sfx=[("ding", 1.6, 0.5), ("ding", 3.0, 0.5)], tension=0),
        dict(say=[('n', "The next night, there was no paint left to buy. The whole town was painting."), ('lou', "I can see my home!")], title="THE WHOLE TOWN",
             bg="party", bgk=dict(banner="WELCOME HOME LOU"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='lou', x=300, pose='cry_happy', face='happy'), dict(c='haz', x=760, pose='cheer', face='grin', dir=-1)],
             sfx=[("pop", 0.5, 0.5), ("ding", 3.8, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='haz', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
