# Sticky Town Stories (YouTube town) - resident rachelhartlebury8767, "Jack" (closed twist story, ~40s, regular 2D stickman)
# Inspired by Jack's real comment "Where's my house?" - kind twist, never at Jack's expense.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
JACK = {'acc': {'hair': '#c0392b'}}
MAY = {'acc': {'hair': '#f1c40f'}}

STORY = dict(
    slug="town_jack", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'jack': 'am_puck', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'jack': JACK, 'may': MAY},
    beats=[
        dict(say=[('jack', "Excuse me. Where's my house?")], title="WHERE'S MY HOUSE?",
             bg="street_day", actors=[dict(c='jack', x=540, pose='shrug', face='worried', s=1.2, pop=1)],
             sfx=[("boing", 0.2, 0.6)], tension=1),
        dict(say="Jack had just moved to Sticky Town. But every street looked the same, and nobody could find his house on the map.",
             title="MEET JACK", bg="rays", bgk=dict(col="#2a0f0f", col2="#4a1c1c"),
             actors=[dict(c='jack', x=540, pose='think', face='neutral', s=1.2)], tension=1),
        dict(say="So Jack started knocking on doors. At the first house, a fence had fallen down. Jack fixed it before he left.",
             bg="hall_out", props=[("door", 540, 1380, 1.0)],
             actors=[dict(c='jack', x=320, pose='swing', face='grin')],
             sfx=[("knock", 0.0, 0.6), ("boom", 2.6, 0.5)], tension=0),
        dict(say="At the second house, May's cat was stuck on the roof. Jack climbed up and brought it down.",
             bg="street_day", actors=[dict(c='may', x=300, pose='scared', face='shock'), dict(c='jack', x=760, pose='cheer', face='happy', dir=-1)],
             sfx=[("whoosh", 0.8, 0.6), ("ding", 2.6, 0.6)], tension=1),
        dict(say=[('may', "Thank you! But sorry, I don't know where your house is.")],
             bg="street_day", actors=[dict(c='may', x=300, pose='shrug', face='worried'), dict(c='jack', x=760, pose='wave', face='neutral', dir=-1)], tension=1),
        dict(say="By night Jack had knocked on twenty doors, and helped at every single one. But still, no house.",
             title="STILL LOST", bg="living_night", dark_overlay=0.3,
             actors=[dict(c='jack', x=540, pose='freeze', face='worried', s=1.1)], tension=2),
        dict(say=[('henry', "Jack! There you are. Come with me. Quick!")],
             bg="living_night", actors=[dict(c='henry', x=300, pose='point', face='grin'), dict(c='jack', x=760, pose='shrug', face='shock', dir=-1)],
             sfx=[("whoosh", 0.3, 0.6)], tension=2),
        dict(say="Henry led him to an empty lot. The lights came on. A brand new house! Built by everyone Jack helped today.",
             title="SURPRISE!", bg="party",
             props=[("banner", 540, 640, 0.9, dict(txt="WELCOME HOME JACK")), ("balloons", 180, 700, 1.0)],
             actors=[dict(c='henry', x=240, pose='cheer', face='happy'), dict(c='jack', x=540, pose='freeze', face='shock'), dict(c='may', x=840, pose='cheer', face='grin', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("boom", 1.4, 0.6), ("ding", 2.4, 0.6)], flash=True, tension=0),
        dict(say=[('henry', "There was no house for you on the map, Jack. So the town made one."), ('jack', "Now I know where my house is. Right next to my friends.")],
             bg="party", props=[("sign", 540, 860, 0.8, dict(txt="JACK'S HOUSE", col="#c0392b"))],
             actors=[dict(c='henry', x=300, pose='wave', face='happy'), dict(c='jack', x=780, pose='cheer', face='grin', dir=-1)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. Jack will knock on your door to say hi.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='jack', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
