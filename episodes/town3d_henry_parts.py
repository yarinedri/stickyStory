# Pieces of the Henry growth episode that the 250 reveal reuses. The growth episode itself refuses to load at 250+, so its code is
# read up to the 'beats = [' line only.
import os, math, random
import engine as E
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'town3d_henry.py'), encoding='utf-8').read()
exec(compile(_src[:_src.index('\nbeats = [')], 'town3d_henry.py', 'exec'), globals())

_rng = random.Random(7)
CONF = [(_rng.uniform(0, E.W), _rng.uniform(-900, -40), _rng.uniform(-60, 60), _rng.uniform(380, 700), _rng.uniform(0, 6.28),
         _rng.choice(["#ffe600", "#ff4f7b", "#2f7cf6", "#27ae60", "#ff8a00", "#ffffff"]), _rng.uniform(12, 24)) for _ in range(170)]
def confetti(t0):
    def draw(c, sc, bt, tt):
        t = bt - t0
        if t < 0: return
        for x, y, vx, vy, ph, col, sz in CONF:
            px = x + vx * t + 30 * math.sin(t * 3 + ph); py = y + 500 + vy * t
            if py > E.H + 40: continue
            c.save(); c.translate(px, py); c.rotate(ph + t * 5)
            w = sz * abs(math.cos(t * 6 + ph)) + 3
            E.src(c, col); c.rectangle(-w / 2, -sz * 0.3, w, sz * 0.6); c.fill(); c.restore()
    return draw
