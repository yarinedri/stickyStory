# Sticky Town Stories (Instagram town) - resident Axel (closed twist story, ~40s, regular 2D stickman)
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
AXEL = {'acc': {'hair': '#27ae60', 'glasses': 1}}
DOOR = [("door", 700, 1540, 1.1)]

STORY = dict(
    slug="town_ig_axel", mood="comedy", tag="STICKY TOWN", speed=1.18,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'axel': 'am_liam'},
    chars={'henry': HENRY, 'axel': AXEL},
    beats=[
        dict(say="One morning, every doormat in Sticky Town was gone. Every. Single. One.", title="THE DOORMAT THIEF",
             bg="hall_out", props=DOOR, sfx=[("boom", 0.1, 0.6)], shake=6, tension=2),
        dict(say=[('henry', "My doormat! Where do I wipe my feet now?")], bg="hall_out", props=DOOR,
             actors=[dict(c='henry', x=380, pose='facepalm', face='grumpy', s=1.2)], tension=1),
        dict(say="Only one neighbor had paint on their hands. Axel.", title="MEET AXEL",
             bg="rays", bgk=dict(col="#0f2a1a", col2="#174428"),
             actors=[dict(c='axel', x=540, pose='wave', face='grin', s=1.2, pop=1)], sfx=[("boing", 0.2, 0.6)], tension=0),
        dict(say="That night, Henry followed Axel to the garage. Inside, a giant pile of doormats.", title="CAUGHT!",
             bg="living", dark_overlay=0.2,
             actors=[dict(c='henry', x=240, pose='shock', face='shock'), dict(c='axel', x=820, pose='hold', face='shock', dir=-1)],
             sfx=[("whoosh", 0.0, 0.6)], flash=True, shake=6, tension=2),
        dict(say=[('henry', "You stole the whole town's doormats?"), ('axel', "Borrowed! Look what they said before.")],
             bg="living", actors=[dict(c='henry', x=300, pose='angry', face='grumpy'), dict(c='axel', x=780, pose='shrug', face='smirk', dir=-1)], tension=1),
        dict(say="They didn't say anything. They were just brown. And now, every one said the same word.", title="WELCOME",
             bg="note", bgk=dict(lines=("WELCOME", "WELCOME", "WELCOME")), sfx=[("ding", 1.8, 0.5)], tension=0, drop=True),
        dict(say=[('henry', "Why?"), ('axel', "So many new neighbors moved in. I wanted every door to say it.")],
             bg="living", actors=[dict(c='henry', x=300, pose='think', face='neutral'), dict(c='axel', x=780, pose='give', face='happy', dir=-1)], tension=0),
        dict(say=[('henry', "And where is your doormat?"), ('axel', "I ran out of paint.")],
             bg="living", actors=[dict(c='henry', x=300, pose='stand', face='sad'), dict(c='axel', x=780, pose='shrug', face='happy', dir=-1)], tension=1),
        dict(say="The next morning, Axel opened the door. And there was a mat that said: welcome home, Axel.", title="WELCOME HOME, AXEL",
             bg="hall_out", props=DOOR + [("sign", 540, 860, 0.8, dict(txt="WELCOME HOME AXEL", col="#ffe600"))],
             actors=[dict(c='henry', x=260, pose='cheer', face='grin'), dict(c='axel', x=480, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("ding", 3.0, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name. Your doormat is already painted.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='axel', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
