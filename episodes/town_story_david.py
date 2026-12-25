# Sticky Town Stories (YouTube town) - resident DavidWeber-d2o, "David" (closed twist story, ~40s, regular 2D stickman)
# David asked for a tiny bakery. Kind twist: the bakery is always closed and nobody ever sees any bread... because David bakes all
# night and leaves warm bread at the door of everyone who had a bad day.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
DAV = {'acc': {'hair': '#3b2a1a'}}

STORY = dict(
    slug="town_david", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'dav': 'am_liam', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'dav': DAV, 'may': {'acc': {'hair': '#c0392b'}}},
    beats=[
        dict(say="In this town, every new subscriber adds a house.", title="1 SUBSCRIBER = 1 HOUSE", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=540, pose='wave', face='happy', s=1.2, pop=1)], sfx=[("pop", 0.2, 0.5)], tension=0),
        dict(say=[('henry', "This bakery is never open!")], title="NEVER OPEN!",
             bg="street_day", actors=[dict(c='henry', x=540, pose='point', face='shock', s=1.2, pop=1)],
             sfx=[("boom", 0.1, 0.6)], tension=1),
        dict(say="This is David. David has the tiniest bakery in Sticky Town. And nobody has ever bought anything there.",
             title="MEET DAVID", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='dav', x=540, pose='wave', face='smirk', s=1.2)], sfx=[("ding", 2.0, 0.4)], tension=1),
        dict(say=[('henry', "David, where is all the bread?"), ('dav', "Sold out. Sorry!")], title="SOLD OUT?",
             bg="street_day", actors=[dict(c='henry', x=300, pose='shrug', face='worried'), dict(c='dav', x=760, pose='shrug', face='smirk', dir=-1)],
             sfx=[("boing", 1.8, 0.5)], tension=1),
        dict(say="But every night, the light in the bakery was on. Until morning. So Henry followed David into the dark.",
             title="EVERY NIGHT", bg="hall_dark", actors=[dict(c='henry', x=540, pose='scared', face='worried', s=1.15)],
             sfx=[("heartbeat", 0.8, 0.7)], tension=2),
        dict(say="David stopped at a door. Put something down. Knocked twice. And ran.",
             title="KNOCK KNOCK, RUN", bg="hall_dark", props=[("door", 760, 1540, 1.0)], actors=[dict(c='dav', x=360, pose='give', face='worried', s=1.1)],
             sfx=[("knock", 1.6, 0.8), ("whoosh", 2.6, 0.5)], tension=2),
        dict(say=[('may', "Warm bread? Who knew that I had a bad day?")], title="WARM BREAD?",
             bg="hall_out", actors=[dict(c='may', x=540, pose='hold', face='happy', s=1.0, pop=1)],
             flash=True, sfx=[("ding", 0.2, 0.6)], tension=0),
        dict(say="And then Henry got it. David sees who walks home sad. And David bakes for them, all night long.",
             title="THE SECRET BAKER", bg="rays", bgk=dict(col="#4a3a08", col2="#6b5510"),
             actors=[dict(c='dav', x=540, pose='hold', face='happy', s=1.15)], sfx=[("ding", 0.6, 0.5)], tension=0),
        dict(say=[('henry', "Why didn't you just tell us?"), ('dav', "Then it wouldn't be a surprise.")], title="A SURPRISE",
             bg="street_day", actors=[dict(c='henry', x=300, pose='shrug', face='happy'), dict(c='dav', x=760, pose='think', face='happy', dir=-1)], tension=0),
        dict(say=[('n', "The next morning, there was a knock on David's door. And the whole town had baked one giant cake."), ('henry', "Surprise, David!")],
             title="SURPRISE!", bg="party", bgk=dict(banner="THANK YOU DAVID"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='dav', x=300, pose='cry_happy', face='happy'), dict(c='henry', x=760, pose='cheer', face='grin', dir=-1)],
             sfx=[("knock", 0.9, 0.6), ("pop", 3.0, 0.5), ("ding", 4.2, 0.6)], tension=0),
        dict(say="Subscribe to Sticky Town and comment your name to move in. We'll save you a slice.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='dav', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
