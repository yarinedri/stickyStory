# Sticky Town Stories (Instagram town) - resident Lallaine (ig whosz_laine) (closed twist story, ~40s, regular 2D stickman)
# Kind twist: the seeds that "never grew" were carried by the wind into every yard in town.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
LALLAINE = {'acc': {'hair': '#3b2314'}}
MAY = {'acc': {'hair': '#f1c40f'}}

STORY = dict(
    slug="town_ig_lallaine", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'lallaine': 'af_heart', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'lallaine': LALLAINE, 'may': MAY},
    beats=[
        dict(say=[('lallaine', "I planted one hundred seeds. And nothing grew!")], title="100 SEEDS. 0 FLOWERS.",
             bg="street_day", actors=[dict(c='lallaine', x=540, pose='shrug', face='shock', s=1.2, pop=1)],
             sfx=[("boing", 0.2, 0.6)], tension=1),
        dict(say="Lallaine wanted to give Sticky Town its very first flower garden.",
             title="MEET LALLAINE", bg="rays", bgk=dict(col="#12301f", col2="#1d4a30"),
             actors=[dict(c='lallaine', x=540, pose='point', face='happy', s=1.2)], tension=1),
        dict(say="Every morning, water. Every evening, a little song. Day ten... nothing. Day twenty... nothing.",
             bg="street_day", actors=[dict(c='lallaine', x=540, pose='think', face='worried', s=1.1)], tension=1),
        dict(say=[('henry', "Maybe the ground is just sleepy?"), ('lallaine', "One more day. I'm not giving up.")],
             bg="street_day", actors=[dict(c='henry', x=300, pose='shrug', face='worried'), dict(c='lallaine', x=760, pose='point', face='neutral', dir=-1)], tension=1),
        dict(say="Then, early one morning... someone knocked on the door. Hard.",
             title="KNOCK KNOCK!", bg="hall_out", props=[("door", 760, 1380, 1.0)],
             actors=[dict(c='may', x=320, pose='freeze', face='shock')],
             sfx=[("knock", 0.3, 0.8), ("heartbeat", 1.0, 0.6)], tension=2),
        dict(say=[('may', "Lallaine! Come outside! You have to see this!")],
             bg="hall_out", actors=[dict(c='may', x=300, pose='point', face='shock'), dict(c='lallaine', x=760, pose='freeze', face='worried', dir=-1)], tension=2),
        dict(say="Flowers. Everywhere! In Henry's yard, by the school, all around the park!",
             title="FLOWERS EVERYWHERE!", bg="party", bgk=dict(banner="IT GREW"),
             props=[("plant", 160, 1500, 1.0), ("plant", 920, 1500, 1.0)],
             actors=[dict(c='henry', x=340, pose='cheer', face='happy', acc={'hold': 'flowers'}), dict(c='lallaine', x=700, pose='freeze', face='shock', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("ding", 1.0, 0.6), ("ding", 2.0, 0.6)], flash=True, tension=0),
        dict(say="The seeds never failed. The wind had carried every single one... to a neighbor's house.",
             title="THE WIND DID IT", bg="rays", bgk=dict(col="#12301f", col2="#1d4a30"),
             props=[("plant", 540, 1500, 1.2)],
             actors=[dict(c='lallaine', x=300, pose='cheer', face='grin', acc={'hold': 'flowers'})],
             sfx=[("whoosh", 0.3, 0.6)], tension=0),
        dict(say=[('henry', "You wanted one garden. You gave us a whole town of them.")],
             bg="party", bgk=dict(banner="GO LALLAINE"), props=[("sign", 540, 860, 0.8, dict(txt="LALLAINE'S GARDEN TOWN", col="#7cdb5a"))],
             actors=[dict(c='henry', x=300, pose='wave', face='happy'), dict(c='lallaine', x=780, pose='cheer', face='grin', acc={'hold': 'flowers'}, dir=-1)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='lallaine', x=720, pose='cheer', face='grin', acc={'hold': 'flowers'}, dir=-1)],
             post=1.2, min=4.0),
    ])
