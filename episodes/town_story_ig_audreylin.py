# Sticky Town Stories (Instagram town) - resident Audreylin (ig stay_hidd.en.4life) (closed twist story, ~40s, regular 2D stickman)
# Kind twist: the secret night-time helper who fixes everything in town is shy Audreylin; the town thanks her with a
# surprise she can't hide from.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
AUDREY = {'acc': {'hair': '#2c1b12'}}
MAY = {'acc': {'hair': '#f1c40f'}}

STORY = dict(
    slug="town_ig_audreylin", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'audrey': 'af_bella', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'audrey': AUDREY, 'may': MAY},
    beats=[
        dict(say=[('henry', "The broken swing... is fixed? Who did this?")], title="WHO FIXED IT?",
             bg="street_day", actors=[dict(c='henry', x=540, pose='shrug', face='shock', s=1.2, pop=1)],
             sfx=[("pop", 0.2, 0.6)], tension=1),
        dict(say="Every night in Sticky Town, something got fixed. A swing. A fence. A lost cat came home.",
             title="EVERY. SINGLE. NIGHT.", bg="living_night", props=[("lamp_glow", 540, 1350, 0.9)],
             actors=[], sfx=[("creak", 0.4, 0.5)], tension=1),
        dict(say="And nobody ever saw who did it.", title="NOBODY SAW", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='may', x=540, pose='think', face='worried', s=1.1)], tension=2),
        dict(say="So Henry hid behind a bush, all night long. Midnight. One. Two. Then... footsteps.",
             title="STAKEOUT", bg="street_day", dark_overlay=0.4,
             actors=[dict(c='henry', x=540, pose='think', face='worried')],
             sfx=[("heartbeat", 0.6, 0.6), ("creak", 2.6, 0.5)], tension=2),
        dict(say="It was Audreylin. With a toolbox. Fixing the mailbox, very, very quietly.",
             title="IT WAS AUDREYLIN!", bg="street_day", dark_overlay=0.35,
             actors=[dict(c='audrey', x=540, pose='hold', face='shock', s=1.15)],
             sfx=[("boom", 0.2, 0.6)], flash=True, tension=2),
        dict(say=[('audrey', "Please don't tell anyone. I like to stay hidden.")], title="STAY HIDDEN",
             bg="street_day", dark_overlay=0.35,
             actors=[dict(c='audrey', x=380, pose='shrug', face='worried'), dict(c='henry', x=720, pose='think', face='neutral', dir=-1)],
             tension=1),
        dict(say="Henry promised. But the next morning, there was a note on Audreylin's door.",
             title="A NOTE?", bg="hall_out", props=[("door", 540, 1540, 1.1)],
             actors=[dict(c='audrey', x=300, pose='freeze', face='shock')],
             sfx=[("knock", 0.3, 0.6), ("riser", 1.4, 0.6)], tension=2),
        dict(say=[('may', "Surprise! Thank you for fixing our town!")], title="SURPRISE!",
             bg="party", bgk=dict(banner="THANK YOU AUDREYLIN"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='may', x=240, pose='cheer', face='happy'), dict(c='audrey', x=540, pose='cry_happy', face='happy'), dict(c='henry', x=840, pose='cheer', face='grin', dir=-1)],
             sfx=[("ding", 0.3, 0.6)], flash=True, tension=0),
        dict(say="The whole town had fixed something for her too. A brand new toolbox, with her name on it.",
             title="HER OWN TOOLBOX", bg="party", bgk=dict(banner="THANK YOU AUDREYLIN"),
             actors=[dict(c='henry', x=320, pose='give', face='happy'), dict(c='audrey', x=700, pose='cheer', face='grin', dir=-1)],
             sfx=[("ding", 1.2, 0.6)], tension=0),
        dict(say=[('audrey', "Okay. Now everyone knows where I live.")], title="NOT SO HIDDEN...",
             bg="party", bgk=dict(banner="THANK YOU AUDREYLIN"),
             actors=[dict(c='audrey', x=300, pose='shrug', face='grin'), dict(c='henry', x=780, pose='facepalm', face='neutral', dir=-1)],
             sfx=[("boing", 0.8, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='audrey', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
