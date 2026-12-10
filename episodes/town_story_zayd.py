# Sticky Town Stories (YouTube town) - resident shabbirkhan926, "Zayd" (closed twist story, ~40s, regular 2D stickman)
# He asked in his comment "pls put my name as Zayd" - kind twist about his name sign, never at Zayd's expense.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
ZAYD = {'acc': {'hair': '#2c3e50'}}
MAY = {'acc': {'hair': '#f1c40f'}}

STORY = dict(
    slug="town_zayd", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'zayd': 'am_puck', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'zayd': ZAYD, 'may': MAY},
    beats=[
        dict(say=[('zayd', "My house has no name on it!")], title="NO NAME?",
             bg="street_day", actors=[dict(c='zayd', x=540, pose='shrug', face='worried', s=1.2, pop=1)],
             sfx=[("boing", 0.2, 0.6)], tension=1),
        dict(say="Zayd had one wish in Sticky Town. A sign on his house, with his name on it. Just Zayd.",
             title="MEET ZAYD", bg="rays", bgk=dict(col="#10202a", col2="#1c3646"),
             actors=[dict(c='zayd', x=540, pose='think', face='neutral', s=1.2)], tension=1),
        dict(say="So he painted one himself. But the rain came, and washed every letter away.",
             bg="hall_out", props=[("door", 540, 1380, 1.0)],
             actors=[dict(c='zayd', x=320, pose='freeze', face='shock')],
             sfx=[("whoosh", 0.4, 0.6)], tension=1),
        dict(say="The next day, May needed help carrying her groceries. Zayd carried them all the way home.",
             bg="street_day", actors=[dict(c='may', x=300, pose='cheer', face='happy'), dict(c='zayd', x=760, pose='wave', face='grin', dir=-1)],
             sfx=[("ding", 2.2, 0.6)], tension=0),
        dict(say=[('may', "Thank you, Zayd! Wait... how do you spell your name?")],
             bg="street_day", actors=[dict(c='may', x=300, pose='point', face='grin'), dict(c='zayd', x=760, pose='shrug', face='neutral', dir=-1)], tension=1),
        dict(say="That night, Zayd went to bed sad. His house still had no name.",
             title="STILL NO SIGN", bg="living_night", dark_overlay=0.3,
             actors=[dict(c='zayd', x=540, pose='freeze', face='worried', s=1.1)], tension=2),
        dict(say=[('henry', "Zayd! Wake up! Come outside. Quick!")],
             bg="living_night", actors=[dict(c='henry', x=300, pose='point', face='grin'), dict(c='zayd', x=760, pose='shrug', face='shock', dir=-1)],
             sfx=[("knock", 0.0, 0.6), ("whoosh", 0.8, 0.6)], tension=2),
        dict(say="The whole street was waiting. Every neighbor held one big letter. Z. A. Y. D.",
             title="SURPRISE!", bg="party",
             props=[("banner", 540, 640, 0.9, dict(txt="Z  A  Y  D")), ("balloons", 180, 700, 1.0)],
             actors=[dict(c='henry', x=240, pose='cheer', face='happy'), dict(c='zayd', x=540, pose='freeze', face='shock'), dict(c='may', x=840, pose='cheer', face='grin', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("boom", 1.4, 0.6), ("ding", 2.4, 0.6)], flash=True, tension=0),
        dict(say=[('may', "Rain can wash away paint. But not a name the whole town knows."), ('zayd', "Best sign ever.")],
             bg="party", props=[("sign", 540, 860, 0.8, dict(txt="ZAYD'S HOUSE", col="#2c3e50"))],
             actors=[dict(c='may', x=300, pose='wave', face='happy'), dict(c='zayd', x=780, pose='cheer', face='grin', dir=-1)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='zayd', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
