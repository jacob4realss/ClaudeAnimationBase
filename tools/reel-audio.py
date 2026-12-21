"""Score, sound effects and voice mix for the two Doom reels. Everything but the voice is synthesised here.
   python3 tools/reel-audio.py   ->  out/<reel>.wav for every reel, or only the ones named   (voice: assets/reels/<reel>.wav)"""
import subprocess, numpy as np
SR = 48000; rng = np.random.default_rng(7)
tt = lambda d: np.arange(int(d * SR)) / SR
env = lambda d, a, k: np.minimum(1, tt(d) / a) * np.exp(-tt(d) * k)
def band(x, lo, hi):
    f = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); f *= 1 / (1 + (lo / np.maximum(q, 1)) ** 4) / (1 + (q / hi) ** 4); return np.fft.irfft(f, len(x))
noise = lambda d: rng.standard_normal(int(d * SR))
sweep = lambda d, f0, f1: np.sin(2 * np.pi * np.cumsum(f0 * (f1 / f0) ** (tt(d) / d)) / SR)
norm = lambda x: x / (np.abs(x).max() + 1e-9)
def boom(d=1.6): return norm(sweep(d, 110, 32) * env(d, .004, 2.6) + .5 * norm(band(noise(d), 30, 900)) * env(d, .002, 7))
def whoosh(d=.5): return norm(band(noise(d), 300, 4500) * np.sin(np.pi * tt(d) / d) ** 2)
def riser(d): return norm(band(noise(d), 500, 7000) * (tt(d) / d) ** 2.5 + .5 * sweep(d, 110, 660) * (tt(d) / d) ** 2)
def pop(f=600, d=.12): return norm(sweep(d, f, f * 1.9) * env(d, .003, 28))
def puff(d=.3): return norm(band(noise(d), 200, 1800) * env(d, .004, 14) + .6 * sweep(d, 420, 90) * env(d, .004, 14))
def chime(fs, d=1.8): return norm(sum(np.pad(np.sin(2 * np.pi * f * tt(d)) * env(d, .003, 3.2), (int(i * .07 * SR), int((len(fs) - i) * .07 * SR))) for i, f in enumerate(fs)))
def clank(d=.7): return norm(sum(np.sin(2 * np.pi * f * tt(d)) * env(d, .001, k) for f, k in ((523, 7), (1187, 9), (1871, 12), (2903, 18))) + .4 * norm(band(noise(d), 2000, 9000)) * env(d, .001, 40))
def glass(d=1.2): return norm(sum(np.roll(np.sin(2 * np.pi * rng.uniform(2200, 7500) * tt(d)) * env(d, .001, 16), int(rng.uniform(0, .4) * SR)) for _ in range(18)) / 4 + norm(band(noise(d), 1500, 9000)) * env(d, .001, 9))
def crash(d=2): return norm(boom(d) + .8 * norm(band(noise(d), 80, 5000)) * env(d, .002, 3.2))
def whistle(d): return norm(sweep(d, 1700, 380) * (1 + .2 * np.sin(2 * np.pi * 9 * tt(d))) * (.25 + .75 * tt(d) / d))
def zap(d=.5): return norm(np.sign(sweep(d, 900, 140)) * env(d, .004, 6) * .5 + band(noise(d), 800, 6000) * env(d, .004, 9) * .3)
def rumble(d): x = norm(band(noise(d), 35, 260)); return x * np.clip(np.minimum(tt(d) / .5, (d - tt(d)) / .15), 0, 1)
def roar(d=1.1):                                              # a big animal: growling saw, falling, with breath
    t = tt(d); f = 95 * np.exp(-t * .5) * (1 + .12 * np.sin(2 * np.pi * 27 * t)); x = (np.cumsum(f) / SR) % 1 * 2 - 1
    return norm((band(x, 60, 1500) + .7 * norm(band(noise(d), 250, 2200))) * np.minimum(1, t / .08) * np.clip((d - t) / .5, 0, 1) * (1 + .5 * np.sin(2 * np.pi * 31 * t)))
def stomp(): return norm(sweep(.4, 95, 38) * env(.4, .003, 9) + .3 * norm(band(noise(.4), 60, 700)) * env(.4, .002, 16))
def cheer(d): return norm(band(noise(d), 500, 2600) * (1 + .3 * np.sin(2 * np.pi * 5 * tt(d))) * np.clip(np.minimum(tt(d) / .4, (d - tt(d)) / .6), 0, 1))
def hz(m): return 440 * 2 ** ((m - 69) / 12)

