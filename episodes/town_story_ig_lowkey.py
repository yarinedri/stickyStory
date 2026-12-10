# Sticky Town Stories (Instagram town) - resident "Low-key" (ig lowkeykaparatha), closed twist story, ~40s, regular 2D stickman
# Kind twist built on the name: Low-key helps everyone quietly, the town thanks him... quietly. Never at his expense.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
LOWKEY = {'acc': {'hair': '#5b3a29'}}
MAY = {'acc': {'hair': '#f1c40f'}}

STORY = dict(
    slug="town_ig_lowkey", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'lowkey': 'am_puck', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'lowkey': LOWKEY, 'may': MAY},
    beats=[
        dict(say=[('may', "Who keeps watering my flowers at night?")], title="WHO DID THIS?",
             bg="street_day", actors=[dict(c='may', x=540, pose='shrug', face='shock', s=1.2, pop=1)],
             sfx=[("boing", 0.2, 0.6)], tension=1),
        dict(say="In Sticky Town, someone was doing good things in secret. And nobody ever saw who.",
             title="A SECRET HELPER", bg="rays", bgk=dict(col="#14241a", col2="#22402c"),
             actors=[dict(c='may', x=540, pose='think', face='neutral', s=1.2)], tension=1),
        dict(say="Henry's broken fence? Fixed by morning. The lost dog? Back home, with a little bow.",
             bg="hall_out", props=[("door", 540, 1380, 1.0)],
             actors=[dict(c='henry', x=320, pose='shrug', face='shock')],
             sfx=[("ding", 1.4, 0.6), ("ding", 3.0, 0.6)], tension=1),
        dict(say="It was Low-key. He lived up to his name. He helped everyone, and never said a word.",
             title="MEET LOW-KEY", bg="living_night", dark_overlay=0.25,
             actors=[dict(c='lowkey', x=540, pose='think', face='grin', s=1.2)], tension=1),
        dict(say=[('lowkey', "Shh. Nobody needs to know it was me.")],
             bg="living_night", dark_overlay=0.25, actors=[dict(c='lowkey', x=540, pose='point', face='grin', s=1.1)], tension=2),
        dict(say="But one night, May stayed awake. And she saw him, watering her flowers.",
             title="CAUGHT!", bg="street_day",
             actors=[dict(c='may', x=300, pose='point', face='shock'), dict(c='lowkey', x=760, pose='freeze', face='shock', dir=-1)],
             sfx=[("whoosh", 0.4, 0.6)], tension=2),
        dict(say="The next evening, Henry asked Low-key to come to the park. Quietly.",
             bg="street_day", actors=[dict(c='henry', x=300, pose='wave', face='grin'), dict(c='lowkey', x=760, pose='shrug', face='worried', dir=-1)], tension=2),
        dict(say="The whole town was there. No music. No shouting. Just everyone, whispering one word. Thank you.",
             title="SURPRISE... QUIETLY", bg="party",
             props=[("banner", 540, 640, 0.9, dict(txt="thank you, low-key")), ("balloons", 180, 700, 1.0)],
             actors=[dict(c='henry', x=240, pose='wave', face='happy'), dict(c='lowkey', x=540, pose='freeze', face='shock'), dict(c='may', x=840, pose='wave', face='grin', dir=-1)],
             sfx=[("riser", 0.0, 0.4), ("ding", 2.4, 0.5)], flash=True, tension=0),
        dict(say=[('may', "We kept it low-key. Just for you."), ('lowkey', "Best party ever. Shh.")],
             bg="party", props=[("sign", 540, 860, 0.8, dict(txt="LOW-KEY'S HOUSE", col="#5b3a29"))],
             actors=[dict(c='may', x=300, pose='cheer', face='happy'), dict(c='lowkey', x=780, pose='cheer', face='grin', dir=-1)], tension=0),
        dict(say="Follow Sticky Town and comment your name to move in. Maybe Low-key will water your flowers too.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='lowkey', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
