# Sticky Town Stories (YouTube town) - resident NgocThuyTran-g3m, "Ngoc Thuy" (closed twist story, ~40s, regular 2D stickman)
# Wrote in a comment "Henry is my name". Kind twist: letters marked "HENRY" kept landing at her door and she carried
# every one across town to Henry - but they were never for Henry: they were welcome notes from the whole town, for her.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
NGOC = {'acc': {'hair': '#1a1a1a'}}

STORY = dict(
    slug="town_ngocthuytran", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'ngoc': 'af_sarah'},
    chars={'henry': HENRY, 'ngoc': NGOC},
    beats=[
        dict(say=[('ngoc', "Another letter for Henry? Again?")], title="ANOTHER ONE?",
             bg="hall_out", props=[("door", 760, 1540, 1.0)],
             actors=[dict(c='ngoc', x=420, pose='shrug', face='worried', s=1.2, pop=1)],
             sfx=[("knock", 0.1, 0.6), ("pop", 0.5, 0.5)], tension=1),
        dict(say="This is Ngoc Thuy. Since she moved into Sticky Town, a letter with the word Henry on it lands at her door every morning.",
             title="MEET NGOC THUY", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='ngoc', x=540, pose='wave', face='smirk', s=1.2)], tension=1),
        dict(say="So every morning, she walks it all the way across town, to Henry.",
             title="ACROSS TOWN", bg="street_day",
             actors=[dict(c='ngoc', x=540, pose='walk', face='happy')],
             sfx=[("whoosh", 0.3, 0.5)], tension=1),
        dict(say=[('henry', "Oh, thanks! Just leave it there.")], title="JUST LEAVE IT",
             bg="street_day", actors=[dict(c='henry', x=700, pose='shrug', face='smirk', dir=-1), dict(c='ngoc', x=360, pose='stand', face='neutral')],
             sfx=[("boing", 0.6, 0.5)], tension=1),
        dict(say="Henry never opened a single one. Seven letters. Seven days. A whole pile.",
             title="NEVER OPENED", bg="living_night", props=[("lamp_glow", 540, 1350, 0.9)],
             actors=[dict(c='ngoc', x=540, pose='think', face='worried', s=1.1)],
             sfx=[("heartbeat", 0.5, 0.6)], tension=2),
        dict(say=[('ngoc', "Henry! Why don't you ever open your letters?")], title="WHY?!",
             bg="hall_dark", props=[("door", 540, 1540, 1.1)],
             actors=[dict(c='ngoc', x=540, pose='point', face='shock', s=1.15)],
             sfx=[("boom", 0.9, 0.6)], flash=True, tension=2),
        dict(say=[('henry', "Because they're not mine. Read the small words under my name.")], title="READ IT",
             bg="street_day", actors=[dict(c='henry', x=300, pose='point', face='grin'), dict(c='ngoc', x=760, pose='freeze', face='shock', dir=-1)],
             tension=2),
        dict(say="From Henry, to our new neighbor. Welcome home! Every letter was a welcome note from the town. For her.",
             title="FOR HER", bg="party", bgk=dict(banner="WELCOME NGOC THUY"), props=[("balloons", 180, 700, 1.0), ("cake", 540, 1500, 1.0)],
             actors=[dict(c='ngoc', x=540, pose='cry_happy', face='happy', s=1.1)],
             sfx=[("ding", 0.3, 0.6)], tension=0),
        dict(say=[('ngoc', "So I walked my own letters to you... seven times?")], title="SEVEN TIMES?!",
             bg="party", bgk=dict(banner="WELCOME NGOC THUY"),
             actors=[dict(c='henry', x=300, pose='cheer', face='grin'), dict(c='ngoc', x=760, pose='cheer', face='grin', dir=-1)],
             sfx=[("boing", 0.6, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='ngoc', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
