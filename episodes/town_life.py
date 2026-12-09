# Life in Sticky Town: townsfolk walking, a dog, kids at the school, people in the park, cars on the roads.
# The shader draws up to 6 extra stickmen, 8 cars and 4 dogs per frame (town3d.py: crowd / cars / dogs).
# Roads run along x = +-7, +-21 and z = 7, -7, -21; sidewalks are 5.15 m from a block centre.
import math
from town3d import stick3d

PARK = (14.0, 0.0)
SCHOOL = (-14.0, -14.0)
HALF = math.pi / 2

def _face(dx, dz): return math.atan2(dx, dz)

def _line(a, b, speed, tt, off=0.0):
    """Walk from a to b, then wrap around (a, b are (x, z))."""
    L = math.dist(a, b); u = ((speed * tt + off) % L) / L
    return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, _face(b[0] - a[0], b[1] - a[1])

def _circle(c, r, w, tt, off=0.0):
    a = w * tt + off
    x, z = c[0] + r * math.cos(a), c[1] + r * math.sin(a)
    s = 1 if w > 0 else -1
    return x, z, _face(-math.sin(a) * s, math.cos(a) * s)

def street(tt):
    """The road in front of Henry's house (z = 7): a man with his dog, a kid running, a woman on the other side."""
    x, z, f = _line((-26, 5.15), (26, 5.15), 1.3, tt, 18.0)
    kx, kz, kf = _line((26, 5.0), (-26, 5.0), 2.6, tt, 30.0)
    wx, wz, wf = _line((24, 8.85), (-24, 8.85), 1.2, tt, 20.0)
    crowd = [(stick3d(x, z, f, 'walk', tt), 1), (stick3d(kx, kz, kf, 'walk', tt * 1.5, s=0.68), 3),
             (stick3d(wx, wz, wf, 'walk', tt + 0.4), 5)]
    dogs = [(x + 1.0 * math.sin(f), z + 0.45, f, tt * 13)]
    return crowd, dogs

def park(tt):
    """People strolling around the fountain, a dog running circles."""
    crowd = []
    for i, (r, w, col) in enumerate(((3.9, 0.32, 2), (3.9, 0.32, 0), (5.2, -0.25, 4))):
        x, z, f = _circle(PARK, r, w, tt, i * 0.5 if i < 2 else 2.0)
        crowd.append((stick3d(x, z, f, 'walk', tt + i), col))
    dx, dz, df = _circle(PARK, 2.6, 1.3, tt, 1.0)
    return crowd, [(dx, dz, df, tt * 16)]

def school(tt):
    """Kids running and cheering in front of the school."""
    crowd = []
    for i, col in enumerate((0, 1, 3, 5)):
        x, z, f = _circle((SCHOOL[0] + 1.5, SCHOOL[1] + 6.8), 1.6 + 0.4 * i, 1.4 - 0.3 * i, tt, i * 1.6)
        crowd.append((stick3d(x, z, f, 'walk' if i != 2 else 'cheer', tt * 1.6 + i, s=0.66), col))
    return crowd, []

def cars(tt):
    out = []
    for i, (lane, ax, sgn, sp, off, col) in enumerate((
            (6.25, 'x', 1, 7.5, 0, 0), (7.75, 'x', -1, 6.5, 40, 1), (-7.75, 'x', -1, 7.0, 15, 2),
            (-7.7, 'z', 1, 6.0, 25, 3), (-6.3, 'z', -1, 7.0, 55, 0), (6.3, 'z', -1, 6.5, 70, 1))):
        v = -45 + (sp * tt + off) % 90
        v = v if sgn > 0 else -v
        if ax == 'x': out.append((v, lane, HALF * sgn, col))
        else: out.append((lane, v, 0.0 if sgn > 0 else math.pi, col))
    return out

AREAS = dict(street=street, park=park, school=school)

def alive(scene, *where):
    """Wrap a scene so the town is busy: townsfolk from the given areas (max 6), dogs and cars."""
    def f(bt, d, tt):
        s = scene(bt, d, tt)
        crowd, dogs = [], []
        for w in where:
            c, g = AREAS[w](tt); crowd += c; dogs += g
        s['crowd'] = crowd[:6]; s['dogs'] = dogs[:4]; s['cars'] = cars(tt)
        return s
    return f

def cut(*scenes):
    """Split one beat into quick cuts between scenes."""
    def f(bt, d, tt):
        n = len(scenes); k = min(n - 1, int(bt / (d / n)))
        return scenes[k](bt - k * d / n, d / n, tt)
    return f
