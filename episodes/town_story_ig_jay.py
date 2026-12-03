# Sticky Town Stories (Instagram town) - resident Jay (closed twist story, ~40s, regular 2D stickman)
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
JAY = {'acc': {'hair': '#8e44ff', 'glasses': 1}}
NIGHT = [("door", 700, 1540, 1.1)]

STORY = dict(
    slug="town_ig_jay", mood="comedy", tag="STICKY TOWN", speed=1.12,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'jay': 'am_puck'},
    chars={'henry': HENRY, 'jay': JAY},
    beats=[
        dict(say="Every night in Sticky Town, somebody knocks on a door. And runs.", title="KNOCK. KNOCK. GONE.",
             bg="hall_dark", props=[("door", 540, 1540, 1.1, dict(dark=True))],
             sfx=[("knock", 0.2), ("knock", 0.9, 0.8)], shake=8, tension=2),
        dict(say=[('henry', "Three nights in a row! Who is doing this?")], bg="bedroom_night",
             props=[("bed", 540, 1540), ("clock", 880, 1350, 0.8, dict(txt="2:00"))],
             actors=[dict(c='henry', x=420, y=1520, pose='lie_up', face='angry')], fg=[("blanket", 540, 1540)], tension=1),
        dict(say="So Henry hid behind a plant. And waited.", title="THE TRAP", bg="hall_out", dark_overlay=0.4,
             props=NIGHT, actors=[dict(c='henry', x=260, pose='freeze', face='smirk')], fg=[("plant", 260, 1560, 1.8)], tension=2),
        dict(say="A shadow. A knock. And Henry jumped out.", title="GOTCHA!", bg="hall_out", dark_overlay=0.25, props=NIGHT,
             actors=[dict(c='henry', x=240, pose='point', face='angry'), dict(c='jay', x=560, pose='shock', face='shock', dir=-1)],
             sfx=[("knock", 0.7), ("whoosh", 1.4, 0.7)], flash=True, shake=8, tension=2),
        dict(say="It was Jay. The quietest neighbor in town.", title="MEET JAY",
             bg="rays", bgk=dict(col="#1c1036", col2="#2b1850"),
             actors=[dict(c='jay', x=540, pose='wave', face='worried', s=1.2, pop=1)], sfx=[("boing", 0.2, 0.6)], tension=0),
        dict(say=[('henry', "Jay? Why do you knock and run?"), ('jay', "I only knock on new doors. Look down.")],
             bg="hall_out", dark_overlay=0.15, props=NIGHT,
             actors=[dict(c='henry', x=250, pose='think', face='neutral'), dict(c='jay', x=600, pose='point', face='smirk', dir=-1)], tension=1),
        dict(say="On the doorstep was a warm cake. And a little note.", title="A CAKE?!",
             bg="hall_out", props=NIGHT + [("lamp_glow", 640, 1400, 0.8), ("cake", 640, 1545, 1.1, dict(pop=1, at=0.5))],
             actors=[dict(c='henry', x=240, pose='shock', face='happy')], sfx=[("ding", 0.6, 0.6)], tension=0, drop=True),
        dict(say="It said. On your first night here, somebody is happy you came.", title="THE NOTE",
             bg="note", bgk=dict(lines=("On your first night", "here, somebody is", "happy you came.")), tension=0),
        dict(say=[('henry', "Why do you do this?"), ('jay', "On my first night, I waited for a knock. It never came.")],
             bg="hall_out", dark_overlay=0.15, props=NIGHT,
             actors=[dict(c='henry', x=280, pose='stand', face='sad'), dict(c='jay', x=800, pose='shrug', face='happy', dir=-1)], tension=1),
        dict(say="The next night, there was a knock on Jay's door. And this time, nobody ran.", title="NOBODY RAN",
             bg="living", props=[("banner", 540, 700, 0.86, dict(txt="WELCOME JAY")), ("cake", 540, 1545, 1.2)],
             actors=[dict(c='henry', x=260, pose='cheer', face='grin'), dict(c='jay', x=820, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("knock", 0.2), ("knock", 0.7), ("ding", 2.2, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name. Your knock is coming.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='jay', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
