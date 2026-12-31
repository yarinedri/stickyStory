# picture only, in resumable pieces: python tools/chunk_render.py <module> <folder> [piece seconds]   (finished pieces are skipped on a second run)
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + '/../pipeline', H + '/../episodes']
import json, subprocess, importlib, cairo, time, engine as E, town3d as T
M = importlib.import_module(sys.argv[1]); D = os.path.abspath(sys.argv[2]); os.makedirs(D, exist_ok=True); N = int(float(sys.argv[3] if len(sys.argv) > 3 else 5) * E.FPS)
st = M.STORY; b = st['beats'][0]; na = st['narration']; lead = na.get('lead', 0.15); import wave
w = wave.open(na['wav']); dur = lead + w.getnframes() / w.getframerate() + na.get('tail', 0.8); total = dur + st.get('tail', 0.6); nf = int(total * E.FPS); caps = []
for ch in json.load(open(na['json'], encoding='utf-8')):
    for j, (a, z, _) in enumerate(ch): caps.append([a + lead, z + lead, [q[2].upper() for q in ch], j])
for i, q in enumerate(caps): q.append(min(caps[i + 1][0] if i + 1 < len(caps) else total, q[1] + 0.35))
json.dump(dict(total=total, frames=nf), open(D + '/info.json', 'w')); print('frames', nf, 'seconds', round(total, 2), flush=True)
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, E.W, E.H); c = cairo.Context(surf)
for k in range(0, nf, N):
    out = f'{D}/{k // N:03d}.mp4'
    if os.path.exists(out): continue
    t0 = time.time(); p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{E.W}x{E.H}', '-r', str(E.FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', out + '.part.mp4'], stdin=subprocess.PIPE)
    for f in range(k, min(nf, k + N)):
        tt = f / E.FPS; T.draw_frame3d(c, st, b, tt, dur, tt, {}); cap = None
        for q in caps:
            if q[0] <= tt < q[4]: cap = q
        if cap: E.draw_caption(c, cap[2], cap[3], tt - cap[0], y=b.get('cap_y', 1730))
        E.rrect(c, 40, 92, 330, 56, 14); E.src(c, (0.05, 0.05, 0.07, 0.85)); c.fill(); E.text(c, st.get('tag', 'STICKY TOWN'), 205, 120, 30, "#ffffff"); E.rect(c, 0, 0, E.W, 14, (0, 0, 0, 0.5)); E.rect(c, 0, 0, E.W * tt / total, 14, "#ffe600")
        surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); assert p.wait() == 0; os.replace(out + '.part.mp4', out); print(k // N, 'of', (nf - 1) // N, round(time.time() - t0), 's', flush=True)
print('DONE', flush=True)
