# Sticky Town Stories (Instagram town) - resident Larry (closed twist story, ~40s, regular 2D stickman)
# Kind twist: Larry is missing from every single town photo and Henry thinks something spooky is going on. Larry was in every one
# of those moments: Larry was the one holding the camera. So the town takes one photo with Larry in the middle.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
LAR = {'acc': {'hair': '#8a5a2b'}}

STORY = dict(
    slug="town_ig_larry", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'lar': 'am_liam', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'lar': LAR, 'may': {'acc': {'hair': '#c0392b'}}},
    beats=[
        dict(say=[('henry', "Why is Larry not in any photo?!")], title="WHERE IS LARRY?!",
             bg="living", actors=[dict(c='henry', x=540, pose='point', face='shock', s=1.2, pop=1)],
             sfx=[("boom", 0.1, 0.6)], tension=1),
        dict(say="Henry had one big book, with every photo ever taken in Sticky Town. The park. The school. Every party.",
             title="EVERY PHOTO", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='henry', x=540, pose='hold', face='neutral', s=1.15)], sfx=[("ding", 2.2, 0.4)], tension=1),
        dict(say=[('may', "But Larry was at my birthday!"), ('henry', "Then why can't we see Larry?")], title="NOT THERE",
             bg="living", actors=[dict(c='may', x=300, pose='point', face='shock', s=0.85), dict(c='henry', x=760, pose='shock', face='shock', dir=-1)],
             sfx=[("boing", 0.2, 0.5)], tension=1),
        dict(say="They checked again, all night long. Every single page. No Larry. It was getting a little spooky.",
             title="NO LARRY", bg="living_night", actors=[dict(c='henry', x=540, pose='scared', face='worried', s=1.15)],
             sfx=[("heartbeat", 0.8, 0.7)], tension=2),
        dict(say="Then somebody knocked on the door.", title="KNOCK KNOCK", bg="hall_dark", props=[("door", 760, 1540, 1.0)],
             actors=[dict(c='henry', x=360, pose='freeze', face='shock', s=1.15)], sfx=[("knock", 0.6, 0.8), ("boom", 1.5, 0.5)], tension=2),
        dict(say=[('lar', "Hi! I brought the new photos.")], title="LARRY!", bg="hall_out",
             actors=[dict(c='lar', x=540, pose='give', face='happy', s=1.2, pop=1)], flash=True, sfx=[("ding", 0.2, 0.6)], tension=0),
        dict(say="And then Henry got it. Larry was there every time. Larry was the one holding the camera.",
             title="THE ONE WITH THE CAMERA", bg="rays", bgk=dict(col="#4a3a08", col2="#6b5510"),
             actors=[dict(c='lar', x=540, pose='hold', face='happy', s=1.15)], sfx=[("ding", 1.4, 0.5)], tension=0),
        dict(say=[('henry', "You're not in any of them!"), ('lar', "That's okay. You all look so happy.")], title="THAT'S OKAY",
             bg="street_day", actors=[dict(c='henry', x=300, pose='shrug', face='sad'), dict(c='lar', x=760, pose='shrug', face='happy', dir=-1)], tension=0),
        dict(say=[('n', "So the whole town came out, and put Larry right in the middle."), ('henry', "Everybody say Larry!")], title="SAY LARRY!",
             bg="party", bgk=dict(banner="PAGE ONE: LARRY"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='lar', x=540, pose='cry_happy', face='happy', s=1.1), dict(c='henry', x=240, pose='cheer', face='grin'), dict(c='may', x=850, pose='cheer', face='grin', s=0.8, dir=-1)],
             sfx=[("pop", 0.5, 0.5), ("ding", 3.2, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='lar', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
