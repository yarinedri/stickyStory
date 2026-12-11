# Sticky Town Stories (Instagram town) - resident Janani (ig midnight_queen_02) (closed twist story, ~40s, regular 2D stickman)
# Kind twist: the night the lights go out, Janani shows the town the stars.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
JANANI = {'acc': {'hair': '#1b1b2f'}}
MAY = {'acc': {'hair': '#f1c40f'}}

STORY = dict(
    slug="town_ig_janani", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'janani': 'af_heart', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'janani': JANANI, 'may': MAY},
    beats=[
        dict(say=[('janani', "Has anyone in Sticky Town ever really looked up?")], title="LOOK UP",
             bg="living_night", actors=[dict(c='janani', x=540, pose='point', face='grin', s=1.2, pop=1)],
             sfx=[("pop", 0.2, 0.6)], tension=1),
        dict(say="Janani loved the night sky. Every evening she sat on her roof and counted stars.",
             title="MEET JANANI", bg="rays", bgk=dict(col="#0b1024", col2="#1a2350"),
             actors=[dict(c='janani', x=540, pose='think', face='happy', s=1.2)], tension=1),
        dict(say="But the street lamps were so bright, she could only ever find three.",
             bg="street_day", actors=[dict(c='janani', x=540, pose='shrug', face='worried', s=1.1)], tension=1),
        dict(say="Then one night... click. Every light in town went out at once!",
             title="BLACKOUT!", bg="living_night", dark_overlay=0.5,
             actors=[dict(c='henry', x=320, pose='freeze', face='shock'), dict(c='may', x=760, pose='freeze', face='shock', dir=-1)],
             sfx=[("boom", 0.2, 0.6), ("heartbeat", 0.8, 0.6)], tension=2),
        dict(say=[('may', "I can't see anything! I'm scared!"), ('henry', "Everybody stay calm!")],
             bg="living_night", dark_overlay=0.45,
             actors=[dict(c='may', x=300, pose='shrug', face='worried'), dict(c='henry', x=760, pose='point', face='worried', dir=-1)], tension=2),
        dict(say="Janani knocked on every door with her little lamp. Come with me, she said. Bring a blanket.",
             bg="hall_out", props=[("door", 760, 1380, 1.0)],
             actors=[dict(c='janani', x=320, pose='wave', face='grin')],
             sfx=[("knock", 0.2, 0.6)], tension=1),
        dict(say="She led the whole town up the hill... and told them to look up.",
             bg="rays", bgk=dict(col="#050814", col2="#101a3a"),
             actors=[dict(c='janani', x=540, pose='point', face='happy', s=1.1)], tension=1),
        dict(say="Thousands of stars! Shooting stars! A sky nobody in Sticky Town had ever seen.",
             title="WOW!", bg="party",
             props=[("banner", 540, 640, 0.9, dict(txt="STAR NIGHT")), ("balloons", 180, 700, 1.0)],
             actors=[dict(c='henry', x=240, pose='cheer', face='happy'), dict(c='janani', x=540, pose='cheer', face='grin'), dict(c='may', x=840, pose='freeze', face='shock', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("ding", 1.4, 0.6), ("ding", 2.4, 0.6)], flash=True, tension=0),
        dict(say=[('henry', "When the lights came back, the town made a new rule."), ('may', "Every Friday, lights off. Star night with Janani!")],
             bg="party", props=[("sign", 540, 860, 0.8, dict(txt="STAR NIGHT: FRIDAYS", col="#1a2350"))],
             actors=[dict(c='may', x=300, pose='wave', face='happy'), dict(c='janani', x=780, pose='cheer', face='grin', dir=-1)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='janani', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
