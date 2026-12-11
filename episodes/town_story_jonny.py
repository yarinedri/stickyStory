# Sticky Town Stories (YouTube town) - resident julianafreeme7627, "Jonny" (closed twist story, ~40s, regular 2D stickman)
# Asked in a comment "Jonny pls". Kind twist: he loses the race to help, and the town gives him the finish line anyway.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
JONNY = {'acc': {'hair': '#6d4c41'}}
MAY = {'acc': {'hair': '#f1c40f'}}

STORY = dict(
    slug="town_jonny", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'jonny': 'am_puck', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'jonny': JONNY, 'may': MAY},
    beats=[
        dict(say=[('jonny', "This year, I'm going to win the Sticky Town race!")], title="THE BIG RACE",
             bg="street_day", actors=[dict(c='jonny', x=540, pose='cheer', face='grin', s=1.2, pop=1)],
             sfx=[("pop", 0.2, 0.6)], tension=1),
        dict(say="Jonny trained every morning. Up the hill, around the park, and back, before breakfast.",
             title="MEET JONNY", bg="rays", bgk=dict(col="#10202a", col2="#1c3646"),
             actors=[dict(c='jonny', x=540, pose='point', face='happy', s=1.2)], tension=1),
        dict(say="Race day! Three, two, one... go! And Jonny was in the lead!",
             bg="street_day", props=[("banner", 540, 640, 0.9, dict(txt="RACE DAY"))],
             actors=[dict(c='jonny', x=380, pose='cheer', face='grin'), dict(c='henry', x=760, pose='wave', face='happy', dir=-1)],
             sfx=[("whoosh", 0.4, 0.6)], tension=1),
        dict(say="Then he heard a tiny voice. May's little dog was stuck under a fence, crying.",
             title="HELP!", bg="hall_out", props=[("door", 760, 1380, 1.0)],
             actors=[dict(c='jonny', x=320, pose='freeze', face='shock')],
             sfx=[("boing", 0.3, 0.6)], tension=2),
        dict(say="Everyone ran past him. Jonny stopped, knelt down, and gently lifted the fence.",
             bg="hall_out", actors=[dict(c='jonny', x=540, pose='think', face='worried', s=1.1)], tension=2),
        dict(say=[('may', "My puppy! Jonny, you saved her! But... the race!")],
             bg="street_day", actors=[dict(c='may', x=300, pose='cheer', face='happy'), dict(c='jonny', x=760, pose='shrug', face='neutral', dir=-1)],
             sfx=[("ding", 0.4, 0.6)], tension=1),
        dict(say="Jonny walked to the finish line last. Very last. The street was quiet.",
             title="LAST PLACE", bg="living_night", dark_overlay=0.25,
             actors=[dict(c='jonny', x=540, pose='freeze', face='worried', s=1.1)], tension=2),
        dict(say="But nobody had gone home. The whole town was waiting... and they held the ribbon up again, just for him.",
             title="SURPRISE!", bg="party",
             props=[("banner", 540, 640, 0.9, dict(txt="GO JONNY!")), ("balloons", 180, 700, 1.0)],
             actors=[dict(c='henry', x=240, pose='cheer', face='happy'), dict(c='jonny', x=540, pose='freeze', face='shock'), dict(c='may', x=840, pose='cheer', face='grin', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("boom", 1.4, 0.6), ("ding", 2.4, 0.6)], flash=True, tension=0),
        dict(say=[('henry', "Fastest legs win the race. But the kindest heart wins the town."), ('jonny', "Best race ever.")],
             bg="party", props=[("sign", 540, 860, 0.8, dict(txt="KINDEST RUNNER", col="#2c3e50"))],
             actors=[dict(c='henry', x=300, pose='wave', face='happy'), dict(c='jonny', x=780, pose='cheer', face='grin', dir=-1)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='jonny', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
