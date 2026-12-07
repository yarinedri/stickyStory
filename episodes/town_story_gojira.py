# Sticky Town Stories (YouTube town) - resident Gojira1999-p1t, "Gojira" (closed twist story, ~40s, regular 2D stickman)
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
GOJIRA = {'acc': {'hair': '#27ae60'}}
KID = {'acc': {'hair': '#ff3b6b'}}

STORY = dict(
    slug="town_gojira", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'gojira': 'am_puck', 'kid': 'af_nova'},
    chars={'henry': HENRY, 'gojira': GOJIRA, 'kid': KID},
    pron={'Gojira': 'Go jeera'},
    beats=[
        dict(say="Every night at midnight, a giant ROAR came out of one garage in Sticky Town.", title="THE ROAR",
             bg="street_day", dark_overlay=0.45, sfx=[("boom", 0.4, 0.8)], shake=8, tension=2),
        dict(say=[('henry', "Something huge lives in there. And it is getting louder!")], bg="living_night",
             actors=[dict(c='henry', x=420, pose='scared', face='worried', s=1.2)], tension=2),
        dict(say="The garage belonged to Gojira.", title="MEET GOJIRA",
             bg="rays", bgk=dict(col="#0f2a18", col2="#1c4a2a"),
             actors=[dict(c='gojira', x=540, pose='wave', face='grin', s=1.2, pop=1)], sfx=[("boing", 0.2, 0.6)], tension=0),
        dict(say="So Henry knocked. The door creaked open, and there stood a monster taller than the door!", title="A MONSTER?!",
             bg="hall_out", dark_overlay=0.3, props=[("door", 540, 1380, 1.0)],
             actors=[dict(c='henry', x=260, pose='shock', face='shock'), dict(c='gojira', x=780, pose='swing', face='grumpy', dir=-1, s=1.5)],
             sfx=[("knock", 0.0, 0.6), ("creak", 1.2, 0.6), ("boom", 2.6, 0.8)], flash=True, shake=8, tension=2),
        dict(say=[('gojira', "Shh! Henry, it's me! It's a costume. Cardboard, glue and forty bottle caps.")],
             bg="hall_out", dark_overlay=0.3, actors=[dict(c='henry', x=300, pose='freeze', face='shock'), dict(c='gojira', x=780, pose='shrug', face='happy', dir=-1, s=1.2)], tension=1),
        dict(say=[('henry', "But why the roaring every night?"), ('gojira', "Practice. Little Lulu from next door turns seven tomorrow. And Lulu loves monsters.")],
             bg="living_night", actors=[dict(c='henry', x=300, pose='think', face='neutral'), dict(c='gojira', x=780, pose='point', face='smirk', dir=-1)], tension=1),
        dict(say="The next day, the party was quiet. Too quiet. Then the door burst open.", title="SURPRISE!",
             bg="party", props=[("cake", 540, 1300, 0.9), ("balloons", 180, 700, 1.0)],
             actors=[dict(c='kid', x=300, pose='stand', face='neutral', s=0.8)], sfx=[("whoosh", 2.2, 0.6), ("boom", 2.6, 0.8)], shake=6, tension=2),
        dict(say=[('gojira', "ROOOAR!"), ('kid', "ROOOAR! Best birthday ever!")],
             bg="party", props=[("banner", 540, 640, 0.9, dict(txt="HAPPY BIRTHDAY LULU")), ("cake", 540, 1300, 0.9)],
             actors=[dict(c='kid', x=300, pose='cheer', face='grin', s=0.8), dict(c='gojira', x=780, pose='dance', face='grin', dir=-1, s=1.3)],
             sfx=[("riser", 0.0, 0.5), ("ding", 2.0, 0.6)], tension=0),
        dict(say="From that night on, the midnight roar meant one thing in Sticky Town: someone's birthday was coming.", title="THE BIRTHDAY MONSTER",
             bg="street_day", props=[("sign", 540, 860, 0.8, dict(txt="GOJIRA'S GARAGE", col="#3fbf6b"))],
             actors=[dict(c='henry', x=280, pose='cheer', face='happy'), dict(c='gojira', x=800, pose='wave', face='happy', dir=-1)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. Gojira might roar for you next.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='gojira', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
