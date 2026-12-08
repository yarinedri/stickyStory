# Sticky Town Stories (YouTube town) - resident SytheCraft-f4m, "Sythe Craft" (closed twist story, ~40s, regular 2D stickman)
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
SYTHE = {'acc': {'hair': '#8e44ad'}}
GRANNY = {'acc': {'hair': '#dfe6e9'}}

STORY = dict(
    slug="town_sythe", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'sythe': 'am_puck', 'granny': 'af_sarah'},
    chars={'henry': HENRY, 'sythe': SYTHE, 'granny': GRANNY},
    pron={'Sythe': 'Scythe'},
    beats=[
        dict(say="Every morning, something in Sticky Town went missing. A ladder. A bucket. Forty wooden boards.", title="THE THIEF?",
             bg="street_day", sfx=[("whoosh", 0.4, 0.6)], tension=2),
        dict(say=[('henry', "Someone is taking things at night. I am going to find out who!")], bg="living_night",
             actors=[dict(c='henry', x=420, pose='point', face='worried', s=1.2)], tension=2),
        dict(say="Every clue led to one house. The house of Sythe Craft.", title="MEET SYTHE",
             bg="rays", bgk=dict(col="#1e0f2a", col2="#3a1c4a"),
             actors=[dict(c='sythe', x=540, pose='wave', face='grin', s=1.2, pop=1)], sfx=[("boing", 0.2, 0.6)], tension=0),
        dict(say="At midnight Henry crept into Sythe's backyard. Hammering. Sawing. Then a crash!", title="CAUGHT?!",
             bg="hall_out", dark_overlay=0.35, props=[("door", 540, 1380, 1.0)],
             actors=[dict(c='henry', x=260, pose='scared', face='shock'), dict(c='sythe', x=780, pose='swing', face='shock', dir=-1)],
             sfx=[("knock", 0.0, 0.6), ("creak", 1.0, 0.6), ("boom", 2.4, 0.8)], flash=True, shake=8, tension=2),
        dict(say=[('sythe', "Henry! Shh! Don't tell anyone. I only borrowed it all. Every board comes back.")],
             bg="hall_out", dark_overlay=0.35, actors=[dict(c='henry', x=300, pose='freeze', face='shock'), dict(c='sythe', x=780, pose='shrug', face='worried', dir=-1)], tension=1),
        dict(say=[('henry', "But what are you building?"), ('sythe', "Granny Rose from Maple Street can't climb her stairs anymore. So I'm building her a ramp.")],
             bg="living_night", actors=[dict(c='henry', x=300, pose='think', face='neutral'), dict(c='sythe', x=780, pose='point', face='smirk', dir=-1)], tension=1),
        dict(say="Henry didn't go home. He picked up a hammer. By sunrise, half the town was helping.", title="TEAMWORK",
             bg="street_day", sfx=[("whoosh", 0.6, 0.6), ("ding", 2.8, 0.6)],
             actors=[dict(c='henry', x=300, pose='cheer', face='happy'), dict(c='sythe', x=760, pose='cheer', face='grin', dir=-1)], tension=0),
        dict(say=[('granny', "A ramp! With flowers on the sides! Who did this?"), ('sythe', "The whole town, Granny.")],
             bg="party", props=[("banner", 540, 640, 0.9, dict(txt="WELCOME HOME GRANNY ROSE")), ("balloons", 180, 700, 1.0)],
             actors=[dict(c='granny', x=300, pose='cheer', face='grin', s=0.9), dict(c='sythe', x=780, pose='wave', face='happy', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("ding", 2.0, 0.6)], tension=0),
        dict(say="And every board went back, plus a thank-you note. Signed: Sythe Craft, Sticky Town's secret builder.", title="THE SECRET BUILDER",
             bg="street_day", props=[("sign", 540, 860, 0.8, dict(txt="SYTHE'S WORKSHOP", col="#9b59b6"))],
             actors=[dict(c='henry', x=280, pose='cheer', face='happy'), dict(c='sythe', x=800, pose='wave', face='happy', dir=-1)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. Sythe might build something for you next.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='sythe', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
