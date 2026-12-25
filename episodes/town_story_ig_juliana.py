# Sticky Town Stories (Instagram town) - resident Juliana (closed twist story, ~40s, regular 2D stickman)
# Kind twist: somebody digs little holes in every garden at night, and it is Juliana. Juliana planted strawberries for every single
# neighbor... and one plant at the empty house, for whoever moves in next.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
JUL = {'acc': {'hair': '#6b3f22'}}

STORY = dict(
    slug="town_ig_juliana", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'jul': 'af_bella', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'jul': JUL, 'may': {'acc': {'hair': '#c0392b'}}},
    beats=[
        dict(say="In this town, every new follower adds a house.", title="1 FOLLOWER = 1 HOUSE", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=540, pose='wave', face='happy', s=1.2, pop=1)], sfx=[("pop", 0.2, 0.5)], tension=0),
        dict(say=[('henry', "Who dug a hole in my garden?!")], title="WHO DID THIS?!",
             bg="street_day", actors=[dict(c='henry', x=540, pose='point', face='shock', s=1.2, pop=1)],
             sfx=[("boom", 0.1, 0.6)], tension=1),
        dict(say="And it wasn't just Henry. Every garden in Sticky Town had one. One small, round hole.",
             title="EVERY GARDEN", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='henry', x=540, pose='shrug', face='worried', s=1.15)], sfx=[("ding", 2.2, 0.4)], tension=1),
        dict(say=[('may', "Maybe it's a giant mole!"), ('henry', "With a shovel?")], title="A GIANT MOLE?",
             bg="street_day", actors=[dict(c='may', x=300, pose='point', face='shock', s=0.85), dict(c='henry', x=760, pose='shrug', face='worried', dir=-1)],
             sfx=[("boing", 0.2, 0.5)], tension=1),
        dict(say="So that night, Henry stayed awake. And at midnight... somebody was digging.",
             title="MIDNIGHT", bg="hall_dark", actors=[dict(c='henry', x=540, pose='scared', face='worried', s=1.15)],
             sfx=[("scratch", 1.6, 0.6), ("heartbeat", 1.9, 0.7)], tension=2),
        dict(say=[('henry', "Juliana?!"), ('jul', "Oh no. You weren't supposed to see this.")], title="JULIANA?!",
             bg="hall_dark", actors=[dict(c='henry', x=300, pose='point', face='shock'), dict(c='jul', x=760, pose='freeze', face='shock', dir=-1)],
             flash=True, sfx=[("boom", 0.1, 0.6)], tension=2),
        dict(say=[('jul', "Just wait. Please. Give it a few weeks.")], title="JUST WAIT", bg="rays", bgk=dict(col="#1a1030", col2="#2c1c48"),
             actors=[dict(c='jul', x=540, pose='think', face='smirk', s=1.15)], tension=1),
        dict(say="So everybody waited. And one morning, the whole town smelled sweet. There were strawberries. In every single garden.",
             title="STRAWBERRIES!", bg="party", bgk=dict(banner="STRAWBERRY DAY"),
             actors=[dict(c='may', x=300, pose='cheer', face='grin', s=0.85), dict(c='henry', x=760, pose='cheer', face='grin', dir=-1)],
             sfx=[("ding", 2.4, 0.6), ("pop", 3.2, 0.5)], tension=0),
        dict(say=[('henry', "But Juliana, there's one at the empty house. Nobody lives there!")], title="THE EMPTY HOUSE",
             bg="street_day", actors=[dict(c='henry', x=300, pose='point', face='worried'), dict(c='jul', x=760, pose='shrug', face='happy', dir=-1)], tension=0),
        dict(say=[('jul', "Not yet. That one is for whoever moves in next.")], title="FOR WHOEVER IS NEXT", bg="rays", bgk=dict(col="#4a3a08", col2="#6b5510"),
             actors=[dict(c='jul', x=540, pose='hold', face='happy', s=1.15)], sfx=[("ding", 0.8, 0.5)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. Your strawberries are waiting.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='jul', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
