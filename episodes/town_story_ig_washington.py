# Sticky Town Stories (Instagram town) - resident Washington (ig: johnathan_du_toit) (closed twist story, ~40s, regular 2D stickman)
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
WASH = {'acc': {'hair': '#2980b9'}}
KID = {'acc': {'hair': '#ff3b6b'}}

STORY = dict(
    slug="town_ig_washington", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'wash': 'am_eric', 'kid': 'af_nova'},
    chars={'henry': HENRY, 'wash': WASH, 'kid': KID},
    beats=[
        dict(say="Every rainy morning, tiny paper boats came floating down the streets of Sticky Town. Hundreds of them.", title="THE BOATS",
             bg="street_day", dark_overlay=0.25, sfx=[("whoosh", 0.4, 0.6)], tension=2),
        dict(say=[('henry', "Where are they coming from? I have to find out.")], bg="living_night",
             actors=[dict(c='henry', x=420, pose='think', face='worried', s=1.2)], tension=2),
        dict(say="Henry followed the boats uphill, all the way to one house. The house of Washington.", title="MEET WASHINGTON",
             bg="rays", bgk=dict(col="#0f1e2a", col2="#1c344a"),
             actors=[dict(c='wash', x=540, pose='wave', face='grin', s=1.2, pop=1)], sfx=[("boing", 0.2, 0.6)], tension=0),
        dict(say="Henry knocked. Nobody answered. But behind the door, he heard paper. Fold. Fold. Fold.", title="WHO'S THERE?",
             bg="hall_out", dark_overlay=0.3, props=[("door", 540, 1380, 1.0)],
             actors=[dict(c='henry', x=260, pose='scared', face='shock')],
             sfx=[("knock", 0.0, 0.6), ("creak", 2.4, 0.6)], shake=4, tension=2),
        dict(say=[('wash', "Henry! Come in, quick. Grab a sheet. We're behind schedule.")],
             bg="hall_out", dark_overlay=0.3, actors=[dict(c='henry', x=300, pose='freeze', face='shock'), dict(c='wash', x=780, pose='point', face='happy', dir=-1)], tension=1),
        dict(say=[('henry', "But why so many boats?"), ('wash', "Little Nora is new in town. She's too shy to talk to anyone. But every kid in town chases paper boats.")],
             bg="living_night", actors=[dict(c='henry', x=300, pose='think', face='neutral'), dict(c='wash', x=780, pose='shrug', face='smirk', dir=-1)], tension=1),
        dict(say="The next rainy morning, every boat had the same message inside: Meet at the big puddle. Bring a boat.", title="THE MESSAGE",
             bg="street_day", dark_overlay=0.2, sfx=[("ding", 1.0, 0.6)],
             actors=[dict(c='kid', x=540, pose='think', face='neutral', s=0.8)], tension=1),
        dict(say=[('kid', "They all came. And they want me to race with them!")],
             bg="street_day", actors=[dict(c='kid', x=360, pose='cheer', face='grin', s=0.8), dict(c='wash', x=780, pose='wave', face='happy', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("ding", 2.0, 0.6)], tension=0),
        dict(say="Now Sticky Town has a boat race every time it rains. Nora wins most of them. And Washington still folds the boats.", title="THE BOAT RACE",
             bg="street_day", props=[("sign", 540, 860, 0.8, dict(txt="RAINY DAY BOAT RACE", col="#3498db"))],
             actors=[dict(c='henry', x=280, pose='cheer', face='happy'), dict(c='wash', x=800, pose='wave', face='happy', dir=-1)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. Washington might fold a boat for you next.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='wash', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
