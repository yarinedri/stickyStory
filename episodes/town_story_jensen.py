# Sticky Town Stories (YouTube town) - resident JensenAshley-n2b, "Jensen" (closed twist story, ~40s, regular 2D stickman)
# Kind twist: Jensen waits at the bus stop every single night but never gets on a bus. Nobody was there when Jensen arrived in
# town... so Jensen makes sure that nobody else ever arrives alone.
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
JEN = {'acc': {'hair': '#5a3a1e'}}

STORY = dict(
    slug="town_jensen", mood="comedy", tag="STICKY TOWN", speed=1.36,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'jen': 'am_liam', 'may': 'af_sarah'},
    chars={'henry': HENRY, 'jen': JEN, 'may': {'acc': {'hair': '#c0392b'}}},
    beats=[
        dict(say=[('henry', "You missed the bus again?!")], title="AGAIN?!",
             bg="street_day", actors=[dict(c='henry', x=540, pose='point', face='shock', s=1.2, pop=1)],
             sfx=[("boom", 0.1, 0.6)], tension=1),
        dict(say="This is Jensen. Every night, Jensen waits at the bus stop. And never gets on a bus.",
             title="MEET JENSEN", bg="rays", bgk=dict(col="#10242a", col2="#1b3a44"),
             actors=[dict(c='jen', x=540, pose='wave', face='smirk', s=1.2)], sfx=[("ding", 2.0, 0.4)], tension=1),
        dict(say=[('henry', "So where are you going?"), ('jen', "Nowhere. I'm just waiting.")], title="NOWHERE?",
             bg="street_day", dark_overlay=0.35, actors=[dict(c='henry', x=300, pose='shrug', face='worried'), dict(c='jen', x=760, pose='shrug', face='smirk', dir=-1)],
             sfx=[("boing", 1.6, 0.5)], tension=1),
        dict(say="Rain. Wind. Midnight. Jensen was always there. So one night, Henry hid behind the bench to find out why.",
             title="STAKEOUT", bg="hall_dark", actors=[dict(c='henry', x=540, pose='scared', face='worried', s=1.15)],
             sfx=[("heartbeat", 0.8, 0.7)], tension=2),
        dict(say="The last bus stopped. The door opened. And somebody stepped out, all alone, with one little bag.",
             title="THE LAST BUS", bg="hall_dark", actors=[dict(c='may', x=540, pose='sad', face='worried', s=0.9)],
             sfx=[("door", 1.0, 0.6), ("boom", 1.6, 0.4)], tension=2),
        dict(say=[('jen', "Hi! Welcome to Sticky Town!"), ('may', "You waited... for me?")], title="FOR ME?",
             bg="street_day", actors=[dict(c='jen', x=300, pose='wave', face='happy'), dict(c='may', x=760, pose='shock', face='happy', s=0.85, dir=-1)],
             flash=True, sfx=[("ding", 0.2, 0.6)], tension=0),
        dict(say="See, the night Jensen moved here, nobody was at the bus stop. Nobody at all.",
             title="NOBODY CAME", bg="rays", bgk=dict(col="#1a1030", col2="#2c1c48"),
             actors=[dict(c='jen', x=540, pose='sad', face='worried', s=1.15)], tension=0),
        dict(say=[('jen', "So now, nobody arrives alone.")], title="NOBODY ARRIVES ALONE", bg="rays", bgk=dict(col="#4a3a08", col2="#6b5510"),
             actors=[dict(c='jen', x=540, pose='think', face='happy', s=1.15)], sfx=[("ding", 0.6, 0.5)], tension=0),
        dict(say=[('n', "The next night, Jensen walked to the bus stop. And the whole town was already waiting there."), ('henry', "Welcome home, Jensen!")],
             title="THE WHOLE TOWN", bg="party", bgk=dict(banner="WELCOME JENSEN"), props=[("balloons", 180, 700, 1.0)],
             actors=[dict(c='jen', x=300, pose='cry_happy', face='happy'), dict(c='henry', x=760, pose='cheer', face='grin', dir=-1)],
             sfx=[("pop", 0.5, 0.5), ("ding", 3.4, 0.6)], tension=0),
        dict(say="Subscribe to Sticky Town and comment your name to move in. We'll be waiting for you.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='jen', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
