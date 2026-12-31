# contact sheet: python tools/knock_preview.py <module> out.jpg [scale] [frame,frame..]   small, fast pictures of every shot
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + '/../pipeline', H + '/../episodes']
import engine as E, importlib, numpy as np, cairo; from PIL import Image
import town3d as T
k = float(sys.argv[3]) if len(sys.argv) > 3 else 0.33
class Small(T.GL):
    def __init__(s): super().__init__()
g = None
M = importlib.import_module(sys.argv[1]); st = M.STORY; b = st['beats'][0]; Z = [s[0] for s in M.SHOTS[1:]] + [M.END]
ts = [int(x) / 30 for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else [a + (z - a) * 0.6 for (a, _, _), z in zip(M.SHOTS, Z)]
W, H_ = E.W, E.H; w, h = int(W * k), int(H_ * k)
g = T.gl(); g.fbo = g.ctx.simple_framebuffer((w, h), components=4); g.set('res', (float(w), float(h)))
import moderngl
def render(sc, tt, _r=T.GL.render): 
    T.W, T.H = w, h
    try: im = _r(g, sc, tt)
    finally: T.W, T.H = W, H_
    return np.array(Image.fromarray(im).resize((W, H_), Image.BILINEAR))
g.render = render; out = []
for t in ts:
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H_); c = cairo.Context(s); T.draw_frame3d(c, st, b, t, M.END, t, {}); s.flush()
    a = np.ndarray((H_, W, 4), np.uint8, buffer=s.get_data())[:, :, 2::-1]; out.append(Image.fromarray(a.copy()).resize((270, 480), Image.LANCZOS))
n = 7; r = (len(out) + n - 1) // n; S = Image.new('RGB', (270 * n, 480 * r))
for i, q in enumerate(out): S.paste(q, (270 * (i % n), 480 * (i // n)))
S.save(sys.argv[2], quality=88); print(len(out), 'shots')
