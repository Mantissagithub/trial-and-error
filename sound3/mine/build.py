"""trial and error, one suite. few pieces, long, as themselves. their own big moments fall on the big moments of the film. silence in between.  python3 build.py  -> mix.wav"""
import json, os, subprocess, wave, numpy as np
from scipy.signal import butter, fftconvolve, sosfiltfilt, sosfilt
os.chdir(os.path.dirname(os.path.abspath(__file__))); SR = 48000; N = 26020000; K = "../kit/"; rng = np.random.default_rng(12); S = lambda t: int(round(t * SR))
def rd(p, a=0, n=None): w = wave.open(p); w.setpos(max(0, a)); return np.frombuffer(w.readframes(n or w.getnframes()), "<i2").reshape(-1, 2).astype(np.float32) / 32768
def attack(p, t, r=.30):  # the hardest attack near t, to the millisecond
    x = np.abs(rd(p, S(t - r), S(2 * r))).max(1); h = 48; e = np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)); e = np.convolve(e, np.ones(5) / 5, "same"); d = e[8:] - e[:-8]; return t - r + (int(np.argmax(d)) + 5) * h / SR
HITS = [(4.583, 1.), (64.875, 1.7), (135.333, 1.3), (217.042, 1.6), (284.75, 1.7), (365.667, 1.5), (387.79, 1.5), (457.75, 1.8), (463.583, 1.9), (524.542, 1.9), (540.417, 1.2)]  # these may stand out
def rms(x): b = SR // 2; e = (x[:len(x) // b * b].reshape(-1, b, 2) ** 2).mean((1, 2)); return float(np.sqrt(np.sort(e)[len(e) // 3:].mean()) + 1e-6)
IR = rng.normal(size=(S(2.6), 2)).astype(np.float32) * np.exp(-np.arange(S(2.6)) / SR * 2.6)[:, None].astype(np.float32); IR = sosfiltfilt(butter(1, [160, 5200], "band", fs=SR, output="sos"), IR, axis=0).astype(np.float32); IR /= np.sqrt((IR ** 2).sum(0).mean())
M = np.zeros((N, 2), np.float32); LOG = []
def cue(name, a, b, src, hit=None, near=None, db=-20., fin=.02, fout=.05, ring=.5, why=""):
    """name plays from film second a to b. either from src, or so that its attack near `near` falls on film second `hit`. ring = the room keeps the last chord"""
    p = f"{K}music/{name}.wav"
    if hit is not None: at = attack(p, near); src = at - (hit - a)
    x = rd(p, S(src), S(b - a)).copy(); x *= 10 ** (db / 20) / rms(x); n = len(x); i, o = max(2, S(fin)), max(2, S(fout)); x[:i] *= (np.sin(np.linspace(0, np.pi / 2, i)) ** 2)[:, None].astype(np.float32); tail = x[-S(1.4):].copy() * np.linspace(0, 1, S(1.4))[:, None].astype(np.float32); x[-o:] *= (np.cos(np.linspace(0, np.pi / 2, o)) ** 2)[:, None].astype(np.float32); s = S(a); M[s:s + n] += x[:N - s]
    if ring:
        w = np.stack([fftconvolve(tail[:, c], IR[:, c]) for c in (0, 1)], 1).astype(np.float32); o2 = min(o, S(.3)); w[:len(tail) - o2] = 0; w[len(tail) - o2:len(tail)] *= np.linspace(0, 1, o2, dtype=np.float32)[:, None]; s2 = s + n - len(tail); e = min(N, s2 + len(w)); M[s2:e] += w[:e - s2] * ring * .55
    LOG.append((a, b, name, round(src, 3), db, why))