def score(D, holes, drops):
    """D minor pulse at 120 bpm. holes: spans with no music at all; drops: where the drums are out."""
    n = int(D * SR); L = np.zeros(n + 4 * SR); pad = np.zeros((2, n + 4 * SR)); inside = lambda t, S: any(a <= t < b for a, b in S)
    def add(buf, x, t, g):
        i = int(t * SR); m = min(len(x), buf.shape[-1] - i)
        if m > 0: buf[..., i:i + m] += g * x[..., :m]
    roots = [38, 38, 34, 36]                                    # D, D, Bb, C: two bars each half
    bar = 0
    while bar * 2 < D:
        r = roots[bar % 4]; t0 = bar * 2.0; d = 2.6; e = np.clip(np.minimum(tt(d) / .5, (d - tt(d)) / .6), 0, 1)
        for ch in (0, 1):
            x = sum(((hz(r + s) * (1 + (.0025 if ch else -.0025) * (j % 2 * 2 - 1)) * tt(d) + rng.random()) % 1 * 2 - 1) for j, s in enumerate((12, 19, 24, 27, 24)))
            add(pad[ch], band(x, 90, 850) * e, t0, .045)
        for k in range(8):                                      # bass pulse on eighths
            t = t0 + k * .25
            if not inside(t, drops): f = hz(r - 12 if r > 36 else r); x = np.tanh(2.2 * (np.sin(2 * np.pi * f * tt(.24)) + .4 * np.sin(4 * np.pi * f * tt(.24)))) * env(.24, .005, 7); add(L, x, t, .22 if k % 4 else .3)
        for k in range(4):
            t = t0 + k * .5
            if inside(t, drops): continue
            if k in (0, 2): add(L, sweep(.35, 150, 42) * env(.35, .002, 11), t, .6)
            if k in (1, 3): add(L, norm(band(noise(.25), 900, 5000)) * env(.25, .001, 22), t, .16)
            for h in (.0, .25, .375): add(L, norm(band(noise(.05), 6500, 15000)) * env(.05, .001, 90), t + h, .06)
        for k, s in enumerate((24, 27, 31, 27, 26, 27, 24, 31)):  # high plucks, sparse
            if not inside(t0 + k * .25, drops) and k in (0, 3, 6): add(pad[k % 2], np.sin(2 * np.pi * hz(r + s) * tt(.7)) * env(.7, .003, 6), t0 + k * .25, .055)
        bar += 1
    m = pad + L; g = np.ones(m.shape[1]); q = np.arange(m.shape[1]) / SR
    for a, b in holes: g *= 1 - np.clip(np.minimum((q - a) / .06, (b - q) / .05), 0, 1)
    g *= np.clip((D - q) / 1.0, 0, 1); return (m * g)[:, :n]

