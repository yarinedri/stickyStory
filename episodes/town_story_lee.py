# Sticky Town Stories #3 - resident LeeKerr-yl9dc (closed twist story, ~40s, regular 2D stickman)
# Inspired by Lee's real comment on day 1: "You need 1,800 people".
from engine import *

HENRY = {'acc': {'cap': '#f28c28'}}
LEE = {'acc': {'hair': '#3fbf6b', 'glasses': 1}}

PLATES = [("plate", x, 1188, 0.85) for x in (250, 395, 540, 685, 830)]
STACKS = [("plate", x, 1188 - 22 * k, 0.85) for x in (395, 685) for k in range(1, 9)]

STORY = dict(
    slug="town_lee", mood="comedy", tag="STICKY TOWN", speed=1.12,
    voices={'n': 'bm_george', 'henry': 'am_michael', 'lee': 'am_liam'},
    pron={'LeeKerr-yl9dc': 'Lee Kerr', '1,800': 'eighteen hundred', '#16': 'sixteen'},
    chars={'henry': HENRY, 'lee': LEE},
    beats=[
        dict(say="Lee Kerr moved into Sticky Town with one strange habit.", title="MEET LEE",
             bg="rays", bgk=dict(col="#0f2a1a", col2="#174028"),
             actors=[dict(c='lee', x=540, pose='wave', face='grin', s=1.2, pop=1)], sfx=[("boing", 0.2, 0.6)], tension=0),
        dict(say="He counts. Every house. Every window. Every neighbor.", title="HE COUNTS EVERYTHING",
             bg="street_day", actors=[dict(c='lee', x=360, pose='walk', face='neutral')],
             sfx=[("tick", 0.3, 0.6), ("tick", 1.0, 0.6), ("tick", 1.7, 0.6)], tension=1),
        dict(say=[('lee', "Fifteen. Only fifteen. We need 1,800.")], bg="street_day",
             actors=[dict(c='lee', x=540, pose='think', face='worried', s=1.25, y=1680)], tension=1, cam=(1.1, 1.2, 540, 1100)),
        dict(say=[('henry', "Eighteen hundred? What is he planning?")], bg="living",
             actors=[dict(c='henry', x=540, pose='think', face='worried', s=1.2)], tension=2),
        dict(say="That night, Henry followed him. Into the old diner.", title="WHERE IS HE GOING?",
             bg="hall_out", dark_overlay=0.4, props=[("sign", 640, 760, 1.0, dict(txt="DINER"))],
             actors=[dict(c='henry', x=330, pose='walk', face='worried')], sfx=[("creak", 1.2, 0.6)], tension=2),
        dict(say="Inside. Plates. Hundreds of plates. Stacked to the ceiling.", title="HUNDREDS OF PLATES", title_col="#ffe600",
             bg="diner", props=[("table", 540, 1420, 1.2, dict(w=700))] + PLATES + STACKS,
             actors=[dict(c='henry', x=220, pose='shock', face='shock'), dict(c='lee', x=860, pose='hold', face='shock', dir=-1)],
             sfx=[("door", 0.0), ("whoosh", 1.0, 0.6)], flash=True, shake=6, tension=2),
        dict(say=[('lee', "Oh. You found my table.")], bg="diner",
             props=[("table", 540, 1420, 1.2, dict(w=700))] + PLATES,
             actors=[dict(c='lee', x=620, pose='shrug', face='smirk', s=1.3, y=1700, dir=-1)], tension=1, cam=(1.15, 1.25, 600, 1100)),
        dict(say="Lee is building one long table. One seat and one plate for every person who moves into Sticky Town.",
             title="A SEAT FOR EVERYONE", bg="diner", props=[("table", 540, 1420, 1.2, dict(w=700))] + PLATES,
             actors=[dict(c='henry', x=220, pose='stand', face='happy'), dict(c='lee', x=860, pose='give', face='happy', dir=-1)],
             sfx=[("ding", 0.4, 0.5)], tension=0, drop=True),
        dict(say=[('henry', "But why 1,800?"), ('lee', "So one day, the whole town eats together. And nobody eats alone.")],
             bg="diner", props=[("table", 540, 1420, 1.2, dict(w=700))] + PLATES,
             actors=[dict(c='henry', x=300, pose='think', face='neutral'), dict(c='lee', x=780, pose='point', face='grin', dir=-1)], tension=0),
        dict(say="He set down plate number sixteen. Its seat is still empty. Still waiting.", title="PLATE #16",
             bg="diner", props=[("table", 540, 1420, 1.2, dict(w=700)), ("lamp_glow", 540, 1150, 0.8), ("plate", 540, 1188, 1.3)],
             actors=[dict(c='lee', x=780, pose='point', face='happy', dir=-1)], sfx=[("riser", 0.0, 0.5), ("ding", 1.6, 0.6)], tension=2),
        dict(say="Follow Sticky Town and comment your name. Your plate is already on the table.",
             title="COMMENT YOUR NAME", bg="rays", bgk=dict(col="#0e1626", col2="#16233a"),
             actors=[dict(c='henry', x=360, pose='wave', face='happy'), dict(c='lee', x=720, pose='cheer', face='grin', dir=-1)],
             post=1.2, min=4.0),
    ])