# ---- the suite
cue("Workshop_take_2", 4.0, 62.7, None, 4.583, 4.1, -19.5, .02, .06, .6, "the title starts the machine. it runs through the whole morning, uncut")
cue("Workshop_take_1", 64.875, 101.15, None, 98.17, 34.0, -19.5, .02, .05, .7, "he builds. the second workshop piece, until the power goes out")
cue("Odaiko_take_1", 113.33, 142.45, None, 135.333, 55.0, -18.5, .02, .03, .8, "the climb and the duel, one take of drums. it stops when the old man lifts his tea")
cue("The_Vaults_Last_Note_2", 148.2, 163.9, 93.9, db=-27., fin=.6, fout=1.6, ring=.4, why="after the lost game. its quiet last page")
cue("Sneaky_Cello_take_1", 164.0, 174.4, .058, db=-20.5, fout=.05, ring=.5, why="two robots, one test")
cue("Sneaky_Cello_take_2", 178.0, 196.3, .311, db=-22.5, fout=.05, ring=.5, why="the phone, the blush, the run")
cue("Long_Years_Dawn", 196.6, 207.4, 0., db=-25., fin=.05, fout=1.2, ring=.8, why="the kind mail. the first time we hear the tune of the ending")
cue("Sneaky_Cello_take_2", 207.5, 217.04, 30.31, db=-20.5, fout=.02, ring=.35, why="four nights of food")
cue("Workshop_take_2", 220.0, 231.8, 65.75, db=-25., fin=.3, fout=.3, ring=.4, why="endless pages, the tired end of the machine")
cue("Odaiko_take_2", 232.0, 267.9, None, 263.67, 62.0, -18.5, .02, .05, .7, "the race")
cue("The_Vaults_Last_Note_2", 278.0, 284.6, 100.4, db=-26., fin=.8, fout=.5, ring=.6, why="he reads the letter")
cue("Clockwork_Vault", 287.38, 327.6, None, 303.42, 40.2, -20., .05, .9, .7, "in front of the vault. its own door opens with ours")
cue("Sneaky_Cello_take_1", 328.75, 355.42, 24.25, db=-20.5, fout=.03, ring=.45, why="october, two experiments")
cue("Dark_Resolve", 358.88, 376.3, None, 365.667, 92.5, -18.5, .3, .8, .6, "the giant. he burns when the piece comes back")
cue("Workshop_take_1", 382.17, 387.75, 10.2, db=-22., fout=.02, ring=.3, why="one mailbox, two robots")
cue("The_Vaults_Last_Note_2", 392.6, 413.4, 0., db=-22.5, fin=.4, fout=.5, ring=.8, why="the dreamer. slow, from its first note")
cue("Sneaky_Cello_take_2", 413.5, 421.9, 60.31, db=-20.5, fout=.04, ring=.4, why="all the books")
cue("The_Vaults_Last_Note_2", 422.0, 434.6, 104.9, db=-26., fin=.6, fout=2.2, ring=.6, why="the missing line")
cue("Iron_Will", 435.0, 475.3, None, 457.75, 92.4, -17.0, .4, .04, 1., "the court. the whole weight of it on the slipper")
cue("Long_Years_Dawn", 481.8, 531.45, None, 503.5, 71.9, -17.5, .5, .03, .5, "the star, the thread, the wall. it breathes in by itself and opens when the camera does")
cue("Long_Years_Dawn", 534.4, 540.35, 98.9, db=-23., fin=.4, fout=.05, ring=.3, why="they laugh")
cue("Workshop_take_2", 540.0, 541.8, None, 540.417, 4.1, -17.5, .02, .05, .9, "the same two beats that opened the film")
def hand(pts): a, b = S(pts[0][0]), S(pts[-1][0]); M[a:b] *= np.interp(np.arange(a, b) / SR, *zip(*pts))[:, None].astype(np.float32)
hand([(457.10, 1.), (457.25, 0.), (457.735, 0.), (457.745, 1.), (458., 1.)])  # one beat of nothing, then the slipper
hand([(463.28, 1.), (463.36, .12), (463.565, .12), (463.575, 1.), (464., 1.)])  # and a short one before the ball explodes
hand([(521.5, 1.), (524.4, .55), (526.5, .42), (531.45, .30)])  # his eyes. one breath. the music steps back and waits as well
# ---- effects: near where the music is silent, far where it plays. one slow hand on the fader, no pumping
t = np.arange(0, N, 480) / SR; on = np.zeros(len(t)); FX = np.load("effects.npy", mmap_mode="r"); MUS = M.copy() if os.environ.get("STEMS") else None
for a, b, *_ in LOG: on = np.maximum(on, np.clip(np.minimum((t - a + .5) / 1., (b + .3 - t) / .8), 0, 1))
gg = 2.3 * (1 - on) + 1.75 * on; peak = 0.  # one slow hand. the sounds were mixed when they were made
for i in range(0, N, SR * 20): x = np.array(FX[i:i + SR * 20]); x *= np.interp((i + np.arange(len(x))) / SR, t, gg)[:, None].astype(np.float32); x = np.tanh(x * .9) / .9; M[i:i + len(x)] += x; peak = max(peak, float(np.abs(M[i:i + len(x)]).max()))
Y = M; Y[-S(.12):] *= np.linspace(1, 0, S(.12))[:, None].astype(np.float32)
def wr(n, x): w = wave.open(n, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); [w.writeframes((np.clip(x[i:i + SR * 20], -1, 1) * 32767).astype("<i2").tobytes()) for i in range(0, len(x), SR * 20)]; w.close()
Y *= .84 / peak; wr("pre.wav", Y)
def loud(p, f=""): r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-threads", "2", "-i", p, "-af", f + "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr; q = r[r.rindex("Summary"):]; v = lambda k: float(q.split(k)[1].split()[0]); return v("I:"), v("Peak:"), v("LRA:")
G = -14 - loud("pre.wav")[0]
for _ in range(4):  # louder into a slow ceiling, until it is -14
    f = f"volume={G:.2f}dB,aresample=192000,alimiter=limit=0.84:attack=6:release=140:level=0,aresample=48000"; subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-threads", "2", "-i", "pre.wav", "-af", f, "-ar", "48000", "-c:a", "pcm_s16le", "mix.wav"], check=True); I, P, R = loud("mix.wav")
    if abs(I + 14) < .15: break
    G += -14 - I
json.dump(LOG, open("cues.json", "w"), indent=0); print("LUFS", I, "peak", P, "range", R, "gain", round(G, 1), "samples", wave.open("mix.wav").getnframes())
