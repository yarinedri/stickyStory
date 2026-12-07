# Sticky Town Stories (Instagram town) - resident Sky (closed twist story, ~40s, regular 2D stickman)
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
SKY = {'acc': {'hair': '#5ab8ff'}}

STORY = dict(
    slug="town_ig_sky", mood="comedy", tag="STICKY TOWN", speed=1.38,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'sky': 'af_sky'},
    chars={'henry': HENRY, 'sky': SKY},
    beats=[
        dict(say="Saturday was the big Sticky Town picnic. All week, one neighbor just stared at the sky.", title="THE PICNIC",
             bg="street_day", props=[("banner", 540, 640, 0.9, dict(txt="PICNIC SATURDAY"))], sfx=[("pop", 0.2, 0.5)], tension=1),
        dict(say="Fittingly, the neighbor's name was Sky.", title="MEET SKY",
             bg="rays", bgk=dict(col="#10233a", col2="#1c3a5c"),
             actors=[dict(c='sky', x=540, pose='point', face='grin', s=1.2, pop=1)], sfx=[("boing", 0.2, 0.6)], tension=0),
        dict(say=[('henry', "Sky, you walked into the same lamp post three times today!"), ('sky', "Sorry. The clouds are busy this week.")],
             bg="street_day", actors=[dict(c='henry', x=300, pose='facepalm', face='worried'), dict(c='sky', x=780, pose='point', face='happy', dir=-1)], tension=1),
        dict(say="On Saturday morning, Sky ran to the town square, waving a notebook.", title="STOP THE PICNIC!",
             bg="street_day", actors=[dict(c='sky', x=540, pose='run', face='shock', s=1.1)], sfx=[("whoosh", 0.0, 0.6)], shake=5, tension=2),
        dict(say=[('sky', "Move the picnic inside! At three o'clock, a huge storm is coming!"), ('henry', "But the sky is perfectly blue...")],
             bg="street_day", actors=[dict(c='henry', x=300, pose='shrug', face='neutral'), dict(c='sky', x=780, pose='hold', face='worried', dir=-1)], tension=2),
        dict(say="Henry opened the notebook. Seven days of cloud drawings. Every shape, every wind, every hour.", title="7 DAYS OF CLOUDS",
             bg="note", bgk=dict(lines=("Mon: little puffy clouds", "Thu: wind from the sea", "Fri: tall grey towers", "Sat 3:00 = STORM")), sfx=[("ding", 2.4, 0.5)], tension=1, drop=True),
        dict(say="So the whole town carried the picnic into the hall. And at exactly three o'clock...", title="THE STORM",
             bg="hall_out", dark_overlay=0.35, props=[("clock", 540, 900, 1.3, dict(txt="3:00"))], sfx=[("tick", 0.0, 0.5), ("boom", 2.6, 0.8)], flash=True, shake=8, tension=2),
        dict(say="Thunder. Rain. A real storm. And not one sandwich got wet.", title="NOT ONE SANDWICH",
             bg="living", props=[("table", 540, 1300, 1.0), ("cake", 540, 1180, 0.8)],
             actors=[dict(c='henry', x=280, pose='cheer', face='grin'), dict(c='sky', x=800, pose='dance', face='happy', dir=-1)], tension=0),
        dict(say=[('henry', "Sky, from today, you are the official weather reporter of Sticky Town!"), ('sky', "Then here's my first forecast: lots of new neighbors.")],
             bg="living", props=[("sign", 540, 860, 0.8, dict(txt="WEATHER BY SKY", col="#ffe600"))],
             actors=[dict(c='henry', x=280, pose='give', face='happy'), dict(c='sky', x=800, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("ding", 2.4, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name. Sky already sees a house with your name on it.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='sky', x=720, pose='point', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
