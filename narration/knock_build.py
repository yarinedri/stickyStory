# "Three knocks" part 1 + 2 (2026-12-31): tighten the pauses, insert the second voice, leave room for the knocks.
# python knock_build.py [folder with p1 p2 ig1 ig2 ig3 .wav]  -> knock_p1/p2 .wav + .json + _marks.json. Without the folder: silent stand-in for previews.
import json, os, re, subprocess, sys, wave
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000; TEMPO = 1.07
D = json.load(open(os.path.join(H, 'src', 'three_knocks_raw.json'), encoding='utf-8')); SRC = sys.argv[1] if len(sys.argv) > 1 else None
def load(n, dur):
    if not SRC: return None
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(SRC, n + '.wav'), '-ar', str(SR), '-ac', '1', '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.int16) / 32768.0
def lev(y, tgt=0.11):                       # same loudness for both voices
    a = np.abs(y); v = y[a > 0.02]; return np.clip(y * tgt / (np.sqrt((v ** 2).mean()) + 1e-9), -0.97, 0.97)
IG = dict(ig1=(0.0, 1.75), ig2=(0.0, 4.25), ig3=(0.0, 2.0))
for part in ('p1', 'p2'):
    d = D[part]; words = d['words']; dur = d['dur']; y = load(part, dur); y = lev(y) if y is not None else None
    cuts = []; ins = {i: (n, k) for i, n, k in d['ins']}      # silence index -> (what, seconds)
    pieces, cur, t = [], 0.0, 0.0; mp = []; marks = {}; extra = []
    for i, (a, z) in enumerate(d['sil']):
        g = z - a; keep = min(g, max(0.10, min(0.34, g * 0.42)))
        pieces.append(('v', cur, a + keep / 2)); mp.append((cur, a + keep / 2, t)); t += a + keep / 2 - cur
        if i in ins:
            n, k = ins[i]
            if n.startswith('ig'):
                k = IG[n][1]; pieces.append(('g', 0.12, 0)); t += 0.12; marks[n] = [t, t + k]; pieces.append(('ig', n, k)); extra += [(t + p, t + q, w) for p, q, w in D[n]]; t += k; pieces.append(('g', 0.22, 0)); t += 0.22
            else: marks[n] = [t, t + k]; pieces.append(('g', k, 0)); t += k
        cur = z - keep / 2
    pieces.append(('v', cur, dur)); mp.append((cur, dur, t)); t += dur - cur
    def T(x):
        for a, z, s in mp:
            if x <= z: return s + max(0.0, x - a)
        return t
    W = sorted([(T(a + 0.01), T(z), w) for a, z, w in words] + extra); f = 1 / TEMPO
    W = [[round(a * f, 3), round(z * f, 3), w] for a, z, w in W]
    for i in range(len(W) - 1): W[i][1] = round(max(W[i][0] + 0.05, min(W[i][1], W[i + 1][0])), 3)
    ch, c = [], []
    for w in W:
        c.append(w)
        if len(c) >= 3 or re.search(r'[.,!?:]$', w[2]): ch.append(c); c = []
    if c: ch.append(c)
    json.dump(ch, open(os.path.join(H, f'knock_{part}.json'), 'w'), ensure_ascii=False); json.dump({k: [round(q * f, 3) for q in v] for k, v in marks.items()}, open(os.path.join(H, f'knock_{part}_marks.json'), 'w'))
    if y is not None:
        def fade(x, n=240): x = x.copy(); m = min(n, len(x) // 2); r = np.linspace(0, 1, m); x[:m] *= r; x[-m:] *= r[::-1]; return x
        o = [fade(y[int(p[1] * SR):int(p[2] * SR)]) if p[0] == 'v' else np.zeros(int(p[1] * SR)) if p[0] == 'g' else fade(np.pad(lev(load(p[1], 0), 0.10), (0, SR))[:int(p[2] * SR)], 960) for p in pieces]; o = np.concatenate(o)
    else:
        o = np.zeros(int(t * SR)); x = np.arange(len(o)) / SR
        for a, z, _ in W: m = (x >= a * TEMPO) & (x < z * TEMPO); o[m] = 0.25 * np.sin(2 * np.pi * 170 * x[m]) * np.abs(np.sin(2 * np.pi * 4 * x[m]))
    raw = (o * 32767).astype(np.int16).tobytes()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'atempo={TEMPO}', '-ar', str(SR), '-ac', '1', '-c:a', 'pcm_s16le', os.path.join(H, f'knock_{part}.wav')], input=raw, check=True)
    print(part, 'seconds', round(t * f, 2), marks)
