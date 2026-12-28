"""astra's mix is the base. borrowed: single moments from neon and claude. its silences are not touched.  python3 best/build.py -> best/mix.wav"""
import os, sys, numpy as np, wave
from scipy.signal import stft, istft, fftconvolve, butter, sosfiltfilt
from scipy.ndimage import maximum_filter1d, uniform_filter1d
SR, N, F = 48000, 26020000, np.float32; S = lambda t: int(round(t * SR)); G = lambda d: 10 ** (d / 20)
def rd(p, a=0., b=N / SR): w = wave.open(p); w.setpos(S(a)); return (np.frombuffer(w.readframes(S(b) - S(a)), "<i2").reshape(-1, 2) / F(32768)).astype(F)
def win(n, i, o): e = np.ones(n, F); i, o = min(S(i), n // 2), min(S(o), n // 2); e[:i] = np.sin(np.linspace(0, np.pi / 2, i)) ** 2; e[n - o:] = np.cos(np.linspace(0, np.pi / 2, o)) ** 2; return e[:, None]
def lower(X, a, b, db, i=.06, o=.25): X[S(a):S(b)] *= 1 - (1 - F(G(db))) * win(S(b) - S(a), i, o)
MUS, FX = rd("astra/music.wav"), rd("astra/effects.wav")
JUNE = sys.argv[1] if len(sys.argv) > 1 else "c"; OUT = sys.argv[2] if len(sys.argv) > 2 else "best/mix.wav"  # astra's blend of cello and taiko, 36 to 60 s. "old" is the hard change
if JUNE != "old": MUS[S(36.):S(60.)] = rd(f"astra/june_{JUNE}.wav", 0., 24.)
# ---- the ugly spots in the base
a, b = S(272.9), S(277.4)  # pings on the floor at the letter: keep the night air, take the tones out
for c in (0, 1):
    f, t, Z = stft(FX[a:b, c], SR, nperseg=4096); m = np.abs(Z); lim = np.median(m, 1, keepdims=True) * 1.5; y = istft(Z * np.minimum(1, lim / (m + 1e-9)), SR, nperseg=4096)[1][:b - a]; w = win(b - a, .15, .15)[:, 0]; FX[a:b, c] = FX[a:b, c] * (1 - w) + y.astype(F) * w
for a, b, g in ((321.5, 328.7, 5), (405.6, 412.9, 3)):  # two droning endings: the real cello instead
    x = rd("neon/music.wav", a, b); w = win(len(x), .9, .35); o = MUS[S(a):S(b)]; ref = np.sqrt((MUS[S(a - 4):S(a)] ** 2).mean()); x = x * F(ref / np.sqrt((x ** 2).mean()) * G(g - 3)); MUS[S(a):S(b)] = o * (1 - w) + x * w
rng = np.random.default_rng(3); k = np.arange(S(1.1)) / SR; IR = np.stack([sosfiltfilt(butter(1, 3200, fs=SR, output="sos"), rng.normal(0, 1, len(k)) * np.exp(-k * 6)) for _ in (0, 1)], 1); IR /= np.sqrt((IR ** 2).sum(0))
for t, g in ((64.74, -8), (174.48, -6), (216.98, -9), (284.38, -5), (316.75, -8), (380.38, -8)):  # hard cuts ring out
    x = MUS[S(t - .9):S(t)] * win(S(.9), .4, .004); y = np.stack([fftconvolve(x[:, c], IR[:, c]) for c in (0, 1)], 1).astype(F)[S(.9) - S(.35):]; y[:S(.35)] *= np.linspace(0, 1, S(.35))[:, None].astype(F); i = S(t - .35); MUS[i:i + len(y)] += y * F(G(g))
a, b = S(99.4), S(102.3); x = rd("kit/music/Workshop_take_2.wav", 99.4 - 68.42 + 11.815, 102.3 - 68.42 + 11.815); o = MUS[a:S(100.2)]; v = x[:len(o)]; g_ = float((o * v).sum() / (v * v).sum()); print("workshop gain", round(g_, 3), "rest", round(float(np.sqrt(((o - g_ * v) ** 2).mean() / (o ** 2).mean())), 3))  # june ends slowly under the page that falls
t = np.arange(b - a) / SR + 99.4; MUS[a:b] = x * (g_ * np.cos(np.pi / 2 * np.clip((t - 100.3) / 1.95, 0, 1)) ** 1.6)[:, None].astype(F)
# ---- room in the music for the big ones. short, once each
for a, b, g in ((98.3, 98.75, -2.5), (99.6, 100.15, -3), (135.2, 135.9, -3), (227.2, 227.5, -3.5), (229.2, 229.5, -3.5), (230.9, 231.2, -3.5), (231.95, 232.5, -2.5), (303.35, 304.6, -2), (365.6, 366.1, -2), (367.5, 370.4, -2), (207.5, 217., -2.), (328.75, 356.3, -3.5), (356.5, 357.1, -5), (372.3, 380.36, -2.5), (387.72, 388.3, -5), (473.5, 475.3, -3), (457.70, 458.1, -4.5), (463.53, 464., -3.5)): lower(MUS, a, b, g)
for a, b, g in ((24.4, 44.4, -6), (222.6, 231.9, -3), (365.6, 368., -3), (147.6, 148.4, 3), (409.6, 411.9, -6), (415.3, 421.6, -3), (438.4, 444.5, -5)): lower(FX, a, b, g, .15, .3)
for a, b in ((142.9, 149.9), (267.6, 277.9), (390.5, 393.3), (430.9, 434.9), (475.5, 481.8), (525.2, 531.4), (359.3, 362.), (315.8, 317.4)): lower(FX, a, b, -6, 1., 1.)  # the air in the silences, a little thinner
# ---- borrowed. who, from, to, dB, fade in, fade out   (n = neon, c = claude without a voice, v = claude with roku's voice)
C, V, NE = np.load("best/novoice.npy", mmap_mode="r"), np.load("best/voice.npy", mmap_mode="r"), "neon/effects.wav"
B = [("c", 3.95, 7.7, 8, .1, .4), ("c", 7.7, 21.9, 8, .4, .4), ("v", 24.5, 44.6, 5, .3, .4),
 ("c", 64.15, 66.4, 4, .05, .4), ("c", 80.8, 90.2, 8, .3, .5), ("c", 92.6, 97.6, 6, .3, .2),
 ("c", 133.2, 138.2, 1, .1, .5), ("n", 135.28, 136.4, -11, .01, .5), ("c", 174.45, 175.08, 7, .02, .1), ("c", 176.15, 176.7, 4, .05, .2),
 ("c", 216.2, 218.4, 3, .05, .4), ("c", 222.7, 226.3, 1, .1, .2), ("c", 226.3, 231.75, 5, .1, .15), ("c", 231.8, 253.4, 5, .02, .3), ("c", 253.4, 264.3, 6, .3, .5),
 ("c", 284.7, 285.5, 0, .01, .4), ("c", 291.9, 302.9, 3, .2, .2), ("n", 303.3, 311.2, -12, .1, .8), ("c", 303.5, 306.5, -5, .1, .9), ("c", 327.3, 328.7, 0, .1, .1),
 ("c", 329., 354., 6, .3, .3), ("c", 356.4, 359.2, 8, .05, .2), ("c", 365.6, 367.0, -2, .02, .5), ("c", 367.4, 371.6, 1, .1, .3),
 ("c", 372.6, 375.3, -2, .05, .2), ("c", 376.3, 379.5, -6, .05, .2), ("n", 387.72, 388.2, 8, .005, .2),
 ("c", 411.95, 413.4, 0, .02, .5), ("c", 415.7, 418.85, -6, .1, .1), ("c", 418.85, 421.0, -10, .1, .4),
 ("c", 438.4, 444.5, 5, .3, .5), ("c", 457.6, 458.4, 3, .02, .4), ("n", 457.7, 458.4, -7, .01, .3), ("c", 458.7, 462.4, -4, .1, .3), ("c", 463.5, 464.6, 2, .01, .6), ("n", 463.54, 464.6, -7, .01, .4), ("c", 473.4, 475.35, 1, .3, .4),
 ("c", 489.5, 497.3, 1, .3, .4), ("c", 498.6, 503.0, 2, .4, .4), ("n", 498.9, 500.8, -10, .3, .4),
 ("n", 537.6, 540.1, -10, .1, .1), ("c", 540.2, 541.1, -2, .02, .4)]
DON = np.zeros((N, 2), F)
for w, a, b, g, i, o in B: x = rd(NE, a, b) if w == "n" else np.array((C if w == "c" else V)[S(a):S(b)]); DON[S(a):S(a) + len(x)] += x * win(len(x), i, o) * F(G(g))
DON = np.tanh(DON * F(1.05)) / F(1.05)
i, L = S(97.95), S(2.0); q = FX[S(96.6):S(97.9)]; o = np.concatenate([q, q[::-1]])[:L]; w = win(L, .12, .25); FX[i:i + L] = FX[i:i + L] * (1 - w) + o * w  # the height marks: no big power up any more, only the air of the room
c = np.load("best/marks.npy")[S(10):S(13)]; i = S(2356 / 24); DON[i:i + len(c)] += c * F(G(5))
def lufs(x):
    from scipy.signal import lfilter
    y = np.concatenate([lfilter([1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621], lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585], x[:, c])).astype(F)[:, None] for c in (0, 1)], 1); h = S(.1); q = (y[:len(y) // h * h] ** 2).reshape(-1, h, 2).mean(1).sum(1); b = np.convolve(q, np.ones(4) / 4, "valid"); L = -.691 + 10 * np.log10(b + 1e-12); b = b[L > -70]; L = -.691 + 10 * np.log10(b); return -.691 + 10 * np.log10(b[L > -.691 + 10 * np.log10(b.mean()) - 10].mean())
# ---- three new seconds at 324.75, his jcat card. the cello simply plays on
T, GAP = 324.75, 3.; OFF = GAP; k = rd("kit/music/Clockwork_Vault.wav", 116.08, 116.08 + 10.2); a, b = S(1.), S(3.2); u = MUS[S(321.5) + a:S(321.5) + b]; v = k[a:b]; ga = float((u * v).sum() / (v * v).sum()); print("cello gain", round(ga, 3), "rest", round(float(np.sqrt(((u - ga * v) ** 2).mean() / (u ** 2).mean())), 3))
def opened(x, mid): z = np.zeros((S(GAP), 2), F) if mid is None else mid; return np.concatenate([x[:S(T)], z, x[S(T):]])
MUS = opened(MUS, None); i, j = S(T), S(328.7 + GAP); MUS[i:j] = (k[i - S(321.5):j - S(321.5)] * F(ga)) * np.minimum(1, np.arange(j - i, 0, -1) / S(1.1))[:, None].astype(F)
q = FX[S(322):S(324.7)]; L = S(GAP) + S(.4); w = np.hanning(8192)[:, None]; sp = np.median([np.abs(np.fft.rfft(q[o:o + 8192] * w, axis=0)) for o in range(0, len(q) - 8192, 2048)], 0); air = np.zeros((L + 16384, 2)); rg = np.random.default_rng(8)
for o in range(0, L + 8192, 2048): air[o:o + 8192] += np.fft.irfft(sp * np.exp(2j * np.pi * rg.random(sp.shape)), 8192, axis=0) * w / 1.5
air = air[8192:8192 + L].astype(F) * win(L, .2, .2); FX = opened(FX, None); i = S(T); FX[i - S(.2):i] *= np.linspace(1, 0, S(.2))[:, None].astype(F); FX[i + S(GAP):i + S(GAP) + S(.2)] *= np.linspace(0, 1, S(.2))[:, None].astype(F); FX[i - S(.2):i - S(.2) + L] += air
DON = opened(DON, None); x = np.array(np.load("best/jcat.npy", mmap_mode="r")[S(T):S(T + 6)]); DON[S(T):S(T) + len(x)] += x * F(G(5)); N += S(GAP)
# ---- astra's blends where two pieces met too hard. film seconds, which version is in best/seams.json
import json, soundfile as sf
for n, v in [q for q in json.load(open("best/seams.json")).items() if q[0] != "s5"]: x = sf.read(f"astra/seams/{n}_{v}.wav", dtype="float32")[0]; i = S(dict(s1=10, s2=103, s3=195, s4=223, s5=320, s6=350, s7=440)[n]); MUS[i:i + len(x)] = x
# ---- the lantern and the cord, 1.333 s longer than the bridge that was there. bridge from 328.292, before it ended at 332.042
B0, B1, X = 7879 / 24, 7969 / 24, 64000; x = sf.read(f"astra/seams/s5_{json.load(open('best/seams.json'))['s5']}_long.wav", dtype="float32")[0]; MUS = np.concatenate([MUS[:S(320)], x, MUS[S(346):]])
q = FX[S(332.6):S(334.2)]; L = S(B1 - B0 + .35) + X; w = np.hanning(8192)[:, None]; sp = np.median([np.abs(np.fft.rfft(q[o:o + 8192] * w, axis=0)) for o in range(0, len(q) - 8192, 2048)], 0); air = np.zeros((L + 16384, 2))  # the air of his room under it
for o in range(0, L + 8192, 2048): air[o:o + 8192] += np.fft.irfft(sp * np.exp(2j * np.pi * rg.random(sp.shape)), 8192, axis=0) * w / 1.5
air = air[8192:8192 + L].astype(F); a, b, d = S(B0 + .3), S(B1), S(.5); up = np.sin(np.linspace(0, np.pi / 2, d))[:, None].astype(F); e = S(.12); air[:d] *= up; air[-e:] *= np.cos(np.linspace(0, np.pi / 2, e))[:, None].astype(F)
def longer(x): y = np.concatenate([x[:a + d], np.zeros((b + X - a - d, 2), F), x[b:]]); y[a:a + d] *= up[::-1]; i = b + X; y[i:i + e] *= np.sin(np.linspace(0, np.pi / 2, e))[:, None].astype(F); return y
FX, DON = longer(FX), longer(DON); FX[b + X + e - L:b + X + e] += air; c = np.load("best/cord.npy")[S(10):]; i = S(B0); n = S(6.5); DON[i:i + n] += c[:n] * F(G(5)); N += X; OFF += X / SR
MIX = MUS + FX + DON; del C, V; g = 1.
for _ in range(3): g *= G(-14 - lufs(np.concatenate([np.clip(MIX[i:i + SR * 60] * F(g), -.82, .82) for i in range(0, N, SR * 60)])))
pk = np.abs(MIX).max(1) * F(g); e = np.minimum(1, .80 / np.maximum(maximum_filter1d(pk, 481), 1e-6)); e = uniform_filter1d(e, 481).astype(F); MIX *= (e * F(g))[:, None]
MIX[S(541.86 + OFF):] *= np.clip((541.9 + OFF - np.arange(S(541.86 + OFF), N) / SR) / .03, 0, 1)[:, None].astype(F)
def wr(p, x): w = wave.open(p, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); [w.writeframes((np.clip(x[i:i + SR * 20], -1, 1) * 32767).astype("<i2").tobytes()) for i in range(0, len(x), SR * 20)]; w.close()
wr(OUT, MIX); print("gain", round(20 * np.log10(g), 2), "dB, limited", round(float((e < .9).mean() * 100), 2), "%")
