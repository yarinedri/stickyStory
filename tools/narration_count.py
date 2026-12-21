"""Puts today's real subscriber number into the story narration ("So right now, we're at ...").
python tools/narration_count.py <count> <day>   -> narration/story_day<day>.wav + .json   (run from the repo root)
Numbers 258-289 are recorded in narration/src/counts_258_289.mp3 (same voice). Another number needs a new recording."""
import sys, json, os, subprocess, numpy as np, soundfile as sf
n, day = int(sys.argv[1]), sys.argv[2]; SR = 48000
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout, '<f4').astype(float)
ones = ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']; tens = {5: 'fifty', 6: 'sixty', 7: 'seventy', 8: 'eighty'}
def rms(x, h=240): return np.sqrt(np.add.reduceat(x ** 2, np.arange(0, len(x), h)) / h)
def split(x):                            # the recording -> one clip per number
    e = rms(x) > 0.02; clips = []; i = 0; gap = int(0.16 * SR / 240)
    while i < len(e):
        if e[i]:
            j = i
            while j < len(e) and e[j:j + gap].any(): j += 1
            if (j - i) * 240 / SR > 0.3: clips.append((max(0, i * 240 - 960), min(len(x), j * 240 + 1440)))
            i = j
        else: i += 1
    return clips
c = load('narration/src/counts_258_289.mp3'); cl = split(c)
assert len(cl) == 32, f'expected 32 recorded numbers, found {len(cl)}'
if n == -1: print([round((b - a) / SR, 2) for a, b in cl]); sys.exit()
if n == 257:                             # the original recording already says 257
    subprocess.run([sys.executable, 'tools/narration_tighten.py', 'narration/src/story.mp3', 'narration/src/story_raw.json', f'narration/story_day{day}.wav', f'narration/story_day{day}.json', '1.07'], check=True); sys.exit()
assert 258 <= n <= 289, f'{n} is not recorded: record "Two ..." with the same voice, or leave the number out'
a, b = cl[n - 258]; clip = c[a:b]; x = load('narration/src/story.mp3'); W = json.load(open('narration/src/story_raw.json'))
flat = [w for ch in W for w in ch]; k = next(i for i in range(len(flat)) if [w[2] for w in flat[i:i + 3]] == ['two', 'fifty', 'seven.'])
t0, t1 = flat[k][0], flat[k + 2][1]; e = rms(x[int((t0 - .12) * SR):int((t0 + .12) * SR)]); p = int((t0 - .12) * SR) + int(np.argmin(np.convolve(e, np.ones(3) / 3, 'same')[1:-1]) + 1) * 240 + 120      # the quiet moment before the t of "two"
q = int((t1 + 0.03) * SR); lv = np.sqrt((x[p:q] ** 2).mean()) / np.sqrt((clip ** 2).mean()); clip = clip * min(1.6, max(0.6, lv)); f = 240; r = np.linspace(0, 1, f); clip[:f] *= r; clip[-f:] *= r[::-1]
y = np.r_[x[:p], clip, x[q:]]; d = (len(clip) - (q - p)) / SR; words = ['two', tens[n // 10 % 10]] + ([ones[n % 10] + '.'] if n % 10 else []); words[-1] = words[-1].rstrip('.') + '.'
s0 = p / SR + 0.02; L = len(clip) / SR - 0.05; wt = np.cumsum([0] + [len(w) + 2 for w in words]) / sum(len(w) + 2 for w in words); out = []
for ch in W:
    keep = [[w[0] + (d if w[0] > t1 - .01 else 0), w[1] + (d if w[0] > t1 - .01 else 0), w[2]] for w in ch if not t0 - .01 <= w[0] < t1 - .01]
    if keep: out.append(keep)
    if ch[-1][2] == 'seven.' and abs(ch[-1][1] - t1) < .01: out.append([[s0 + L * wt[i], s0 + L * wt[i + 1], w] for i, w in enumerate(words)])
os.makedirs('narration', exist_ok=True); sf.write('narration/_t.wav', y, SR); json.dump(out, open('narration/_t.json', 'w'))
subprocess.run([sys.executable, 'tools/narration_tighten.py', 'narration/_t.wav', 'narration/_t.json', f'narration/story_day{day}.wav', f'narration/story_day{day}.json', '1.07'], check=True); os.remove('narration/_t.wav'); os.remove('narration/_t.json')
print('ok', n, ' '.join(w[2] for ch in json.load(open(f'narration/story_day{day}.json')) for w in ch)[-330:-180])
