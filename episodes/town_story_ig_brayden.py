# Sticky Town Stories (Instagram town) - resident Brayden (ig theproooogamer) (closed twist story, ~40s, regular 2D stickman)
# Kind twist: the town's unbeatable gamer loses on purpose, so the new kid gets a first win and a first friend.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
BRAYDEN = {'acc': {'headset': True, 'hair': '#3b2a1a'}}
KID = {'acc': {'hair': '#c0392b'}}

STORY = dict(
    slug="town_ig_brayden", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'brayden': 'am_liam', 'kid': 'af_sarah'},
    chars={'henry': HENRY, 'brayden': BRAYDEN, 'kid': KID},
    beats=[
        dict(say="Nobody in Sticky Town has ever beaten Brayden. Not once.", title="NEVER LOST A GAME",
             bg="living_night", props=[("tv", 800, 1250, 1.0)],
             actors=[dict(c='brayden', x=360, pose='hold', face='smirk', s=1.1)],
             sfx=[("boom", 0.2, 0.5)], tension=1),
        dict(say="Ninety-nine games. Ninety-nine wins.", title="MEET BRAYDEN",
             bg="rays", bgk=dict(col="#1c1440", col2="#2c2060"),
             actors=[dict(c='brayden', x=540, pose='cheer', face='grin', s=1.2)], sfx=[("ding", 0.6, 0.5)], tension=1),
        dict(say="Henry tried. The baker tried. Even the dog tried!",
             bg="living", props=[("tv", 800, 1250, 1.0)],
             actors=[dict(c='henry', x=360, pose='facepalm', face='sad')],
             sfx=[("boing", 1.6, 0.6)], tension=1),
        dict(say="Then, the night of game one hundred, a new kid walked in. Quiet. Alone.", title="GAME 100",
             bg="hall_out", dark_overlay=0.35, props=[("door", 760, 1380, 1.0)],
             actors=[dict(c='kid', x=320, pose='stand', face='sad', s=0.85)],
             sfx=[("creak", 0.6, 0.6)], tension=2),
        dict(say=[('kid', "I never win anything. But... can I play?")],
             bg="living_night", actors=[dict(c='kid', x=320, pose='shrug', face='worried', s=0.85), dict(c='brayden', x=780, pose='hold', face='neutral', dir=-1)], tension=1),
        dict(say="Ten seconds left. The whole town held its breath. And then...", title="10 SECONDS LEFT!",
             bg="living_night", props=[("tv", 540, 1000, 1.0)],
             actors=[dict(c='kid', x=250, pose='hold', face='shock', s=0.85), dict(c='brayden', x=830, pose='hold', face='worried', dir=-1)],
             sfx=[("heartbeat", 0.4, 0.7), ("riser", 1.2, 0.6)], tension=2),
        dict(say="Brayden lost!", title="BRAYDEN LOST?!", bg="party", bgk=dict(banner="NEW CHAMPION"),
             actors=[dict(c='henry', x=240, pose='shock', face='shock'), dict(c='kid', x=540, pose='cheer', face='grin', s=0.9), dict(c='brayden', x=840, pose='shrug', face='smirk', dir=-1)],
             sfx=[("boom", 0.1, 0.7)], flash=True, tension=1),
        dict(say="But Henry saw something nobody else did. In the last second, Brayden put the controller down.",
             title="WAIT...", bg="living_night", actors=[dict(c='henry', x=540, pose='think', face='neutral', s=1.1)],
             sfx=[("heartbeat", 0.6, 0.5)], tension=2),
        dict(say=[('henry', "You lost on purpose!"), ('brayden', "I have ninety-nine wins. That kid needed one.")], title="ONE WIN",
             bg="living", actors=[dict(c='henry', x=300, pose='point', face='shock'), dict(c='brayden', x=780, pose='shrug', face='happy', dir=-1)],
             sfx=[("ding", 2.2, 0.6)], tension=0),
        dict(say="The next day, somebody knocked on Brayden's door. The kid, with two controllers.",
             title="PLAYER TWO", bg="party", bgk=dict(banner="BEST TEAM"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='kid', x=340, pose='cheer', face='grin', s=0.9), dict(c='brayden', x=740, pose='cheer', face='happy', dir=-1)],
             sfx=[("knock", 0.8, 0.7), ("ding", 2.6, 0.5)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. Your team is waiting.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='brayden', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
