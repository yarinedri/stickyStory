# Sticky Town Stories (YouTube town) - resident FatimaNaseri-y7i, "Younes" (closed twist story, ~40s, regular 2D stickman)
# Kind twist: Younes orders a cake every single day, but nobody ever sees a party. Each cake was for a neighbor whose
# birthday everybody forgot... and the town finds out nobody ever asked when Younes's own birthday is.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
YOU = {'acc': {'hair': '#241a14'}}
YOUC = {'acc': {'hair': '#241a14', 'hold': 'cupcake'}}

STORY = dict(
    slug="town_younes", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'you': 'am_liam'},
    chars={'henry': HENRY, 'you': YOU, 'youc': YOUC},
    beats=[
        dict(say=[('you', "One birthday cake, please. Again.")], title="ANOTHER CAKE?!",
             bg="store_in", actors=[dict(c='you', x=540, pose='point', face='happy', s=1.2, pop=1)],
             sfx=[("ding", 0.1, 0.6)], tension=1),
        dict(say="This is Younes. Every single day, Younes buys one birthday cake.",
             title="MEET YOUNES", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='youc', x=540, pose='hold', face='smirk', s=1.2)], tension=1),
        dict(say=[('henry', "Nobody has a birthday every day!")], title="EVERY DAY?!",
             bg="street_day", actors=[dict(c='henry', x=300, pose='shrug', face='shock'), dict(c='you', x=760, pose='walk', face='smirk')],
             sfx=[("boing", 0.4, 0.5)], tension=1),
        dict(say="So that night, Henry followed Younes down the dark street. No music. No party. Just one cake.",
             title="WHERE IS IT GOING?", bg="hall_dark", props=[("door", 760, 1540, 1.1)],
             actors=[dict(c='youc', x=400, pose='hold', face='worried', s=1.1)],
             sfx=[("heartbeat", 0.8, 0.7)], tension=2),
        dict(say="Younes put it in front of a door. Knocked three times. And ran.",
             title="KNOCK AND RUN", bg="hall_out", props=[("door", 760, 1540, 1.0)],
             actors=[dict(c='you', x=420, pose='run', face='shock', s=1.15, dir=-1)],
             sfx=[("knock", 1.4, 0.8), ("whoosh", 2.4, 0.6)], flash=True, tension=2),
        dict(say="Henry read the little card. It said: happy birthday. I know everybody forgot.",
             title="EVERYBODY FORGOT", bg="hall_out", props=[("cake", 760, 1540, 1.0)],
             actors=[dict(c='henry', x=400, pose='freeze', face='worried', s=1.15)],
             sfx=[("ding", 1.2, 0.5)], tension=1),
        dict(say="A different neighbor, every time. Younes never let anyone spend a birthday alone.",
             title="NOBODY ALONE", bg="rays", bgk=dict(col="#1a1030", col2="#2c1c48"),
             actors=[dict(c='youc', x=540, pose='hold', face='happy', s=1.15)], tension=0),
        dict(say=[('henry', "Wait. Younes... when is your birthday?"), ('you', "Um. Today.")], title="WAIT... TODAY?!",
             bg="street_day", actors=[dict(c='henry', x=300, pose='shock', face='shock'), dict(c='you', x=760, pose='shrug', face='worried', dir=-1)],
             sfx=[("boom", 2.4, 0.5)], tension=2),
        dict(say="Ten minutes later, there were three knocks on Younes's door. And this time, nobody ran away.",
             title="THREE KNOCKS", bg="party", bgk=dict(banner="HAPPY BIRTHDAY YOUNES"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='henry', x=300, pose='cheer', face='grin'), dict(c='you', x=760, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("knock", 1.3, 0.7), ("ding", 3.2, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='you', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
