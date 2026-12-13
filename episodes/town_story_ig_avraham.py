# Sticky Town Stories (Instagram town) - resident Avraham (ig nightbluemcd) (closed twist story, ~40s, regular 2D stickman)
# Kind twist: the empty chair at Avraham's table is for whoever moves in next.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
AVRAHAM = {'acc': {'hair': '#1b1b1b'}}
NEWBIE = {'acc': {'hair': '#c0392b'}}

STORY = dict(
    slug="town_ig_avraham", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'avraham': 'am_liam', 'newbie': 'af_sarah'},
    chars={'henry': HENRY, 'avraham': AVRAHAM, 'newbie': NEWBIE},
    beats=[
        dict(say="Every night, Avraham cooks dinner for two. But lives alone.", title="DINNER FOR TWO?",
             bg="living_night", props=[("table", 540, 1500, 1.0)],
             actors=[dict(c='avraham', x=250, pose='stand', face='neutral')],
             sfx=[("boom", 0.2, 0.5)], tension=2),
        dict(say="Two plates. Two cups. And one empty chair.", title="MEET AVRAHAM",
             bg="rays", bgk=dict(col="#2a1a10", col2="#402818"),
             actors=[dict(c='avraham', x=540, pose='wave', face='happy', s=1.2)], tension=1),
        dict(say="Henry saw it through the window. One night. Two nights. Ten nights!",
             bg="hall_out", dark_overlay=0.35, actors=[dict(c='henry', x=400, pose='think', face='worried')],
             sfx=[("heartbeat", 0.6, 0.6)], tension=2),
        dict(say=[('henry', "Avraham... who is the chair for?"), ('avraham', "I don't know yet.")], title="WHO IS IT FOR?!",
             bg="living", actors=[dict(c='henry', x=300, pose='shrug', face='shock'), dict(c='avraham', x=780, pose='shrug', face='smirk', dir=-1)],
             sfx=[("boing", 1.8, 0.5)], tension=1),
        dict(say="Then, one cold night... somebody knocked.", title="KNOCK KNOCK!",
             bg="hall_out", dark_overlay=0.35, props=[("door", 760, 1380, 1.0)],
             actors=[dict(c='newbie', x=320, pose='knock', face='sad')],
             sfx=[("knock", 1.0, 0.8), ("creak", 2.0, 0.5)], tension=2),
        dict(say=[('newbie', "Hi. I just moved in. My house is still empty... and I don't know anyone.")],
             bg="hall_out", dark_overlay=0.2, actors=[dict(c='newbie', x=540, pose='stand', face='sad', s=1.1)], tension=1),
        dict(say="Avraham looked at the empty chair. Then at the second plate. It was still warm.", title="WAIT...",
             bg="living_night", props=[("table", 540, 1500, 1.0)],
             actors=[dict(c='avraham', x=250, pose='think', face='neutral')], sfx=[("heartbeat", 0.6, 0.5)], tension=2),
        dict(say=[('avraham', "Come in! Your chair is ready.")], title="IT WAS FOR YOU",
             bg="living", props=[("table", 540, 1500, 1.0), ("lamp_glow", 540, 1100, 0.8)],
             actors=[dict(c='avraham', x=220, pose='point', face='happy'), dict(c='newbie', x=860, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("ding", 0.6, 0.6)], flash=True, tension=0),
        dict(say="The chair was always for the next new neighbor. So the next evening, the whole town came. And everybody brought one more chair.",
             title="ONE MORE CHAIR", bg="party", bgk=dict(banner="WELCOME HOME"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='henry', x=240, pose='cheer', face='happy'), dict(c='avraham', x=540, pose='freeze', face='shock'), dict(c='newbie', x=840, pose='cheer', face='grin', dir=-1)],
             sfx=[("riser", 0.0, 0.4), ("ding", 2.6, 0.6)], tension=0),
        dict(say=[('henry', "Avraham! Now you need a bigger table!"), ('avraham', "And ten more plates!")],
             bg="party", bgk=dict(banner="WELCOME HOME"),
             actors=[dict(c='henry', x=300, pose='point', face='grin'), dict(c='avraham', x=780, pose='cheer', face='happy', dir=-1)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. Your chair is waiting.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='avraham', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
