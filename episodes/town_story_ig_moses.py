# Sticky Town Stories (Instagram town) - resident Moses (closed twist story, ~40s, regular 2D stickman)
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
MOSES = {'acc': {'hair': '#3b2a1a'}}

STORY = dict(
    slug="town_ig_moses", mood="comedy", tag="STICKY TOWN", speed=1.28,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'moses': 'am_eric'},
    chars={'henry': HENRY, 'moses': MOSES},
    beats=[
        dict(say="For a whole week, not one letter arrived in Sticky Town. Every mailbox was empty.", title="THE EMPTY MAILBOXES",
             bg="street_day", sfx=[("creak", 0.1, 0.6), ("boom", 0.6, 0.5)], shake=6, tension=2),
        dict(say=[('henry', "No letters? No cards? Somebody is taking our mail!")], bg="street_day",
             actors=[dict(c='henry', x=420, pose='scared', face='worried', s=1.2)], tension=1),
        dict(say="Only one neighbor walked past the mailboxes every night. Moses.", title="MEET MOSES",
             bg="rays", bgk=dict(col="#1a1a30", col2="#2a2a4a"),
             actors=[dict(c='moses', x=540, pose='wave', face='grin', s=1.2, pop=1)], sfx=[("boing", 0.2, 0.6)], tension=0),
        dict(say="That night, Henry hid behind a lamp. And there was Moses. With a big bag of letters.", title="CAUGHT!",
             bg="hall_out", dark_overlay=0.3, props=[("lamp_glow", 300, 1380, 0.8)],
             actors=[dict(c='henry', x=240, pose='shock', face='shock'), dict(c='moses', x=820, pose='hold', face='shock', dir=-1)],
             sfx=[("whoosh", 0.0, 0.6)], flash=True, shake=6, tension=2),
        dict(say=[('henry', "You took everybody's mail?"), ('moses', "I didn't take it. I'm adding to it. Look.")],
             bg="hall_out", dark_overlay=0.3, actors=[dict(c='henry', x=300, pose='angry', face='grumpy'), dict(c='moses', x=780, pose='give', face='smirk', dir=-1)], tension=1),
        dict(say="Inside the bag was a handwritten welcome letter for every neighbor. One hundred and sixty five letters.", title="165 LETTERS",
             bg="note", bgk=dict(lines=("Dear neighbor,", "Welcome to Sticky Town.", "We are glad you are here.", "Your friend, Moses")), sfx=[("ding", 1.8, 0.5)], tension=0, drop=True),
        dict(say=[('henry', "You wrote all of these?"), ('moses', "Everyone should get a letter that says, we're glad you're here.")],
             bg="living", actors=[dict(c='henry', x=300, pose='think', face='happy'), dict(c='moses', x=780, pose='give', face='happy', dir=-1)], tension=0),
        dict(say=[('henry', "And who writes to you?"), ('moses', "Nobody yet. That's okay.")],
             bg="living", actors=[dict(c='henry', x=300, pose='stand', face='sad'), dict(c='moses', x=780, pose='shrug', face='happy', dir=-1)], tension=1),
        dict(say="The next morning, Moses could not even open his mailbox. The whole town had written back.", title="DEAR MOSES",
             bg="street_day", props=[("sign", 540, 860, 0.8, dict(txt="THANK YOU MOSES", col="#ffe600"))],
             actors=[dict(c='henry', x=260, pose='cheer', face='grin'), dict(c='moses', x=800, pose='cry_happy', face='happy', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("ding", 3.0, 0.6)], tension=0),
        dict(say="Follow Sticky Town and comment your name. Your welcome letter is already written.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='moses', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
