# Sticky Town Stories (Instagram town) - resident Sophia (ig sophia142229) (closed twist story, ~40s, regular 2D stickman)
# Kind twist, never at Sophia's expense.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
SOPHIA = {'acc': {'hair': '#e84393'}}
LEO = {'acc': {'hair': '#2d3436'}}

STORY = dict(
    slug="town_ig_sophia", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'sophia': 'af_sarah', 'leo': 'am_puck'},
    chars={'henry': HENRY, 'sophia': SOPHIA, 'leo': LEO},
    beats=[
        dict(say="Every night at nine, a song floated over Sticky Town. Nobody knew where it came from.", title="THE NIGHT SONG",
             bg="living_night", sfx=[("whoosh", 0.4, 0.6)], tension=2),
        dict(say=[('henry', "Tonight I'm finding out who is singing. Whoever it is, they're amazing!")], bg="street_day",
             actors=[dict(c='henry', x=420, pose='point', face='grin', s=1.2)], tension=1),
        dict(say="Henry followed the music down the street, to the little house of Sophia.", title="MEET SOPHIA",
             bg="rays", bgk=dict(col="#2a0f22", col2="#4a1c3a"),
             actors=[dict(c='sophia', x=540, pose='wave', face='grin', s=1.2, pop=1)], sfx=[("boing", 0.2, 0.6)], tension=0),
        dict(say="He knocked. The singing stopped. The door opened just a little.", title="KNOCK KNOCK",
             bg="hall_out", dark_overlay=0.35, props=[("door", 540, 1380, 1.0)],
             actors=[dict(c='henry', x=260, pose='freeze', face='worried')],
             sfx=[("knock", 0.0, 0.6), ("creak", 1.4, 0.6)], tension=2),
        dict(say=[('sophia', "Oh no. Was I too loud? I'm so sorry, Henry.")],
             bg="hall_out", dark_overlay=0.35, actors=[dict(c='henry', x=300, pose='shrug', face='shock'), dict(c='sophia', x=780, pose='scared', face='worried', dir=-1)], tension=1),
        dict(say=[('henry', "Too loud? Why do you only sing at night?"), ('sophia', "Little Leo next door can't fall asleep. My song is the only thing that helps him.")],
             bg="living_night", actors=[dict(c='henry', x=300, pose='think', face='neutral'), dict(c='sophia', x=780, pose='point', face='smirk', dir=-1)], tension=1),
        dict(say="Henry had an idea. The next evening, he set up a tiny stage in the park.", title="THE IDEA",
             bg="street_day", sfx=[("whoosh", 0.6, 0.6), ("ding", 2.6, 0.6)],
             actors=[dict(c='henry', x=540, pose='cheer', face='happy')], tension=0),
        dict(say=[('leo', "Sophia! Everyone came to hear you!"), ('sophia', "All of them? For me?")],
             bg="party", props=[("banner", 540, 640, 0.9, dict(txt="SOPHIA SINGS TONIGHT")), ("balloons", 180, 700, 1.0)],
             actors=[dict(c='leo', x=300, pose='cheer', face='grin', s=0.8), dict(c='sophia', x=780, pose='freeze', face='shock', dir=-1)],
             sfx=[("riser", 0.0, 0.5), ("ding", 2.0, 0.6)], tension=0),
        dict(say="Sophia sang. The whole town listened. And halfway through the last song, little Leo fell fast asleep.", title="SOPHIA'S SONG",
             bg="party", props=[("sign", 540, 860, 0.8, dict(txt="SOPHIA'S STAGE", col="#e84393"))],
             actors=[dict(c='henry', x=280, pose='cheer', face='happy'), dict(c='sophia', x=800, pose='wave', face='happy', dir=-1)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. Sophia might sing your song next.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='sophia', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
