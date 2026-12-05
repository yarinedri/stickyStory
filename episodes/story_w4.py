# Week 4 series "3:07" - Sticky Town's new school clock stops at 3:07 every night. 7 parts, 17:00, 6.12-12.12.
# Each part ends on a cliffhanger (no A/B vote: the week is rendered in advance). Part 7 resolves it kindly.
from engine import *
import clock_lib as L
from clock_lib import HENRY, MILA, GUS, PIP

VOICES = {'n': 'bm_george', 'henry': 'am_michael', 'gus': 'bm_fable', 'mila': 'af_bella', 'pip': 'af_heart'}
CHARS = {'henry': HENRY, 'gus': GUS, 'mila': MILA, 'pip': PIP}
NEXT = "Follow, so you don't miss part {n}. Tomorrow at five."

def cta(n, q):
    return dict(say=f"{q} {NEXT.format(n=n)}", title=f"PART {n} TOMORROW", title_col="#ff3b3b", bg="tower_night",
                bgk=dict(light=True, shadow=True), tension=2, min=4.2, sfx=[("riser", 0.0, 0.5)])

def H(x, pose='stand', face='neutral', **k): return dict(c='henry', x=x, pose=pose, face=face, **k)
def G(x, pose='stand', face='neutral', **k): return dict(c='gus', x=x, pose=pose, face=face, dir=-1, **k)

