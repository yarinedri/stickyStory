# Sticky Town Stories (Instagram town) - resident Anderdingus (ig wmans61) (closed twist story, ~40s, regular 2D stickman)
# Kind twist: every morning someone rings Anderdingus's bell and runs away. He sets up a stakeout - it's little May,
# leaving a drawing each day to thank him for the kite he fixed. Together the drawings make his portrait.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
ANDER = {'acc': {'hair': '#5a3b22'}}
MAY = {'acc': {'hair': '#f1c40f'}}

STORY = dict(
    slug="town_ig_anderdingus", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'ander': 'am_liam', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'ander': ANDER, 'may': MAY},
    beats=[
        dict(say=[('ander', "Again?! Who keeps ringing my bell?")], title="DING DONG... AGAIN",
             bg="hall_out", props=[("door", 760, 1540, 1.0)],
             actors=[dict(c='ander', x=400, pose='angry', face='shock', s=1.2, pop=1)],
             sfx=[("knock", 0.1, 0.6), ("pop", 0.5, 0.5)], tension=1),
        dict(say="This is Anderdingus. Every morning at seven, someone rings his bell. And when he opens the door, nobody is there.",
             title="MEET ANDERDINGUS", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='ander', x=540, pose='shrug', face='worried', s=1.2)], tension=1),
        dict(say="Only a folded piece of paper on the mat. Every. Single. Day.", title="A PAPER?",
             bg="hall_out", props=[("door", 540, 1540, 1.0)],
             actors=[dict(c='ander', x=760, pose='hold', face='neutral', dir=-1)], tension=1),
        dict(say="So he hid behind his curtain, and waited. Six fifty-eight. Six fifty-nine...",
             title="STAKEOUT", bg="living_night", props=[("lamp_glow", 540, 1350, 0.9)],
             actors=[dict(c='ander', x=540, pose='think', face='worried')],
             sfx=[("heartbeat", 0.6, 0.6), ("creak", 2.2, 0.5)], tension=2),
        dict(say="Ding dong! He threw the door open... and caught a tiny sneaky hand.", title="GOTCHA!",
             bg="hall_out", props=[("door", 760, 1540, 1.0)],
             actors=[dict(c='ander', x=420, pose='point', face='shock'), dict(c='may', x=700, pose='freeze', face='shock', s=0.8, dir=-1)],
             sfx=[("boom", 0.4, 0.6)], flash=True, tension=2),
        dict(say=[('may', "You fixed my kite! I wanted to say thank you... one piece a day.")], title="ONE PIECE A DAY",
             bg="street_day", actors=[dict(c='may', x=540, pose='give', face='happy', s=0.9)], tension=1),
        dict(say="He laid all the papers on the floor. Thirty little drawings. Together, they made one big picture. Of him.",
             title="IT'S HIM!", bg="living", props=[("plant", 160, 1500, 1.0)],
             actors=[dict(c='ander', x=540, pose='cry_happy', face='happy', s=1.1)],
             sfx=[("ding", 1.8, 0.6)], tension=0),
        dict(say=[('henry', "Best doorbell prank in Sticky Town history.")], title="BEST PRANK EVER",
             bg="party", bgk=dict(banner="THANK YOU ANDERDINGUS"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='henry', x=260, pose='cheer', face='grin'), dict(c='ander', x=540, pose='cheer', face='grin'), dict(c='may', x=820, pose='dance', face='happy', s=0.8, dir=-1)],
             tension=0),
        dict(say=[('ander', "Same time tomorrow? I'll fix another kite.")], title="SAME TIME TOMORROW?",
             bg="party", bgk=dict(banner="THANK YOU ANDERDINGUS"),
             actors=[dict(c='ander', x=360, pose='wave', face='grin'), dict(c='may', x=720, pose='cheer', face='grin', s=0.8, dir=-1)],
             sfx=[("boing", 0.6, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. We'll put it on your house.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='ander', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