U = [.0] * 0
REELS = {
 'doom1': (36.6, [(20.1, 20.95)], [(0, 1.5), (11.5, 13.5), (18.5, 21), (21, 23.75), (31.75, 33)], [
   (whoosh(), .0, .3), (boom(), 1.75, .4), (riser(.75), 3.27, .3), (boom(2), 4.02, .75), (whoosh(), 4.6, .4), (rumble(1.9), 7.6, .5), (boom(), 9.5, .5), (pop(500), 12.28, .3), (pop(700), 12.5, .3),
   (chime([hz(74), hz(77), hz(81)]), 13.5, .28), (pop(260, .25), 15.0, .5), (boom(1), 15.02, .3), (whoosh(), 15.95, .4), (zap(), 17.12, .28), (clank(.4), 17.8, .14)]
   + [(puff(), t, .26) for t in np.sort(18.95 + 1.05 * rng.random(12))] + [(boom(2), 20.32, .6), (whoosh(.6), 20.95, .35), (riser(2.3), 21.5, .4), (boom(2), 23.85, .7), (crash(2), 24.45, .6), (whoosh(), 25.0, .4),
   (chime([hz(81), hz(86), hz(89), hz(93)]), 25.55, .25), (boom(2), 26.65, .55), (clank(.7), 26.66, .15), (whoosh(), 29.5, .4), (clank(.5), 30.0, .16), (glass(), 31.78, .42), (boom(2), 31.8, .7), (whoosh(1), 32.0, .3),
   (boom(), 32.95, .4), (whistle(1.05), 34.7, .16), (crash(1.2), 35.75, .5), (chime([hz(74), hz(80)], 1), 35.85, .15)]),
 'doom2': (38.6, [(19.05, 19.3)], [(0, 1.5), (4.1, 6.9), (10.0, 11.1), (11.4, 12.4), (19, 20.5), (22.9, 24.9), (28.9, 29.9), (33.9, 36.2)], [
   (pop(500), .05, .3), (boom(), 1.72, .5), (whoosh(.35), 3.2, .3), (clank(), 3.4, .25), (boom(2), 3.41, .65), (whoosh(), 3.95, .4), (pop(700), 5.72, .32), (pop(900), 6.15, .3)]
   + [(puff(), 7.95 + i * .105, .3) for i in range(12)] + [(riser(1.05), 10.05, .32), (zap(.6), 11.1, .35), (boom(2), 11.12, .65), (puff(.5), 11.6, .35), (clank(.5), 11.72, .22), (whoosh(), 12.05, .4),
   (rumble(4.6), 12.35, .32), (whistle(.45), 16.74, .2), (crash(2.4), 17.17, .85), (clank(.25), 19.62, .12), (clank(.25), 19.85, .12), (clank(.25), 20.08, .14), (puff(.5), 20.3, .5), (clank(.6), 20.31, .22),
   (boom(2), 20.51, .5), (chime([hz(69), hz(74), hz(78), hz(81)]), 20.52, .3), (whoosh(), 21.3, .4), (chime([hz(81), hz(86), hz(90)]), 23.5, .22), (whoosh(.7), 24.95, .45), (whoosh(), 25.75, .35),
   (whistle(.58), 28.85, .17), (crash(1.6), 29.43, .6), (pop(900, .2), 29.72, .4), (whoosh(), 30.5, .35)] + [(pop(800 + 120 * i), 30.97 + i * .22, .28) for i in range(3)]
   + [(norm(band(noise(.4), 900, 9000)) * env(.4, .003, 8), 32.45, .4), (boom(), 32.47, .55), (whoosh(), 33.75, .4), (pop(420, .2), 34.38, .4), (clank(), 35.2, .28), (boom(), 35.22, .4), (pop(700), 36.42, .35), (boom(2), 37.1, .4)]),
 'doom3': (43.0, [(30.72, 31.04)], [(4.35, 9.4), (15.85, 20.1), (24.6, 29.4), (29.4, 31.05), (32.3, 36.6)], [
   (roar(1.3), .12, .55), (boom(), .1, .5), (roar(1.2), 3.0, .4), (whoosh(), 4.15, .4), (pop(500), 5.4, .2), (whoosh(), 5.65, .4), (chime([hz(74), hz(81), hz(86)]), 7.85, .25), (roar(.9), 8.75, .28), (whoosh(), 9.2, .4),
   (boom(), 9.5, .4), (clank(), 10.78, .4), (clank(), 10.93, .34), (boom(), 10.8, .45), (whoosh(.7), 11.3, .35), (roar(1), 12.4, .45), (crash(1.6), 13.3, .5), (roar(1.6), 13.8, .4), (roar(1.3), 14.7, .3)]
   + [(stomp(), t, .42) for t in np.concatenate([np.arange(.5, 4.2, .25), np.arange(13.4, 15.8, .125)])]
   + [(whoosh(), 15.7, .4), (pop(700), 16.05, .3), (pop(420, .2), 17.3, .3), (whoosh(), 18.0, .35), (whoosh(.7), 20.1, .4)] + [(pop(300 + 60 * i, .16), 20.72 + i * .11, .35) for i in range(6)]
   + [(boom(2), 22.0, .5), (whoosh(), 22.55, .35), (boom(2), 23.92, .75), (clank(), 23.93, .25), (whoosh(), 25.05, .4), (boom(1.2), 27.2, .4)] + [(stomp(), 27.95 + i * .4, .3) for i in range(4)]
   + [(riser(1.25), 29.75, .4), (crash(2), 31.05, .6), (clank(), 31.08, .3), (whoosh(), 32.15, .4), (cheer(3.6), 33.0, .16), (clank(.5), 35.05, .22), (clank(.6), 37.0, .25), (rumble(1.6), 37.0, .4), (roar(1.2), 38.15, .5),
   (whoosh(), 38.85, .4), (boom(), 39.1, .55), (boom(), 40.37, .55), (clank(), 41.2, .3), (roar(.9), 41.3, .3), (pop(700), 41.55, .35), (boom(2), 41.6, .35)]),
}
import sys
for name, (D, holes, drops, fx) in REELS.items():
    if sys.argv[1:] and name not in sys.argv[1:]: continue
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'assets/reels/{name}.wav', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    v = np.frombuffer(raw, np.float32).astype(float); n = int(D * SR); v = np.pad(norm(v), (0, max(0, n - len(v))))[:n]
    v = np.tanh(1.7 * band(v, 75, 15000)) / np.tanh(1.7)          # a little density so it holds on phone speakers
    F = np.zeros(n + 5 * SR)
    for x, t, g in fx: i = int(t * SR); F[i:i + len(x)] += x[:len(F) - i] * g
    lev = np.sqrt(np.convolve(v ** 2, np.ones(4800) / 4800, 'same')); duck = 1 - .55 * np.clip(lev / .1, 0, 1)
    duck = np.convolve(duck, np.ones(9600) / 9600, 'same')
    M = score(D, holes, drops); mix = .82 * v + np.tanh(M * 1.0) * .42 * duck + F[:n] * .5 * (.45 + .55 * duck)
    mix = np.tanh(mix * 1.1); mix *= np.clip((D - np.arange(n) / SR) / .25, 0, 1)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '48000', f'out/{name}.wav'], input=mix.T.astype(np.float32).tobytes(), check=True)
    r = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2))); bg = mix - 0; sp = lev > .05
    rest = np.tanh(M.mean(0)) * .42 * duck + F[:n] * .5 * (.45 + .55 * duck)
    print(name, 'voice over bed while speaking: %.1f dB' % (r(.82 * v[sp]) - r(rest[sp])))
