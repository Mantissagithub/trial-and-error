"""the sound of the credits, 31.5 s.  python3 best/credits_mix.py out.wav"""
import sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR = 48000; N = int(31.5 * SR); t = np.arange(N) / SR; a = 97 * SR; x = sf.read("kit/music/Long_Years_Dawn.wav", dtype="float32")[0][a:a + N]; m = np.vstack([x, np.zeros((N - len(x), 2), np.float32)]); k = SR // 4; m[:k] *= np.linspace(0, 1, k)[:, None] ** .5
r = np.random.default_rng(5); bp = lambda v, lo, hi: sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), v)
on = np.interp(t, [0, .99, 1.0, 1.12, 27.54, 27.545, 31.5], [0, 0, 1, 1, 1, 0, 0]); hum = (np.sin(2 * np.pi * 100 * t) + .5 * np.sin(2 * np.pi * 200 * t + 1) + .28 * np.sin(2 * np.pi * 300 * t + 2) + .16 * np.sin(2 * np.pi * 500 * t)) * (1 + .06 * np.sin(2 * np.pi * .7 * t)) * on * .0085
air = np.stack([bp(r.normal(size=N), 120, 1800) for _ in range(2)], 1); air *= .0016 / air.std() * np.interp(t, [0, 1, 30.9, 31.5], [0, 1, 1, 0])[:, None]
fx = np.load("best/credits.npy")[10 * SR:10 * SR + N]; lift = np.interp(t, [0, 25.3, 25.5, 27.4, 27.5, 27.95, 28.1, 30.6, 30.75, 31.5], [1, 1, 2, 2, .85, .85, 2.2, 2.2, 1, 1])
y = m * 10 ** (np.interp(t, [0, 1, 3, 20], [-2, -2, 1.6, 3.6]) / 20)[:, None] + fx * (.8 * lift)[:, None] + hum[:, None] + air; e = int(.1 * SR); y[-e:] *= np.linspace(1, 0, e)[:, None]; print("peak", round(20 * np.log10(abs(y).max()), 1)); sf.write(sys.argv[1], y.astype(np.float32), SR, subtype="FLOAT")
