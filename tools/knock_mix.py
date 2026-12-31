# sound for "Three knocks": python tools/knock_mix.py <p1|p2> <folder with the mp3 effects> out.wav     voice + real recorded effects (Higgsfield library), nothing synthetic
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + '/../pipeline', H + '/../episodes']
import importlib, subprocess, numpy as np; from scipy.signal import butter, sosfilt
part, D, out = sys.argv[1:4]; M = importlib.import_module('town3d_knock_' + part); SR = 48000; N = int((M.END + 1.0) * SR); rnd = np.random.default_rng(3)
def load(n, af='anull'):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', n, '-af', af, '-ar', str(SR), '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(r, np.float32).reshape(-1, 2).astype(float).copy()
fx = lambda n: load(f'{D}/{n}.mp3')
def filt(y, f, kind): return sosfilt(butter(2, f, kind, fs=SR, output='sos'), y, axis=0)
def cut(y, a, z, fo=0.05): y = y[int(a * SR):int(z * SR)].copy(); m = min(len(y), int(fo * SR)); y[-m:] *= np.linspace(1, 0, m)[:, None]; return y / (np.abs(y).max() + 1e-9)
V = load(f'{H}/../narration/knock_{part}.wav', 'highpass=f=75,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=140:makeup=2,equalizer=f=3200:t=q:w=1.2:g=1.5,loudnorm=I=-16:TP=-2:LRA=9')
voice = np.zeros((N, 2)); i = int(M.LEAD * SR); voice[i:i + len(V)] = V[:N - i]
env = np.convolve(np.abs(voice[:, 0]), np.ones(9600) / 9600, 'same'); duck = (1 - 0.5 * np.clip(env / 0.05, 0, 1))[:, None]
bus = np.zeros((N, 2))
def put(y, t, g):
    i = int(t * SR); y = y[max(0, -i):]; i = max(0, i); n = min(len(y), N - i)
    if n > 0: bus[i:i + n] += y[:n] * g
S = {}; k = fx('knock'); S['knock'] = [cut(k, a, a + 0.19) for a in (0.0, 0.19, 0.39)]
for n, a, z, f in (('boom', 0.04, 3.4, 1.2), ('riser', 0.0, 3.2, 0.2), ('portal', 0.1, 5.2, 1.5), ('leaves', 0.0, 3.2, 0.8), ('switch', 0.12, 0.45, 0.1), ('shimmer', 0.0, 2.3, 0.4), ('steps', 1.2, 4.6, 0.3)):
    if os.path.exists(f'{D}/{n}.mp3'): S[n] = cut(fx(n), a, z, f)
S['hit'] = filt(S['boom'], 260, 'low'); S['hit'] /= np.abs(S['hit']).max()
G = dict(knock=0.62, boom=0.22, hit=0.42, riser=0.26, portal=0.26, leaves=0.2, wind=0.3, switch=0.5, shimmer=0.16, steps=0.22)
for n, t, g in M.CUES:
    if n == 'knock':
        ks = min([M.KS, getattr(M, 'KI', M.KS), getattr(M, 'K0', M.KS), getattr(M, 'K3', M.KS)], key=lambda q: abs(q[0] - t)); inside = part == 'p2' and abs(t - M.KI[0]) < 0.01
        for j, x in enumerate(ks):
            y = S['knock'][j % 3]
            if inside: y = filt(np.pad(y, ((0, 6000), (0, 0))), 1500, 'low'); y = y / np.abs(y).max()
            put(y, x - 0.012, G['knock'] * g * (1.0 if j else 0.92))
    elif n == 'pop' or n == 'wind': put(S.get('leaves', S['boom'] * 0), t, 0.25 * g)
    elif n == 'riser': put(S['riser'], t - 2.4 + (2.6 if t < 1 else 0), G[n] * g)      # its peak lands on the cut
    else: put(S[n], t, G[n] * g)
def bed(n, g):
    y = fx(n); y = y / (np.sqrt((y ** 2).mean()) + 1e-9); f = int(2 * SR); o = y.copy()
    while len(o) < N: a = o[-f:] * np.linspace(1, 0, f)[:, None] + y[:f] * np.linspace(0, 1, f)[:, None]; o = np.concatenate([o[:-f], a, y[f:]])
    return o[:N] * g
def when(mood):
    x = np.arange(N) / SR; w = np.zeros(N); E_ = [t for t, _ in M.MOOD[1:]] + [99]
    for (a, m), z in zip(M.MOOD, E_):
        if m == mood: w += np.clip((x - a) / 1.4 + (1 if a == 0 else 0), 0, 1) * np.clip((z - x) / 1.4 + 0.5, 0, 1)
    return np.clip(w, 0, 1)[:, None]
music = bed('dark', 0.040) * when('dark') + filt(bed('warm', 0.050), 90, 'high') * when('warm'); night = bed('night', 0.011)
if part == 'p2': x = np.arange(N) / SR; music *= (1 - np.clip((x - M.KI[0] + 0.15) / 0.12, 0, 1) * np.clip((M.at('because') - x) / 0.3, 0, 1))[:, None]     # silence for the knocks that should not be there
fade = np.clip((N - np.arange(N)) / (0.5 * SR), 0, 1)[:, None]; mix = (voice * 0.95 + bus + (music + night) * duck) * fade
import soundfile as sf; tmp = out + '.tmp.wav'; sf.write(tmp, mix * 0.6, SR, subtype='FLOAT')
def ln(extra): return subprocess.run(['ffmpeg', '-hide_banner', '-y', '-i', tmp, '-af', extra, '-ar', str(SR), out], capture_output=True, text=True, check=True).stderr
import json, re; j = json.loads(re.findall(r'\{[^{}]*\}', ln('loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json'))[-1])
gain = -14 - float(j['input_i']); ln(f'volume={gain:.2f}dB,alimiter=limit=0.8:attack=3:release=80:level=false'); os.remove(tmp)
rms = lambda y, a, z: 20 * np.log10(np.sqrt((y[int(a * SR):int(z * SR)] ** 2).mean()) + 1e-9)
print(part, 'voice', round(rms(voice, 0, M.END), 1), 'beds', round(rms((music + night) * duck, 0, M.END), 1), 'effects peak', round(np.abs(bus).max(), 2)); print(subprocess.run(['ffmpeg', '-hide_banner', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr[-420:])
