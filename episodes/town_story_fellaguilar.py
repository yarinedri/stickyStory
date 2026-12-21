# Sticky Town Stories (YouTube town) - resident FELLAGUILAR, "Fell Aguilar" (closed twist story, ~40s, regular 2D stickman)
# Kind twist: Fell buys every umbrella in the store on a sunny day and the town laughs. The next day the storm comes on the
# school walk home... and every kid finds an umbrella with their own name on it.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
FELL = {'acc': {'hair': '#2b1d14'}}
FELLU = {'acc': {'hair': '#2b1d14', 'hold': 'umbrella'}}

STORY = dict(
    slug="town_fellaguilar", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'fell': 'am_liam'},
    chars={'henry': HENRY, 'fell': FELL, 'fellu': FELLU},
    beats=[
        dict(say=[('fell', "I'll take every umbrella you have.")], title="EVERY UMBRELLA?!",
             bg="store_in", actors=[dict(c='fell', x=540, pose='point', face='happy', s=1.2, pop=1)],
             sfx=[("ding", 0.1, 0.6)], tension=1),
        dict(say="This is Fell Aguilar. It was the sunniest day of the year in Sticky Town.",
             title="MEET FELL", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='fellu', x=540, pose='hold', face='smirk', s=1.2)], tension=1),
        dict(say=[('henry', "Fell... there is not one cloud up there!")], title="NOT ONE CLOUD",
             bg="street_day", actors=[dict(c='henry', x=300, pose='point', face='grin'), dict(c='fellu', x=760, pose='hold', face='smirk', dir=-1)],
             sfx=[("boing", 0.4, 0.5)], tension=1),
        dict(say="Everybody laughed. But all night long, the light in Fell's window stayed on.",
             title="ALL NIGHT LONG", bg="living_night", props=[("lamp_glow", 540, 1350, 0.6)],
             actors=[dict(c='fell', x=540, pose='think', face='worried', s=1.1)],
             sfx=[("heartbeat", 0.8, 0.6)], tension=2),
        dict(say="The next day, the sky turned black. Right when the school bell rang.",
             title="THE STORM", bg="dark", actors=[dict(c='henry', x=540, pose='scared', face='shock', s=1.15)],
             sfx=[("boom", 0.6, 0.8), ("riser", 0.0, 0.4)], flash=True, tension=2),
        dict(say="Henry ran to the school to help the kids. But not one of them was wet.",
             title="NOBODY IS WET?!", bg="hall_out", props=[("door", 760, 1540, 1.0)],
             actors=[dict(c='henry', x=400, pose='freeze', face='shock', s=1.15)],
             sfx=[("whoosh", 0.2, 0.6)], tension=1),
        dict(say="Every kid was holding an umbrella. And on every umbrella... there was a name.",
             title="A NAME ON EVERY ONE", bg="rays", bgk=dict(col="#1a1030", col2="#2c1c48"),
             actors=[dict(c='fellu', x=540, pose='hold', face='happy', s=1.15)],
             sfx=[("ding", 1.8, 0.6)], tension=0),
        dict(say=[('henry', "Wait. You gave them all away? Then where is yours?"), ('fell', "Um. I forgot me.")], title="I FORGOT ME",
             bg="street_day", dark_overlay=0.35, actors=[dict(c='henry', x=300, pose='shrug', face='worried'), dict(c='fell', x=760, pose='shrug', face='worried', dir=-1)],
             sfx=[("boing", 2.6, 0.5)], tension=1),
        dict(say="So the whole school walked Fell home. Under forty umbrellas.",
             title="FORTY UMBRELLAS", bg="party", bgk=dict(banner="THANK YOU FELL"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='henry', x=300, pose='cheer', face='grin'), dict(c='fellu', x=760, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("ding", 0.3, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='fell', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
