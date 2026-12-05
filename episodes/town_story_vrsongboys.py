# Sticky Town Stories - YouTube resident Vrsongboys (closed twist story, ~40s, regular 2D stickman)
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
VR = {'acc': {'hair': '#8e44ad'}}
STREET = [("lamp_glow", 300, 1380, 0.8), ("lamp_glow", 780, 1380, 0.8)]

STORY = dict(
    slug="town_vrsongboys", mood="comedy", tag="STICKY TOWN", speed=1.18,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'vr': 'am_liam'},
    pron={'Vrsongboys': 'V R Song Boys'},
    chars={'henry': HENRY, 'vr': VR},
    beats=[
        dict(say="Every night at midnight, one house in Sticky Town starts humming. The same tune. Over and over.", title="THE MIDNIGHT SONG",
             bg="hall_out", dark_overlay=0.4, props=STREET, sfx=[("creak", 0.2, 0.6)], tension=2),
        dict(say=[('henry', "Nobody can sleep! Who is singing at this hour?")], bg="living_night",
             actors=[dict(c='henry', x=420, pose='facepalm', face='grumpy', s=1.2)], tension=1),
        dict(say="The humming came from the house of Vrsongboys.", title="MEET VRSONGBOYS",
             bg="rays", bgk=dict(col="#24123a", col2="#3a1d5c"),
             actors=[dict(c='vr', x=540, pose='wave', face='grin', s=1.2, pop=1)], sfx=[("boing", 0.2, 0.6)], tension=0),
        dict(say="Henry knocked. Inside, the walls were covered in paper. Every paper had a name on it.", title="WHAT IS THIS?",
             bg="living_night", dark_overlay=0.15,
             actors=[dict(c='henry', x=240, pose='shock', face='shock'), dict(c='vr', x=820, pose='hold', face='shock', dir=-1)],
             sfx=[("knock", 0.0, 0.6), ("whoosh", 1.2, 0.5)], shake=5, tension=2),
        dict(say=[('henry', "You are writing down all of us?"), ('vr', "Every single neighbor. I need them all for the song.")],
             bg="living_night", actors=[dict(c='henry', x=300, pose='angry', face='grumpy'), dict(c='vr', x=780, pose='shrug', face='smirk', dir=-1)], tension=1),
        dict(say="It was a song. One line for every person who ever moved into Sticky Town.", title="THE TOWN SONG",
             bg="note", bgk=dict(lines=("HENRY...", "LEE...", "JANEL...")), sfx=[("ding", 1.8, 0.5)], tension=0, drop=True),
        dict(say=[('henry', "Why so late at night?"), ('vr', "New neighbors keep moving in. I have to add them before morning.")],
             bg="living_night", actors=[dict(c='henry', x=300, pose='think', face='neutral'), dict(c='vr', x=780, pose='give', face='happy', dir=-1)], tension=0),
        dict(say=[('henry', "Is your name in it?"), ('vr', "I ran out of rhymes.")],
             bg="living_night", actors=[dict(c='henry', x=300, pose='stand', face='sad'), dict(c='vr', x=780, pose='shrug', face='happy', dir=-1)], tension=1),
        dict(say="The next night, the whole town stood outside his window. And they sang the last line for him.", title="WE GOT YOU, VR",
             bg="street_day", props=[("sign", 540, 860, 0.8, dict(txt="THANK YOU VRSONGBOYS", col="#ffe600"))],
             actors=[dict(c='henry', x=260, pose='cheer', face='grin'), dict(c='vr', x=480, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("ding", 3.0, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name. Your line in the song is waiting.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='vr', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