EP = {}
EP[1] = [
    dict(say="Sticky Town just got a brand new school. With a beautiful clock tower.", title="THE NEW SCHOOL", bg="tower_day",
         bgk=dict(hh=9, mm=15), actors=[H(880, 'cheer', 'happy', s=0.7)], sfx=[("ding", 0.3, 0.5)], tension=0, cam=(1.0, 1.08, 540, 1000)),
    dict(say="But the next morning, the clock said... three oh seven.", title="3:07?!", bg="clock_close", bgk=dict(night=False),
         sfx=[("tick", 0.0, 0.6)], tension=2, cam=(1.0, 1.15, 540, 900)),
    dict(say=[('henry', "Gus! Your clock is broken!"), ('gus', "Impossible. I built it myself. It's perfect.")], bg="tower_day",
         bgk=dict(hh=3, mm=7), actors=[H(300, 'point', 'worried'), G(780, 'shrug', 'grumpy', s=1.05)], tension=1),
    dict(say="Gus, the old clockmaker, set it right. Nine fifteen. Perfect.", title="MEET GUS", bg="clock_shop",
         actors=[G(540, 'hold', 'smirk', s=1.2, pop=1)], sfx=[("click", 0.8, 0.5)], tension=0),
    dict(say="That night, Henry couldn't sleep. He watched the tower from his window.", bg="bedroom_night",
         props=[("bed", 540, 1540), ("clock", 880, 1350, 0.8, dict(txt="3:06"))],
         actors=[H(420, 'lie_up', 'sleepy', y=1520)], fg=[("blanket", 540, 1540)], tension=1, dark_overlay=0.15),
    dict(say="Three oh six...", title="3:06", bg="tower_night", bgk=dict(hh=3, mm=6), sfx=[("tick", 0.0, 0.5)], tension=2,
         cam=(1.0, 1.6, 540, 880)),
    dict(say="Three oh seven. The hands stopped. Again.", title="3:07", title_col="#ff3b3b", bg="clock_close",
         sfx=[("tick", 0.0, 0.5), ("boom", 1.4, 0.5)], shake=8, tension=3),
    dict(say="And then... a light turned on. Inside the tower.", title="SOMEONE IS INSIDE", bg="tower_night", bgk=dict(light=True),
         sfx=[("click", 0.6, 0.6), ("heartbeat", 1.0, 0.7)], tension=3, cam=(1.0, 1.35, 540, 900)),
    dict(say="But the tower door was locked. And only Gus had the key.", bg="tower_night", bgk=dict(light=True, shadow=True),
         actors=[H(200, 'scared', 'terrified', s=0.7)], tension=3),
    cta(2, "Who is in the tower?"),
]
EP[2] = [
    dict(say="Last time: the school clock stops at three oh seven every night. And someone is inside the tower.", title="PART 2",
         bg="tower_night", bgk=dict(light=True, shadow=True), tension=2, cam=(1.0, 1.2, 540, 900)),
    dict(say="Henry ran to the tower door and knocked.", bg="tower_night", bgk=dict(light=True),
         actors=[H(420, 'knock', 'worried', s=0.9)], sfx=[("knock", 0.6), ("knock", 1.3, 0.8)], tension=2),
    dict(say="No answer. But something slid out under the door. A note.", bg="tower_night", bgk=dict(light=True),
         actors=[H(380, 'shock', 'shock', s=0.9)], props=[("key", 540, GROUND - 10, 0.0)], sfx=[("whoosh", 0.8, 0.5)], shake=5, tension=3),
    dict(say="It said: Don't fix the clock.", title="DON'T FIX THE CLOCK", title_col="#ff3b3b", bg="note",
         bgk=dict(lines=["", "Don't fix", "the clock."]), sfx=[("heartbeat", 0.0, 0.8)], tension=3),
    dict(say="Henry called Gus.", bg="phone", bgk=dict(header="Gus", msgs=[("r", "Gus! Someone is in the tower!", 0.2), ("l", "Impossible. I'm at home. I have the only key.", 1.4)]),
         sfx=[("buzz", 0.4), ("buzz", 1.6)], tension=2, min=3.4),
    dict(say="Henry looked up. The shadow in the window... was looking right back at him.", title="IT'S WATCHING", bg="tower_night",
         bgk=dict(light=True, shadow=True), sfx=[("riser", 0.2, 0.6)], tension=3, cam=(1.0, 1.7, 540, 880)),
    dict(say="Then the light went out.", bg="tower_night", dark_overlay=0.35, sfx=[("click", 0.2, 0.6)], tension=3, cut_black=True),
    dict(say="In the morning, Henry found something on the steps. An old brass key. Not Gus's key. A much, much older one.",
         title="AN OLD KEY", bg="tower_day", bgk=dict(hh=3, mm=7), props=[("key", 620, GROUND - 30, 2.2, dict(pop=1, at=1.2))],
         actors=[H(380, 'think', 'worried')], sfx=[("ding", 1.2, 0.5)], tension=2),
    cta(3, "Whose key is it?"),
]
EP[3] = [
    dict(say="Last time: someone left an old brass key on the school steps.", title="PART 3", bg="tower_day", bgk=dict(hh=3, mm=7),
         props=[("key", 540, GROUND - 30, 2.2)], tension=1),
    dict(say="Henry showed it to Mila, the new teacher.", title="MEET MILA", bg="chalkboard", bgk=dict(lines=["Welcome to", "Sticky School!"]),
         actors=[H(300, 'hold', 'worried', acc={'hold': 'key'}), dict(c='mila', x=780, pose='think', face='neutral', dir=-1)], tension=1),
    dict(say=[('mila', "I've seen that key before. In the town archive. There's a box there nobody could ever open.")], bg="chalkboard",
         bgk=dict(lines=["Welcome to", "Sticky School!"]), actors=[dict(c='mila', x=540, pose='point', face='worried', s=1.15)], tension=2),
    dict(say="The key fit. Click.", title="CLICK.", bg="box_open", sfx=[("click", 0.4, 0.7), ("riser", 0.6, 0.5)], tension=3, min=2.4),
    dict(say="Inside was a photo of Sticky Town. Before Sticky Town even existed. An empty field. And one clock tower.",
         title="1907", bg="old_photo", sfx=[("whoosh", 0.1, 0.4)], tension=2, cam=(1.0, 1.1, 540, 900)),
    dict(say="Henry looked closer. The clock in the photo said... three oh seven.", title="3:07", title_col="#ff3b3b", bg="old_photo",
         cam=(1.4, 3.0, 540, 750), sfx=[("heartbeat", 0.2, 0.8)], tension=3),
    dict(say=[('henry', "Someone built a clock here over a hundred years ago?"), ('mila', "And it stopped at the exact same minute.")],
         bg="chalkboard", bgk=dict(lines=["3:07"]), actors=[H(300, 'shock', 'shock'), dict(c='mila', x=780, pose='scared', face='scared', dir=-1)], tension=3),
    cta(4, "Who built the first clock?"),
]
EP[4] = [
    dict(say="Last time: a photo from nineteen oh seven. A clock tower, stopped at three oh seven.", title="PART 4", bg="old_photo", tension=2),
    dict(say="Henry took the photo to Gus.", bg="clock_shop", actors=[H(300, 'give', 'worried'), G(780, 'stand', 'neutral')], tension=1),
    dict(say=[('gus', "Where did you find this? That's my grandfather's tower. He was the first clockmaker in this town.")],
         title="GUS'S GRANDFATHER", bg="clock_shop", actors=[G(540, 'sad', 'sad', s=1.2)], tension=1, drop=True),
    dict(say=[('gus', "Every clock he ever built stopped at three oh seven. Nobody ever knew why.")], bg="clock_shop",
         actors=[G(540, 'shrug', 'worried', s=1.2)], tension=2),
    dict(say=[('henry', "Then who is stopping YOUR clock?")], bg="clock_shop", actors=[H(300, 'point', 'worried'), G(780, 'shrug', 'worried')], tension=2),
    dict(say="That night, Henry stayed in the shop. At three oh seven... every clock in the shop stopped at once.",
         title="EVERY CLOCK STOPPED", bg="clock_shop", dark_overlay=0.4, actors=[H(540, 'scared', 'terrified', s=1.1)],
         sfx=[("tick", 0.0, 0.7), ("boom", 2.6, 0.5)], shake=6, tension=3),
    dict(say="And outside the window, a small shadow ran past.", title="WHO WAS THAT?", bg="store_night_window",
         props=[("shadowman", lambda bt: 1100 - 700 * min(1, bt / 1.4), GROUND - 80, 0.55)], sfx=[("whoosh", 0.2, 0.7)], tension=3),
    cta(5, "Who is the little shadow?"),
]
EP[5] = [
    dict(say="Last time: every clock stopped at three oh seven, and a small shadow ran past the window.", title="PART 5",
         bg="store_night_window", props=[("shadowman", 760, GROUND - 80, 0.55)], tension=2),
    dict(say="Henry chased it through the streets.", title="CHASE!", bg="hall_out", dark_overlay=0.45,
         props=[("lamp_glow", 300, 1380, 0.8), ("lamp_glow", 780, 1380, 0.8)],
         actors=[H(0, 'run', 'shock', walk=(-100, 1200, 0.0, 2.2), walk_pose='run')], sfx=[("whoosh", 0.3, 0.6)], tension=3),
    dict(say="Into the new park. Past the fountain...", bg="park_night",
         actors=[H(0, 'run', 'worried', walk=(1200, -100, 0.0, 2.0), walk_pose='run', dir=-1)], tension=3),
    dict(say="And then it was gone.", title="GONE.", bg="park_night", actors=[H(300, 'think', 'worried')], tension=2),
    dict(say="But it left something behind. Small, wet footprints. Someone had stepped in the fountain.", title="FOOTPRINTS",
         bg="park_night", bgk=dict(steps=7), actors=[H(260, 'point', 'shock')], sfx=[("ding", 0.4, 0.4)], tension=2),
    dict(say="Henry followed them. They didn't lead to a house.", bg="park_night", bgk=dict(steps=7),
         actors=[H(0, 'walk', 'worried', walk=(200, 1100, 0.2, 2.6))], tension=2),
    dict(say="They led straight to the school. And in one classroom, a light was on.", title="THE CLASSROOM", bg="tower_night",
         bgk=dict(lit=[(60, 1, 1)]), sfx=[("riser", 0.4, 0.6)], tension=3, cam=(1.0, 1.25, 300, 1100)),
    cta(6, "Who is in the classroom?"),
]
EP[6] = [
    dict(say="Last time: wet footprints led Henry to the school. One classroom light was on.", title="PART 6", bg="tower_night",
         bgk=dict(lit=[(60, 1, 1)]), tension=2),
    dict(say="Henry tiptoed down the dark hallway.", bg="hall_dark", actors=[H(0, 'walk', 'worried', walk=(150, 600, 0.0, 2.4))],
         sfx=[("creak", 0.6, 0.6)], tension=3),
    dict(say="On the board, someone had written...", bg="chalkboard", bgk=dict(lines=["3:07", "the minute it", "all began"], cps=14),
         sfx=[("type", 0.2, 0.4)], tension=3, min=3.4),
    dict(say="And behind the teacher's desk... a little girl.", title="PIP", bg="chalkboard", bgk=dict(lines=["3:07", "the minute it", "all began"], cps=99),
         actors=[dict(c='pip', x=720, pose='scared', face='scared', dir=-1, pop=1, at=0.8), H(300, 'shock', 'shock')],
         sfx=[("pop", 0.8, 0.6)], shake=5, tension=3),
    dict(say=[('pip', "Please don't tell Grandpa Gus you saw me!")], bg="chalkboard", bgk=dict(lines=["3:07"], cps=99),
         actors=[dict(c='pip', x=540, pose='give', face='worried', s=1.3)], tension=2),
    dict(say=[('henry', "You're the one stopping the clock?"), ('pip', "No. I'm the one keeping the secret.")], title="THE SECRET",
         bg="chalkboard", bgk=dict(lines=["3:07"], cps=99), actors=[H(300, 'point', 'worried'), dict(c='pip', x=760, pose='shrug', face='smirk', dir=-1)], tension=2),
    dict(say="Then they heard footsteps. Up in the tower. Someone else was there.", title="SOMEONE ELSE", bg="tower_night",
         bgk=dict(light=True, shadow=True), sfx=[("knock", 0.3, 0.4), ("knock", 0.8, 0.4), ("heartbeat", 1.2, 0.7)], tension=3, cam=(1.0, 1.5, 540, 880)),
    cta(7, "Who is in the tower? The final part is"),
]
EP[7] = [
    dict(say="Last time: Pip knows the secret of the clock. And someone is up in the tower.", title="FINAL PART", bg="tower_night",
         bgk=dict(light=True, shadow=True), tension=2),
    dict(say="Henry and Pip climbed the tower stairs.", bg="hall_dark",
         actors=[H(0, 'walk', 'worried', walk=(100, 520, 0.0, 2.2)), dict(c='pip', x=0, pose='walk', face='worried', walk=(-60, 360, 0.0, 2.2))],
         sfx=[("creak", 0.4, 0.5), ("creak", 1.4, 0.5)], tension=3),
    dict(say="And there, at three oh seven, holding the clock still... was Gus.", title="GUS?!", bg="clock_close",
         actors=[G(540, 'hold', 'shock', s=1.1)], sfx=[("boom", 1.8, 0.5)], shake=6, tension=3),
    dict(say=[('gus', "You caught me."), ('henry', "Why would you stop your own clock?")], bg="clock_close",
         actors=[H(300, 'shrug', 'worried'), G(780, 'sad', 'happy')], tension=1, drop=True),
    dict(say=[('gus', "Because at three oh seven, the whole town is asleep. It's the only minute I can work in secret.")],
         bg="clock_shop", actors=[G(540, 'think', 'smirk', s=1.2)], tension=1),
    dict(say="Every night, Gus added one tiny figure to the clock. One for every new neighbor in Sticky Town.", title="ONE FOR EVERY NEIGHBOR",
         bg="clock_shop", actors=[G(380, 'hold', 'happy'), dict(c='pip', x=720, pose='cheer', face='happy', dir=-1)], sfx=[("ding", 0.5, 0.5)], tension=0),
    dict(say=[('pip', "My great great grandpa started it in nineteen oh seven. Grandpa just kept it going.")], bg="old_photo", tension=0),
    dict(say="The next day at noon, the clock rang. And a parade of tiny neighbors marched around it.", title="THE TOWN CLOCK",
         bg="parade", bgk=dict(n=28), sfx=[("ding", 0.2, 0.7), ("ding", 0.9, 0.6), ("ding", 1.6, 0.5)], tension=0, min=4.0),
    dict(say="And if you follow Sticky Town, there's a tiny figure waiting for you too.", title="FOLLOW TO JOIN THE CLOCK", bg="parade",
         bgk=dict(n=36), actors=[H(540, 'wave', 'happy', s=0.8)], tension=0, post=1.0, min=4.2),
]

def ep(n):
    return dict(slug=f"clock307_e{n}", mood="warm" if n == 7 else "thriller", tag=f"3:07 · PART {n}", speed=1.08,
                voices=VOICES, chars=CHARS, beats=EP[n])
