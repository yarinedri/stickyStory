# Sticky Town Stories (YouTube town) - resident Catlover-u3t, "Aiden" (closed twist story, ~40s, regular 2D stickman)
# Kind twist: Aiden follows a mystery cat that visits one house every night to find its real home... and at every door Aiden
# makes a friend. The cat has no single home: it belongs to the whole street, and now Aiden does too.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
AID = {'acc': {'hair': '#5a3a1c'}}

STORY = dict(
    slug="town_catlover", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'aid': 'am_liam', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'aid': AID, 'may': {'acc': {'hair': '#c0392b'}}},
    beats=[
        dict(say=[('aid', "Whose cat is sleeping in my bed?!")], title="WHOSE CAT?!",
             bg="bedroom_night", actors=[dict(c='aid', x=540, pose='point', face='shock', s=1.2, pop=1)],
             sfx=[("boing", 0.1, 0.6)], tension=1),
        dict(say="This is Aiden. New in Sticky Town. Aiden loves cats, but Aiden does not have a cat.",
             title="MEET AIDEN", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='aid', x=540, pose='wave', face='happy', s=1.2)], tension=1),
        dict(say="So Aiden knocked on the first door to find the owner.", title="DOOR NUMBER ONE",
             bg="hall_out", props=[("door", 760, 1540, 1.0)],
             actors=[dict(c='aid', x=420, pose='wave', face='happy', s=1.15)],
             sfx=[("knock", 1.0, 0.8)], tension=1),
        dict(say=[('henry', "That's not my cat. She only eats here on Mondays!")], title="ONLY ON MONDAYS?",
             bg="street_day", actors=[dict(c='henry', x=300, pose='shrug', face='smirk'), dict(c='aid', x=760, pose='think', face='worried', dir=-1)],
             sfx=[("ding", 0.2, 0.5)], tension=1),
        dict(say=[('may', "Not mine. She sleeps here on Tuesdays!")], title="TUESDAYS?!",
             bg="street_day", actors=[dict(c='may', x=300, pose='wave', face='grin', s=0.85), dict(c='aid', x=760, pose='shrug', face='shock', dir=-1)],
             sfx=[("ding", 0.2, 0.5)], tension=1),
        dict(say="Door after door. Seven houses. Seven different names for the same cat. And nobody was the owner.",
             title="7 HOUSES, 1 CAT", bg="rays", bgk=dict(col="#2a1016", col2="#451b25"),
             actors=[dict(c='aid', x=540, pose='think', face='worried', s=1.15)],
             sfx=[("pop", 0.3, 0.5), ("pop", 1.2, 0.5), ("pop", 2.1, 0.5)], tension=2),
        dict(say="Aiden went home, sat down, and then noticed something strange.", title="WAIT...",
             bg="living_night", actors=[dict(c='aid', x=540, pose='freeze', face='shock', s=1.15)],
             sfx=[("heartbeat", 1.0, 0.7)], tension=2),
        dict(say="That morning, Aiden did not know anybody in this town. Now Aiden knew the whole street.",
             title="THE WHOLE STREET", bg="rays", bgk=dict(col="#1a1030", col2="#2c1c48"),
             actors=[dict(c='aid', x=540, pose='cry_happy', face='happy', s=1.15)],
             sfx=[("ding", 2.8, 0.6)], tension=0),
        dict(say=[('n', "The cat never needed a home. She was showing Aiden around."), ('aid', "Same time tomorrow?")], title="SHE KNEW",
             bg="party", bgk=dict(banner="WELCOME AIDEN"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='aid', x=300, pose='cheer', face='grin'), dict(c='henry', x=760, pose='cheer', face='happy', dir=-1)],
             sfx=[("pop", 0.3, 0.5)], tension=0),
        dict(say="Subscribe to Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='aid', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
