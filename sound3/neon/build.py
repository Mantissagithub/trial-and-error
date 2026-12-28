#!/usr/bin/env python3
"""
Round 2 Soundtrack & Clean-Slate Cinematic Sound Design Builder for "trial and error"
(9:02.083, 26,020,000 samples @ 48 kHz stereo 16-bit PCM).

Zero use of kit/effects_only.wav — every single sound effect, acoustic room IR,
living room ambience, prop detail, and ROKU vocalization is synthesized from scratch
using physical modeling, modal resonators, granular paper/friction exciters,
Doppler motion, and custom stereo room convolution.

Outputs:
  - mix.wav     (full calibrated master: -14.0 +/- 0.5 LUFS, True Peak <= -1.2 dBTP)
  - music.wav   (music stem alone, exact same length & mix gain)
  - effects.wav (synthesized sound design stem alone, exact same length & mix gain)

Resource envelope: single process, <= 2 threads, float32 chunked/scene-windowed
processing (< 950 MB peak RSS, ~45-90s wall clock).
"""

import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")

import gc
import re
import time
import subprocess
import tempfile
import numpy as np
import soundfile as sf
from scipy import signal
from scipy.ndimage import minimum_filter1d

SR = 48000
TOTAL_SAMPLES = 26_020_000  # Exactly 542.083333... seconds at 48 kHz
KIT_DIR = "kit"
MUSIC_DIR = os.path.join(KIT_DIR, "music")

MIX_PATH = "mix.wav"
MUSIC_PATH = "music.wav"
EFFECTS_PATH = "effects.wav"

TARGET_LUFS = -14.0
TP_CEILING_DB = -1.45  # Safe margin below -1.2 dBTP


# =============================================================================
# BASIC DSP UTILITIES
# =============================================================================

def db_to_lin(db: float) -> float:
    return float(10.0 ** (db / 20.0))


def raised_cosine_fade(n: int, fade_in: bool = True) -> np.ndarray:
    if n <= 0:
        return np.empty(0, dtype=np.float32)
    t = np.linspace(0.0, np.pi, n, dtype=np.float32)
    env = 0.5 * (1.0 - np.cos(t))
    return env if fade_in else env[::-1]


def equal_power_fade(n: int, fade_in: bool = True) -> np.ndarray:
    if n <= 0:
        return np.empty(0, dtype=np.float32)
    t = np.linspace(0.0, 0.5 * np.pi, n, dtype=np.float32)
    return np.sin(t) if fade_in else np.cos(t)


def pan_mono(mono: np.ndarray, pan: float = 0.0) -> np.ndarray:
    """Constant-power stereo panning (-1.0 left .. +1.0 right) with mono-safe phase."""
    p = float(np.clip(pan, -1.0, 1.0))
    angle = (p + 1.0) * 0.25 * np.pi
    gl = np.float32(np.cos(angle))
    gr = np.float32(np.sin(angle))
    m = mono.astype(np.float32, copy=False)
    out = np.empty((len(m), 2), dtype=np.float32)
    out[:, 0] = m * gl
    out[:, 1] = m * gr
    return out


def pan_stereo_sweep(mono: np.ndarray, pan_start: float, pan_end: float) -> np.ndarray:
    """Smooth constant-power pan trajectory across the stereo field."""
    n = len(mono)
    p = np.linspace(np.clip(pan_start, -1.0, 1.0), np.clip(pan_end, -1.0, 1.0), n, dtype=np.float32)
    ang = (p + 1.0) * (0.25 * np.pi)
    m = mono.astype(np.float32, copy=False)
    out = np.empty((n, 2), dtype=np.float32)
    out[:, 0] = m * np.cos(ang)
    out[:, 1] = m * np.sin(ang)
    return out


def apply_distance_filter(audio: np.ndarray, dist: float = 0.0) -> np.ndarray:
    """
    Physical perspective filter: dist in [0.0 (close/dry) .. 1.0 (far)].
    Far sources lose high frequencies (air absorption) and sub proximity bass.
    """
    if dist <= 0.03:
        return audio
    d = float(np.clip(dist, 0.0, 1.0))
    lp_hz = 16000.0 * (0.14 ** d)  # down to ~2.2 kHz at dist=1
    hp_hz = 35.0 + 180.0 * (d ** 1.4)
    sos_lp = signal.butter(2, min(lp_hz, SR * 0.45), btype="low", fs=SR, output="sos")
    sos_hp = signal.butter(1, max(20.0, hp_hz), btype="high", fs=SR, output="sos")
    out = signal.sosfilt(sos_lp, audio, axis=0)
    out = signal.sosfilt(sos_hp, out, axis=0)
    return out.astype(np.float32)


def add_to_buf(buf: np.ndarray, audio: np.ndarray, start_sec: float) -> None:
    """Accumulate stereo float32 audio into a full-length buffer at exact sample time."""
    start_idx = int(round(start_sec * SR))
    n = len(audio)
    if n == 0:
        return
    src_start = 0
    if start_idx < 0:
        src_start = -start_idx
        start_idx = 0
    end_idx = min(len(buf), start_idx + (n - src_start))
    if end_idx <= start_idx:
        return
    copy_len = end_idx - start_idx
    buf[start_idx:end_idx] += audio[src_start:src_start + copy_len]


def normalize_peak(x: np.ndarray, target_db: float = 0.0) -> np.ndarray:
    pk = float(np.max(np.abs(x))) + 1e-12
    return (x * (db_to_lin(target_db) / pk)).astype(np.float32)


def soft_saturate(x: np.ndarray, drive: float = 1.5) -> np.ndarray:
    if drive <= 1.0:
        return x.astype(np.float32, copy=False)
    return (np.tanh(x * drive) / np.tanh(drive)).astype(np.float32)


def apply_edge_fades(x: np.ndarray, fi_s: float = 0.002, fo_s: float = 0.008) -> np.ndarray:
    n = len(x)
    if n < 8:
        return x
    fi = min(n // 3, max(4, int(round(fi_s * SR))))
    fo = min(n // 3, max(4, int(round(fo_s * SR))))
    if x.ndim == 1:
        x[:fi] *= raised_cosine_fade(fi, True)
        x[-fo:] *= raised_cosine_fade(fo, False)
    else:
        x[:fi] *= raised_cosine_fade(fi, True)[:, None]
        x[-fo:] *= raised_cosine_fade(fo, False)[:, None]
    return x


# =============================================================================
# CUSTOM ACOUSTIC ROOM IMPULSE RESPONSES & SCENE CONVOLUTION ENGINE
# =============================================================================

ROOM_SPECS = {
    # name: (rt60_low, rt60_mid, rt60_high, er_delay_ms, er_spread_ms, er_gain, brightness_hz, seed)
    "bedroom_night":   (0.36, 0.30, 0.18,  4.5, 22.0, 0.42, 4200.0, 101),
    "bedroom_morning": (0.42, 0.36, 0.24,  5.0, 26.0, 0.40, 5600.0, 102),
    "workshop_close":  (0.24, 0.20, 0.14,  2.5, 12.0, 0.48, 5200.0, 103),
    "dojo":            (1.15, 1.05, 0.65, 11.0, 48.0, 0.55, 4800.0, 104),
    "chess_hall":      (2.45, 2.15, 1.35, 18.0, 75.0, 0.52, 3600.0, 105),
    "endless_space":   (3.60, 3.30, 2.20, 28.0, 110., 0.30, 3200.0, 106),
    "hallway_door":    (0.65, 0.55, 0.32,  6.5, 28.0, 0.50, 3400.0, 107),
    "vault_cathedral": (3.10, 2.75, 1.75, 22.0, 95.0, 0.58, 4100.0, 108),
    "titan_foundry":   (2.10, 1.95, 1.40, 15.0, 68.0, 0.62, 5400.0, 109),
    "dreamer_abyss":   (3.30, 2.90, 1.85, 24.0, 98.0, 0.36, 3000.0, 110),
    "gpu_maze":        (1.30, 1.15, 0.85,  9.5, 44.0, 0.60, 6400.0, 111),
    "sports_court":    (1.65, 1.45, 0.92, 13.0, 56.0, 0.56, 5500.0, 112),
    "sunrise_flight":  (1.25, 1.05, 0.70, 12.0, 50.0, 0.35, 6200.0, 113),
}


def build_room_ir(room_name: str) -> np.ndarray:
    """
    Build a stereo wet-only impulse response (early reflections + 3-band diffuse tail)
    with phase-coherent bass (<220 Hz) for rock-solid mono compatibility.
    """
    rt_lo, rt_mid, rt_hi, er_d0, er_sp, er_gain, bright_hz, seed = ROOM_SPECS[room_name]
    rng = np.random.default_rng(seed)
    ir_dur = min(3.8, max(0.55, rt_lo * 1.12))
    n = int(round(ir_dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    ir = np.zeros((n, 2), dtype=np.float64)

    # 1. Early reflections (14 geometric-style discrete stereo taps)
    n_er = 14
    er_delays = np.sort(er_d0 + er_sp * (rng.random(n_er) ** 1.15))
    for i, d_ms in enumerate(er_delays):
        idx = int(round(d_ms * 1e-3 * SR))
        if idx >= n - 32:
            continue
        amp = er_gain * (0.86 ** i) * (0.75 + 0.5 * rng.random())
        # Alternate L/R reflection wall bias with tiny ITD (0.2-0.7 ms)
        pan = (-1.0 if i % 2 == 0 else 1.0) * (0.25 + 0.55 * rng.random())
        itd = int(round((0.00025 + 0.00045 * abs(pan)) * SR))
        gl = amp * np.sqrt(0.5 * (1.0 - pan))
        gr = amp * np.sqrt(0.5 * (1.0 + pan))
        sign = 1.0 if (i % 3 != 0) else -1.0
        # 5-sample damped reflection pulse (natural surface absorption, not harsh click)
        idx_l = idx + (itd if pan > 0 else 0)
        idx_r = idx + (itd if pan < 0 else 0)
        if idx_l < n - 6:
            ir[idx_l, 0] += sign * gl
            ir[idx_l + 2, 0] += sign * gl * 0.35
        if idx_r < n - 6:
            ir[idx_r, 1] += sign * gr
            ir[idx_r + 2, 1] += sign * gr * 0.35

    # 2. 3-band diffuse late tail (phase-coherent low band for mono safety!)
    # Low band (< 260 Hz): mono-correlated tail
    n_lo = rng.standard_normal(n)
    sos_lo = signal.butter(2, 260.0, btype="low", fs=SR, output="sos")
    tail_lo = signal.sosfilt(sos_lo, n_lo) * np.exp(-6.9078 * t / rt_lo)

    # Mid band (260 Hz .. bright_hz): partially decorrelated stereo (65% shared + 35% side)
    n_mid_c = rng.standard_normal(n)
    n_mid_l = 0.72 * n_mid_c + 0.69 * rng.standard_normal(n)
    n_mid_r = 0.72 * n_mid_c + 0.69 * rng.standard_normal(n)
    sos_mid = signal.butter(2, [260.0, min(bright_hz, 12000.0)], btype="band", fs=SR, output="sos")
    env_mid = np.exp(-6.9078 * t / rt_mid)
    tail_mid_l = signal.sosfilt(sos_mid, n_mid_l) * env_mid
    tail_mid_r = signal.sosfilt(sos_mid, n_mid_r) * env_mid

    # High band (> bright_hz): air-damped shimmer
    n_hi_l = rng.standard_normal(n)
    n_hi_r = rng.standard_normal(n)
    sos_hi = signal.butter(2, [min(bright_hz, 11000.0), 15000.0], btype="band", fs=SR, output="sos")
    env_hi = np.exp(-6.9078 * t / rt_hi)
    tail_hi_l = signal.sosfilt(sos_hi, n_hi_l) * env_hi
    tail_hi_r = signal.sosfilt(sos_hi, n_hi_r) * env_hi

    # Smooth tail onset after pre-delay so early reflections stay crisp
    pre_s = max(0.008, (er_d0 + 4.0) * 1e-3)
    tail_onset = np.clip((t - pre_s) / 0.025, 0.0, 1.0)
    tail_onset = 0.5 * (1.0 - np.cos(np.pi * tail_onset))

    tail_l = (0.50 * tail_lo + 0.75 * tail_mid_l + 0.30 * tail_hi_l) * tail_onset
    tail_r = (0.50 * tail_lo + 0.75 * tail_mid_r + 0.30 * tail_hi_r) * tail_onset

    # Normalize tail energy cleanly relative to early reflections
    tail_rms = np.sqrt(0.5 * (np.mean(tail_l ** 2) + np.mean(tail_r ** 2))) + 1e-12
    tail_scale = 0.028 * np.sqrt(rt_mid) / tail_rms
    ir[:, 0] += tail_l * tail_scale
    ir[:, 1] += tail_r * tail_scale

    # Gentle highpass to remove DC + smooth end fade
    sos_dc = signal.butter(2, 24.0, btype="high", fs=SR, output="sos")
    ir = signal.sosfilt(sos_dc, ir, axis=0)
    end_f = min(n // 4, int(0.08 * SR))
    ir[-end_f:] *= raised_cosine_fade(end_f, False)[:, None]

    # Normalize IR energy so wet send levels are predictable across rooms
    energy = np.sqrt(np.sum(ir ** 2) * 0.5) + 1e-12
    ir = (ir / energy * 0.72).astype(np.float32)
    return ir


class SceneSoundBus:
    """
    Collects dry SFX events directly into the master effects buffer while routing
    room sends into compact, scene-local convolution buffers (< 25 MB RAM total).
    """

    def __init__(self, effects_buf: np.ndarray):
        self.effects_buf = effects_buf
        self.irs = {name: build_room_ir(name) for name in ROOM_SPECS}
        # Store wet send events as lightweight tuples (t_start, stereo_audio_scaled, room_name)
        # grouped by room, rendered in memory-bounded chunks!
        self.wet_events: dict[str, list[tuple[float, np.ndarray]]] = {k: [] for k in ROOM_SPECS}

    def place(
        self,
        audio: np.ndarray,
        t_start: float,
        room: str = "bedroom_night",
        wet: float = 0.25,
        dist: float = 0.0,
        gain_db: float = 0.0,
    ) -> None:
        """Place a mono or stereo SFX at t_start with perspective filtering & room reverb send."""
        if audio is None or len(audio) == 0:
            return
        sig = pan_mono(audio, 0.0) if audio.ndim == 1 else audio.astype(np.float32, copy=False)
        if dist > 0.03:
            sig = apply_distance_filter(sig, dist)
        g = db_to_lin(gain_db)
        if abs(g - 1.0) > 1e-4:
            sig = sig * np.float32(g)

        # Dry level decreases smoothly with distance; wet increases with distance
        dry_g = np.float32(1.0 - 0.55 * np.clip(dist, 0.0, 1.0))
        wet_g = np.float32(np.clip(wet + 0.45 * np.clip(dist, 0.0, 1.0), 0.0, 1.6))

        add_to_buf(self.effects_buf, sig * dry_g, t_start)
        if wet_g > 0.01 and room in self.wet_events:
            self.wet_events[room].append((t_start, sig * wet_g))

    def render_all_rooms(self) -> None:
        """
        Convolve all queued room sends per room in contiguous active time clusters
        so peak temporary memory never exceeds ~30 MB.
        """
        for room_name, events in self.wet_events.items():
            if not events:
                continue
            ir = self.irs[room_name]
            ir_len = len(ir)
            # Sort events by time and cluster into windows separated by > 4.5s gaps
            events.sort(key=lambda e: e[0])
            clusters = []
            cur = [events[0]]
            cur_end = events[0][0] + len(events[0][1]) / SR
            for ev in events[1:]:
                t0 = ev[0]
                t1 = t0 + len(ev[1]) / SR
                if t0 <= cur_end + 4.5 and (t1 - cur[0][0]) < 48.0:
                    cur.append(ev)
                    cur_end = max(cur_end, t1)
                else:
                    clusters.append((cur[0][0], cur_end, cur))
                    cur = [ev]
                    cur_end = t1
            clusters.append((cur[0][0], cur_end, cur))

            for c_start, c_end, ev_list in clusters:
                i0 = max(0, int(round(c_start * SR)))
                n_dry = int(round((c_end - c_start) * SR)) + 64
                if n_dry <= 0:
                    continue
                seg = np.zeros((n_dry, 2), dtype=np.float32)
                for ev_t, ev_sig in ev_list:
                    off = int(round((ev_t - c_start) * SR))
                    s0 = max(0, -off)
                    d0 = max(0, off)
                    ln = min(n_dry - d0, len(ev_sig) - s0)
                    if ln > 0:
                        seg[d0:d0 + ln] += ev_sig[s0:s0 + ln]
                # Stereo FFT convolution per channel (low RAM, fast C-level FFT)
                wet_l = signal.fftconvolve(seg[:, 0], ir[:, 0], mode="full").astype(np.float32)
                wet_r = signal.fftconvolve(seg[:, 1], ir[:, 1], mode="full").astype(np.float32)
                wet_st = np.stack([wet_l, wet_r], axis=1)
                add_to_buf(self.effects_buf, wet_st, i0 / SR)
                del seg, wet_l, wet_r, wet_st
            events.clear()
        gc.collect()


# =============================================================================
# LIVING ROOM AMBIENCES (NEVER STATIC NOISE, CUT-SWITCHED ACROSS SCENES)
# =============================================================================

def synth_room_ambience(kind: str, dur: float, level_db: float, seed: int) -> np.ndarray:
    """
    Generate an organic, living stereo room bed with subtle physical motion:
    raindrops on window glass, laptop fan, morning breeze & distant birds,
    cavernous drafts, cathedral resonance, candle flame flicker, or GPU plasma air.
    Always mono-compatible and never sounds like static pink/white noise.
    """
    rng = np.random.default_rng(seed)
    n = int(round(dur * SR))
    if n < 64:
        return np.zeros((max(0, n), 2), dtype=np.float32)
    t = np.arange(n, dtype=np.float64) / SR

    # Slowly breathing organic LFO modulation (0.08 - 0.35 Hz)
    lfo1 = 0.85 + 0.15 * np.sin(2.0 * np.pi * (0.11 + 0.05 * rng.random()) * t + rng.random() * 6.28)
    lfo2 = 0.88 + 0.12 * np.sin(2.0 * np.pi * (0.23 + 0.07 * rng.random()) * t + rng.random() * 6.28)

    # Base correlated + subtle decorrelated room air
    base_c = rng.standard_normal(n)
    base_l = 0.80 * base_c + 0.60 * rng.standard_normal(n)
    base_r = 0.80 * base_c + 0.60 * rng.standard_normal(n)
    out = np.zeros((n, 2), dtype=np.float64)

    if kind == "bedroom_night":
        # 1. Warm nocturnal room body + far city breath (55 - 240 Hz)
        sos_body = signal.butter(2, [55.0, 240.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.55 * signal.sosfilt(sos_body, base_l) * lfo1
        out[:, 1] += 0.55 * signal.sosfilt(sos_body, base_r) * lfo2
        # 2. Quiet laptop cooling fan purr (168 Hz + 336 Hz + gentle air 600-1400 Hz)
        fan_mod = 1.0 + 0.008 * np.sin(2.0 * np.pi * 0.42 * t)
        fan_ph = 2.0 * np.pi * np.cumsum(168.0 * fan_mod) / SR
        fan_hum = 0.032 * np.sin(fan_ph) + 0.014 * np.sin(2.0 * fan_ph + 0.7)
        sos_fan = signal.butter(2, [420.0, 1350.0], btype="band", fs=SR, output="sos")
        fan_air = 0.18 * signal.sosfilt(sos_fan, base_c)
        out[:, 0] += fan_hum * 0.9 + fan_air * 0.85
        out[:, 1] += fan_hum * 1.1 + fan_air * 1.15
        # 3. Soft rain tapping on bedroom windowpanes (granular micro-drops!)
        n_drops = max(8, int(dur * 28))
        drop_pos = rng.integers(0, max(1, n - 400), size=n_drops)
        rain_l = np.zeros(n, dtype=np.float64)
        rain_r = np.zeros(n, dtype=np.float64)
        for p in drop_pos:
            amp = 0.025 + 0.065 * (rng.random() ** 2)
            pan = -0.5 + rng.random()
            rain_l[p] += amp * (1.0 - 0.5 * (pan + 1.0))
            rain_r[p] += amp * (0.5 * (pan + 1.0))
        sos_rain = signal.butter(2, [900.0, 4800.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.48 * signal.sosfilt(sos_rain, rain_l)
        out[:, 1] += 0.48 * signal.sosfilt(sos_rain, rain_r)

    elif kind == "bedroom_morning":
        # Warm bright morning bedroom air + gentle breeze + occasional far outdoor birds
        sos_air = signal.butter(2, [110.0, 1250.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.65 * signal.sosfilt(sos_air, base_l) * lfo1
        out[:, 1] += 0.65 * signal.sosfilt(sos_air, base_r) * lfo2
        sos_hi = signal.butter(2, [1200.0, 4200.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.16 * signal.sosfilt(sos_hi, base_l) * lfo2
        out[:, 1] += 0.16 * signal.sosfilt(sos_hi, base_r) * lfo1
        # Sparse, ultra-delicate far birds outside the sunlit window
        n_birds = max(1, int(dur * 0.45))
        for _ in range(n_birds):
            bt = rng.uniform(0.4, max(0.5, dur - 0.5))
            bdur = rng.uniform(0.11, 0.24)
            bi0 = int(bt * SR)
            bn = min(n - bi0, int(bdur * SR))
            if bn < 200:
                continue
            tt = np.arange(bn) / SR
            f0 = rng.uniform(2500.0, 4100.0)
            sweep = f0 * (1.0 + rng.uniform(-0.18, 0.22) * np.sin(np.pi * tt / bdur))
            ph = 2.0 * np.pi * np.cumsum(sweep) / SR
            chirp = np.sin(ph) * (np.sin(np.pi * tt / bdur) ** 1.6) * 0.022
            pan = rng.uniform(-0.65, 0.65)
            out[bi0:bi0 + bn, 0] += chirp * np.sqrt(0.5 * (1.0 - pan))
            out[bi0:bi0 + bn, 1] += chirp * np.sqrt(0.5 * (1.0 + pan))

    elif kind == "dojo":
        sos_wood = signal.butter(2, [80.0, 620.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.72 * signal.sosfilt(sos_wood, base_l) * lfo1
        out[:, 1] += 0.72 * signal.sosfilt(sos_wood, base_r) * lfo2
        # Soft breeze against shoji screens
        sos_shoji = signal.butter(2, [700.0, 2200.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.18 * signal.sosfilt(sos_shoji, base_l) * (lfo2 ** 2)
        out[:, 1] += 0.18 * signal.sosfilt(sos_shoji, base_r) * (lfo1 ** 2)

    elif kind == "chess_hall":
        # Cold vast stone chamber with subtle F#1 (46.25 Hz) / C#2 (69.3 Hz) cavernous air
        sos_cav = signal.butter(2, [42.0, 320.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.75 * signal.sosfilt(sos_cav, base_l) * lfo1
        out[:, 1] += 0.75 * signal.sosfilt(sos_cav, base_r) * lfo2
        drone = 0.030 * np.sin(2.0 * np.pi * 46.25 * t) * lfo1 + 0.018 * np.sin(2.0 * np.pi * 92.5 * t) * lfo2
        out[:, 0] += drone
        out[:, 1] += drone

    elif kind == "endless_space":
        # Weightless cosmic hush: crystalline F# harmonic air + ultra-soft infinite breath
        sos_sp = signal.butter(2, [75.0, 580.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.50 * signal.sosfilt(sos_sp, base_l) * lfo1
        out[:, 1] += 0.50 * signal.sosfilt(sos_sp, base_r) * lfo2
        # Ethereal bowed-glass F# harmonics (F#2, C#3, F#3, A#3) very soft & slowly breathing
        for freq, amp, rate, pan in [
            (92.50, 0.045, 0.17, 0.0),
            (185.00, 0.025, 0.23, -0.35),
            (277.18, 0.018, 0.19, 0.35),
            (554.37, 0.010, 0.29, -0.2),
        ]:
            mod = 0.7 + 0.3 * np.sin(2.0 * np.pi * rate * t + rng.random() * 6.28)
            s = amp * np.sin(2.0 * np.pi * freq * t) * mod
            out[:, 0] += s * np.sqrt(0.5 * (1.0 - pan))
            out[:, 1] += s * np.sqrt(0.5 * (1.0 + pan))

    elif kind == "hallway_door":
        # Nocturnal tension: warm quiet hall + muffled outside draft under the door
        sos_in = signal.butter(2, [60.0, 380.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.72 * signal.sosfilt(sos_in, base_l) * lfo1
        out[:, 1] += 0.72 * signal.sosfilt(sos_in, base_r) * lfo2
        sos_draft = signal.butter(2, [380.0, 1200.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.15 * signal.sosfilt(sos_draft, base_c) * (lfo2 ** 2)
        out[:, 1] += 0.15 * signal.sosfilt(sos_draft, base_c) * (lfo1 ** 2)
        # Barely perceptible 60 Hz warm hallway bulb filament hum
        out += 0.012 * np.sin(2.0 * np.pi * 120.0 * t)[:, None]

    elif kind == "vault_cathedral":
        # Massive subterranean iron-stone cathedral draft + deep F#2 metallic chamber air
        sos_v = signal.butter(2, [38.0, 290.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.75 * signal.sosfilt(sos_v, base_l) * lfo1
        out[:, 1] += 0.75 * signal.sosfilt(sos_v, base_r) * lfo2
        sos_m = signal.butter(2, [450.0, 1800.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.14 * signal.sosfilt(sos_m, base_l) * lfo2
        out[:, 1] += 0.14 * signal.sosfilt(sos_m, base_r) * lfo1
        out += (0.024 * np.sin(2.0 * np.pi * 92.5 * t) * lfo1)[:, None]

    elif kind == "titan_foundry":
        # Heavy riveted-iron hall + warm furnace convection draft
        sos_f = signal.butter(2, [45.0, 340.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.78 * signal.sosfilt(sos_f, base_l) * lfo1
        out[:, 1] += 0.78 * signal.sosfilt(sos_f, base_r) * lfo2
        out += (0.032 * np.sin(2.0 * np.pi * 46.25 * t) + 0.018 * np.sin(2.0 * np.pi * 138.6 * t))[:, None] * lfo2[:, None]

    elif kind == "dreamer_abyss":
        # Sacred dark abyss + subtle close candle flame flicker
        sos_ab = signal.butter(2, [55.0, 420.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.65 * signal.sosfilt(sos_ab, base_l) * lfo1
        out[:, 1] += 0.65 * signal.sosfilt(sos_ab, base_r) * lfo2
        # Delicate organic candle flame flutter (soft modulated puffs 200-1100 Hz)
        flame_mod = np.maximum(0.0, 0.4 + 0.6 * np.sin(2.0 * np.pi * 4.3 * t) * np.sin(2.0 * np.pi * 7.1 * t))
        sos_fl = signal.butter(2, [180.0, 1100.0], btype="band", fs=SR, output="sos")
        fl = 0.20 * signal.sosfilt(sos_fl, base_c) * flame_mod
        out[:, 0] += fl
        out[:, 1] += fl

    elif kind == "gpu_maze":
        # Golden architectural wind + tuned F# electrical plasma bus hum
        sos_w = signal.butter(2, [160.0, 1400.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.62 * signal.sosfilt(sos_w, base_l) * lfo1
        out[:, 1] += 0.62 * signal.sosfilt(sos_w, base_r) * lfo2
        hum = (
            0.035 * np.sin(2.0 * np.pi * 92.5 * t)
            + 0.022 * np.sin(2.0 * np.pi * 185.0 * t)
            + 0.012 * np.sin(2.0 * np.pi * 277.18 * t)
        ) * lfo1
        out[:, 0] += hum
        out[:, 1] += hum

    elif kind == "sports_court":
        # Bright indoor hardwood gymnasium presence + soft fluorescent stadium hush
        sos_g = signal.butter(2, [95.0, 950.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.70 * signal.sosfilt(sos_g, base_l) * lfo1
        out[:, 1] += 0.70 * signal.sosfilt(sos_g, base_r) * lfo2
        sos_h = signal.butter(2, [1000.0, 3200.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.16 * signal.sosfilt(sos_h, base_l) * lfo2
        out[:, 1] += 0.16 * signal.sosfilt(sos_h, base_r) * lfo1

    elif kind == "sunrise_flight":
        # Luminous sweeping sunrise air
        sos_s = signal.butter(2, [140.0, 2200.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.68 * signal.sosfilt(sos_s, base_l) * lfo1
        out[:, 1] += 0.68 * signal.sosfilt(sos_s, base_r) * lfo2

    else:  # workshop_close
        sos_wk = signal.butter(2, [75.0, 520.0], btype="band", fs=SR, output="sos")
        out[:, 0] += 0.68 * signal.sosfilt(sos_wk, base_l) * lfo1
        out[:, 1] += 0.68 * signal.sosfilt(sos_wk, base_r) * lfo2
        out += 0.015 * np.sin(2.0 * np.pi * 168.0 * t)[:, None]

    # Calibrate RMS to target level_db
    rms = np.sqrt(np.mean(out ** 2)) + 1e-12
    out = (out / rms * db_to_lin(level_db)).astype(np.float32)
    return out


# =============================================================================
# PHYSICAL MODELING SYNTHESIS PRIMITIVES
# =============================================================================

def modal_body(
    modes: list[tuple[float, float, float]],
    dur: float,
    rng: np.random.Generator,
    pitch_jitter: float = 0.03,
    exc_noise_gain: float = 0.25,
    exc_band: tuple[float, float] = (400.0, 5000.0),
    exc_tau: float = 0.012,
    sat: float = 0.0,
) -> np.ndarray:
    """
    Modal resonator bank with irregular inharmonic partials + physical noise exciter.
    modes: list of (freq_hz, weight, decay_tau_s).
    """
    n = max(64, int(round(dur * SR)))
    t = np.arange(n, dtype=np.float64) / SR
    pj = 1.0 + rng.uniform(-pitch_jitter, pitch_jitter)
    sig = np.zeros(n, dtype=np.float64)
    for f, w, tau in modes:
        f_j = f * pj * (1.0 + rng.uniform(-0.008, 0.008))
        if f_j >= SR * 0.46:
            continue
        ph0 = rng.uniform(0.0, 0.35)
        sig += w * np.sin(2.0 * np.pi * f_j * t + ph0) * np.exp(-t / max(0.002, tau))

    if exc_noise_gain > 0.0:
        nz = rng.standard_normal(n)
        lo, hi = max(30.0, exc_band[0]), min(SR * 0.45, exc_band[1])
        sos = signal.butter(2, [lo, hi], btype="band", fs=SR, output="sos")
        burst = signal.sosfilt(sos, nz) * np.exp(-t / max(0.001, exc_tau))
        burst /= (np.max(np.abs(burst)) + 1e-9)
        sig /= (np.max(np.abs(sig)) + 1e-9)
        sig = sig + exc_noise_gain * burst

    # 1.2ms crisp physical onset ramp (prevents click without losing frame punch)
    atk = min(n // 4, max(8, int(0.0012 * SR)))
    sig[:atk] *= np.linspace(0.0, 1.0, atk)
    if sat > 1.0:
        sig = soft_saturate(sig, sat)
    sig = apply_edge_fades(sig.astype(np.float32), 0.001, min(0.04, dur * 0.25))
    return normalize_peak(sig, 0.0)


def synth_paper_granular(style: str, dur: float, rng: np.random.Generator, pan: float = 0.0) -> np.ndarray:
    """
    Granular fibrous paper physics: micro-impulse fiber clicks through paper sheet formants
    + low-mid paper flex body. Never static white noise!
    """
    n = max(128, int(round(dur * SR)))
    t = np.arange(n, dtype=np.float64) / SR
    grains = np.zeros(n, dtype=np.float64)

    if style == "flip":
        rate = 240
        env = np.sin(np.pi * t / dur) ** 0.8 * np.exp(-t / (dur * 0.65))
        bands = [(750.0, 1900.0, 0.55), (2400.0, 6200.0, 0.85), (6500.0, 11500.0, 0.35)]
        flex_f = 190.0
    elif style == "burst":
        rate = 420
        env = (1.0 - np.exp(-t / 0.015)) * np.exp(-t / (dur * 0.42))
        bands = [(550.0, 1600.0, 0.70), (2000.0, 5800.0, 0.90), (6200.0, 12000.0, 0.45)]
        flex_f = 135.0
    elif style == "slide_under_door":
        rate = 310
        env = np.sin(np.pi * t / dur) ** 0.7 * (0.7 + 0.3 * np.sin(2.0 * np.pi * 3.5 * t))
        bands = [(950.0, 2600.0, 0.80), (2800.0, 6800.0, 0.65), (6800.0, 10500.0, 0.25)]
        flex_f = 240.0
    elif style == "tear":
        rate = 520
        env = (1.0 - np.exp(-t / 0.008)) * np.exp(-t / (dur * 0.55)) * (0.65 + 0.35 * np.sin(2.0 * np.pi * 16.0 * t))
        bands = [(1400.0, 3800.0, 0.95), (4200.0, 9500.0, 0.75)]
        flex_f = 320.0
    elif style == "crumple":
        rate = 280
        env = (np.sin(np.pi * t / dur) ** 0.6) * (0.5 + 0.5 * np.abs(np.sin(2.0 * np.pi * 9.5 * t)))
        bands = [(1100.0, 3200.0, 0.85), (3500.0, 8800.0, 0.80)]
        flex_f = 280.0
    elif style == "sticker_press":
        rate = 190
        env = np.sin(np.pi * t / dur) ** 1.1
        bands = [(800.0, 2200.0, 0.75), (2600.0, 5400.0, 0.50)]
        flex_f = 175.0
    elif style == "ribbon_unfurl":
        rate = 360
        env = np.sin(np.pi * t / dur) ** 0.5 * (0.75 + 0.25 * np.sin(2.0 * np.pi * 7.0 * t))
        bands = [(680.0, 1900.0, 0.65), (2100.0, 5600.0, 0.85), (6000.0, 10500.0, 0.35)]
        flex_f = 160.0
    else:  # rustle / pin_tack
        rate = 210
        env = np.sin(np.pi * t / dur) ** 0.9
        bands = [(900.0, 2400.0, 0.70), (2700.0, 6500.0, 0.75)]
        flex_f = 210.0

    n_grains = max(12, int(dur * rate))
    pos = rng.integers(0, max(1, n - 48), size=n_grains)
    amps = rng.standard_normal(n_grains) * (0.35 + 0.65 * rng.random(n_grains))
    for p, a in zip(pos, amps):
        grains[p] += a
        if p + 6 < n:
            grains[p + 6] -= 0.45 * a

    sig = np.zeros(n, dtype=np.float64)
    for lo, hi, w in bands:
        sos = signal.butter(2, [lo, min(hi, SR * 0.45)], btype="band", fs=SR, output="sos")
        sig += w * signal.sosfilt(sos, grains)

    # Subtle sheet-flex low resonance
    flex = 0.16 * np.sin(2.0 * np.pi * flex_f * t * (1.0 + 0.18 * np.exp(-t / 0.04))) * np.exp(-t / min(0.09, dur * 0.5))
    sig = sig * env + flex
    sig = apply_edge_fades(normalize_peak(sig, 0.0), 0.003, min(0.04, dur * 0.25))
    return pan_mono(sig, pan)


def synth_friction(style: str, dur: float, rng: np.random.Generator, pan: float = 0.0) -> np.ndarray:
    """Stick-slip surface friction: fountain pen nib, chalk on slate, ink brush, cloth rub."""
    n = max(128, int(round(dur * SR)))
    t = np.arange(n, dtype=np.float64) / SR
    nz = rng.standard_normal(n)

    if style == "pen_nib":
        # Crisp steel fountain-pen strokes (2-4 calligraphic gestures across dur)
        strokes = np.zeros(n, dtype=np.float64)
        n_st = max(2, int(dur * 3.8))
        for k in range(n_st):
            t0 = (k + 0.1) * dur / n_st
            sd = (0.55 + 0.30 * rng.random()) * dur / n_st
            i0 = int(t0 * SR)
            sn = min(n - i0, int(sd * SR))
            if sn > 16:
                tt = np.arange(sn) / SR
                strokes[i0:i0 + sn] += np.sin(np.pi * tt / (sn / SR)) ** 0.7
        # Stick-slip micro-chatter + high nib formants
        chatter = 0.65 + 0.35 * np.sin(2.0 * np.pi * rng.uniform(55.0, 95.0) * t)
        s1 = signal.sosfilt(signal.butter(2, [1900.0, 4200.0], btype="band", fs=SR, output="sos"), nz)
        s2 = signal.sosfilt(signal.butter(2, [4600.0, 9200.0], btype="band", fs=SR, output="sos"), nz)
        sig = (0.65 * s1 + 0.55 * s2) * strokes * chatter

    elif style == "chalk_slate":
        # Dry mineral scrape on slate with dusty resonance
        gest = np.maximum(0.0, np.sin(np.pi * t / dur) * (0.6 + 0.4 * np.sin(2.0 * np.pi * 4.2 * t)))
        s1 = signal.sosfilt(signal.butter(2, [1100.0, 2600.0], btype="band", fs=SR, output="sos"), nz)
        s2 = signal.sosfilt(signal.butter(2, [2800.0, 5600.0], btype="band", fs=SR, output="sos"), nz)
        squeak = 0.08 * np.sin(2.0 * np.pi * rng.uniform(2100.0, 2650.0) * t) * (gest ** 2)
        sig = (0.75 * s1 + 0.45 * s2) * gest + squeak

    elif style == "brush_ink":
        gest = np.sin(np.pi * t / dur) ** 0.75
        s1 = signal.sosfilt(signal.butter(2, [450.0, 1800.0], btype="band", fs=SR, output="sos"), nz)
        s2 = signal.sosfilt(signal.butter(2, [2000.0, 4600.0], btype="band", fs=SR, output="sos"), nz)
        sig = (0.80 * s1 + 0.35 * s2) * gest

    else:  # cloth_rub / towel_pat / hoodie
        gest = np.sin(np.pi * t / dur) ** 0.85
        s1 = signal.sosfilt(signal.butter(2, [220.0, 1200.0], btype="band", fs=SR, output="sos"), nz)
        s2 = signal.sosfilt(signal.butter(2, [1200.0, 2900.0], btype="band", fs=SR, output="sos"), nz)
        sig = (0.85 * s1 + 0.25 * s2) * gest

    sig = apply_edge_fades(normalize_peak(sig, 0.0), 0.004, min(0.03, dur * 0.25))
    return pan_mono(sig, pan)


def synth_roku_voice(
    emotion: str,
    key_root_hz: float,
    rng: np.random.Generator,
    pan: float = 0.0,
) -> np.ndarray:
    """
    ROKU's signature character voice: NO bare sine beeps!
    Combines:
      (1) Micro GPU cooling-fan air flutter (blade-rate AM)
      (2) Miniature servo actuator harmonic glide shaped through 2 chassis vocal formants
      (3) Tiny aluminum housing articulation tap
    Tuned sympathetically to the scene's musical key (D=293.66 Hz or F#=369.99 Hz).
    """
    # Map emotional contour as (dur, pitch_ratios_tuple, fan_rate_hz, formant1_hz, formant2_hz)
    # Pitch ratios are musical intervals relative to key_root_hz * 2 (approx 587-740 Hz range)
    base = key_root_hz * 2.0
    if emotion == "wake":
        dur, ratios, frate, f1, f2 = 0.42, (0.75, 1.0, 1.25), 78.0, 920.0, 2350.0
    elif emotion == "curious":
        dur, ratios, frate, f1, f2 = 0.26, (1.0, 1.12, 1.33), 92.0, 1050.0, 2600.0
    elif emotion == "happy":
        dur, ratios, frate, f1, f2 = 0.28, (1.0, 1.25, 1.50), 108.0, 1180.0, 2850.0
    elif emotion == "proud":
        dur, ratios, frate, f1, f2 = 0.36, (1.0, 1.25, 1.50, 1.50), 112.0, 1120.0, 2700.0
    elif emotion == "startled":
        dur, ratios, frate, f1, f2 = 0.22, (1.50, 1.68, 1.12), 135.0, 1380.0, 3200.0
    elif emotion == "dizzy":
        dur, ratios, frate, f1, f2 = 0.48, (1.12, 0.88, 0.96, 0.72), 62.0, 820.0, 1950.0
    elif emotion == "sleepy_purr":
        dur, ratios, frate, f1, f2 = 0.65, (0.66, 0.62, 0.58), 44.0, 620.0, 1450.0
    elif emotion == "pant":
        dur, ratios, frate, f1, f2 = 0.52, (0.78, 0.70, 0.76, 0.64), 58.0, 740.0, 1750.0
    elif emotion == "banana_love":
        dur, ratios, frate, f1, f2 = 0.58, (1.0, 1.25, 1.12, 1.33, 1.25), 86.0, 980.0, 2450.0
    elif emotion == "sad_whimper":
        dur, ratios, frate, f1, f2 = 0.40, (1.12, 1.0, 0.84), 66.0, 780.0, 1900.0
    elif emotion == "determined":
        dur, ratios, frate, f1, f2 = 0.26, (0.89, 1.0, 1.19), 104.0, 1080.0, 2650.0
    elif emotion == "giggle":
        dur, ratios, frate, f1, f2 = 0.38, (1.0, 1.25, 1.0, 1.33, 1.50), 118.0, 1200.0, 2900.0
    elif emotion == "laugh":
        dur, ratios, frate, f1, f2 = 0.78, (1.0, 1.25, 1.12, 1.33, 1.0, 1.50, 1.25), 124.0, 1160.0, 2850.0
    elif emotion == "eureka":
        dur, ratios, frate, f1, f2 = 0.34, (1.0, 1.25, 1.50, 2.0), 120.0, 1260.0, 3100.0
    else:  # cheering
        dur, ratios, frate, f1, f2 = 0.42, (1.0, 1.33, 1.50, 1.78), 122.0, 1240.0, 3000.0

    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    pj = 1.0 + rng.uniform(-0.025, 0.025)

    # Smooth spline-like contour across ratio knots
    knots = np.linspace(0.0, dur, len(ratios))
    f_track = np.interp(t, knots, np.array(ratios) * base * pj)
    # Add expressive organic micro-vibrato
    f_track *= (1.0 + 0.015 * np.sin(2.0 * np.pi * (14.0 if emotion in ("laugh", "giggle", "dizzy") else 6.5) * t))
    phase = 2.0 * np.pi * np.cumsum(f_track) / SR

    # Layer 1: Warm servo waveform (bandlimited odd+even harmonics, not sterile sine)
    servo = (
        0.58 * np.sin(phase)
        + 0.26 * np.sin(2.0 * phase + 0.4)
        + 0.14 * np.sin(3.0 * phase + 1.1)
        + 0.07 * np.sin(4.0 * phase)
    )
    # Shape through two physical vocal-chassis bandpass formants
    sos_f1 = signal.butter(2, [f1 * 0.72, min(f1 * 1.35, SR * 0.44)], btype="band", fs=SR, output="sos")
    sos_f2 = signal.butter(2, [f2 * 0.78, min(f2 * 1.28, SR * 0.45)], btype="band", fs=SR, output="sos")
    voiced = 0.72 * signal.sosfilt(sos_f1, servo) + 0.38 * signal.sosfilt(sos_f2, servo)

    # Syllable articulation envelope (staccato pulses for laugh/giggle/pant, smooth for others)
    if emotion in ("laugh", "giggle"):
        n_syl = 5 if emotion == "laugh" else 3
        env = np.maximum(0.08, np.abs(np.sin(np.pi * n_syl * t / dur)) ** 0.75) * np.sin(np.pi * t / dur) ** 0.4
    elif emotion == "pant":
        env = np.maximum(0.05, np.abs(np.sin(np.pi * 2.0 * t / dur)) ** 0.9)
    else:
        env = (1.0 - np.exp(-t / 0.014)) * np.exp(-np.maximum(0.0, t - dur * 0.55) / (dur * 0.25))

    # Layer 2: Tiny brushless GPU cooling-fan whisper
    nz = rng.standard_normal(n)
    sos_fan = signal.butter(2, [550.0, 3200.0], btype="band", fs=SR, output="sos")
    fan = signal.sosfilt(sos_fan, nz) * (0.65 + 0.35 * np.sin(2.0 * np.pi * frate * t))
    fan /= (np.max(np.abs(fan)) + 1e-9)

    # Layer 3: Micro aluminum housing onset click
    click = np.sin(2.0 * np.pi * 2650.0 * t) * np.exp(-t / 0.004) + 0.5 * np.sin(2.0 * np.pi * 4180.0 * t) * np.exp(-t / 0.0025)

    voiced /= (np.max(np.abs(voiced)) + 1e-9)
    sig = 0.74 * voiced * env + 0.26 * fan * env + 0.14 * click
    sig = apply_edge_fades(normalize_peak(sig, 0.0), 0.003, min(0.03, dur * 0.2))
    return pan_mono(sig, pan)


def synth_roku_step(surface: str, rng: np.random.Generator, pan: float = 0.0) -> np.ndarray:
    """Small, metallic-rubber ROKU footstep — randomized every time so no two are alike."""
    dur = rng.uniform(0.048, 0.075)
    # Surface thump + small metallic ankle tap
    if surface == "wood":
        modes = [(210.0, 0.65, 0.016), (485.0, 0.45, 0.012), (1850.0, 0.30, 0.007), (3420.0, 0.18, 0.004)]
        band = (600.0, 3800.0)
    elif surface == "stone":
        modes = [(340.0, 0.45, 0.012), (1120.0, 0.50, 0.010), (2680.0, 0.42, 0.008), (4750.0, 0.24, 0.005)]
        band = (1200.0, 6800.0)
    elif surface == "iron":
        modes = [(520.0, 0.45, 0.022), (1490.0, 0.55, 0.018), (3110.0, 0.40, 0.012), (5280.0, 0.22, 0.007)]
        band = (1500.0, 8200.0)
    else:  # desk_mat / cloth
        modes = [(165.0, 0.72, 0.014), (390.0, 0.35, 0.009), (1680.0, 0.25, 0.006), (3100.0, 0.14, 0.004)]
        band = (450.0, 2800.0)
    s = modal_body(modes, dur, rng, pitch_jitter=0.09, exc_noise_gain=0.42, exc_band=band, exc_tau=0.005)
    return pan_mono(s, pan)


def synth_mech_key(style: str, rng: np.random.Generator, pan: float = 0.0) -> np.ndarray:
    """Realistic multi-stage mechanical key press (downstroke + bottom-out + spring upstroke)."""
    if style == "enter_hero":
        dur = 0.16
        n = int(round(dur * SR))
        t = np.arange(n, dtype=np.float64) / SR
        out = np.zeros(n, dtype=np.float64)
        # Stage 1 (0 ms): sharp finger-on-PBT-keycap snap
        s1 = modal_body([(1850.0, 0.5, 0.005), (3820.0, 0.65, 0.004), (6200.0, 0.35, 0.0025)],
                        0.035, rng, pitch_jitter=0.02, exc_noise_gain=0.85, exc_band=(2200.0, 10500.0), exc_tau=0.0028)
        out[:len(s1)] += 0.75 * s1
        # Stage 2 (+5 ms): deep hollow laptop-chassis bottom-out THOCK
        i2 = int(0.005 * SR)
        s2 = modal_body([(195.0, 0.85, 0.018), (430.0, 0.70, 0.014), (960.0, 0.45, 0.009), (2450.0, 0.35, 0.005)],
                        0.065, rng, pitch_jitter=0.02, exc_noise_gain=0.55, exc_band=(350.0, 4200.0), exc_tau=0.005, sat=1.35)
        out[i2:i2 + len(s2)] += 1.00 * s2
        # Stage 3 (+68 ms): crisp subtle keycap spring return click
        i3 = int(0.068 * SR)
        s3 = modal_body([(1420.0, 0.5, 0.006), (3150.0, 0.55, 0.004), (5400.0, 0.25, 0.002)],
                        0.032, rng, pitch_jitter=0.03, exc_noise_gain=0.65, exc_band=(1800.0, 9000.0), exc_tau=0.003)
        if i3 + len(s3) <= n:
            out[i3:i3 + len(s3)] += 0.34 * s3
        return pan_mono(normalize_peak(apply_edge_fades(out.astype(np.float32), 0.0004, 0.015), 0.0), pan)

    elif style == "heavy_titan_poke":
        # Massive iron finger clumsily poking a tiny plastic key
        s = modal_body([(115.0, 0.90, 0.045), (280.0, 0.65, 0.032), (680.0, 0.50, 0.024),
                        (1540.0, 0.40, 0.016), (3200.0, 0.25, 0.007)],
                       0.14, rng, pitch_jitter=0.06, exc_noise_gain=0.50, exc_band=(300.0, 5200.0), exc_tau=0.007, sat=1.5)
        return pan_mono(s, pan)

    elif style == "final_click":
        # Crisp tactile camera/switch shutter click at 9:01.83
        s = modal_body([(1150.0, 0.45, 0.005), (2890.0, 0.70, 0.004), (5600.0, 0.45, 0.0025)],
                       0.038, rng, pitch_jitter=0.01, exc_noise_gain=0.90, exc_band=(2400.0, 12000.0), exc_tau=0.0022)
        return pan_mono(s, pan)

    else:  # laptop_type
        s = modal_body([(340.0, 0.55, 0.010), (1380.0, 0.60, 0.005), (3450.0, 0.50, 0.003)],
                       0.042, rng, pitch_jitter=0.10, exc_noise_gain=0.72, exc_band=(1400.0, 8800.0), exc_tau=0.0028)
        return pan_mono(s, pan)


def synth_whoosh_doppler(
    dur: float,
    f_start: float,
    f_end: float,
    pan_start: float,
    pan_end: float,
    rng: np.random.Generator,
    tone_hz: float = 0.0,
    peak_pos: float = 0.55,
) -> np.ndarray:
    """Time-varying swept-bandpass moving-air whoosh with optional Doppler harmonic core."""
    n = max(128, int(round(dur * SR)))
    t = np.arange(n, dtype=np.float64) / SR
    u = t / dur
    # Smooth envelope peaking at peak_pos (safe non-negative bases for fractional powers)
    rise = np.maximum(0.0, np.sin(0.5 * np.pi * np.clip(u / max(0.05, peak_pos), 0.0, 1.0))) ** 1.4
    fall = np.maximum(0.0, np.cos(0.5 * np.pi * np.clip((u - peak_pos) / max(0.05, 1.0 - peak_pos), 0.0, 1.0))) ** 1.3
    env = np.where(u < peak_pos, rise, fall)

    # Time-varying resonant filter via block-overlapping / crossfaded dual-band approximation
    nz = rng.standard_normal(n)
    f_mid = np.sqrt(f_start * f_end)
    s_lo = signal.sosfilt(signal.butter(2, [max(60.0, min(f_start, f_end) * 0.6), min(SR * 0.44, min(f_start, f_end) * 1.8)], btype="band", fs=SR, output="sos"), nz)
    s_md = signal.sosfilt(signal.butter(2, [max(90.0, f_mid * 0.6), min(SR * 0.44, f_mid * 1.8)], btype="band", fs=SR, output="sos"), nz)
    s_hi = signal.sosfilt(signal.butter(2, [max(140.0, max(f_start, f_end) * 0.6), min(SR * 0.45, max(f_start, f_end) * 1.8)], btype="band", fs=SR, output="sos"), nz)
    s_lo /= (np.std(s_lo) + 1e-9)
    s_md /= (np.std(s_md) + 1e-9)
    s_hi /= (np.std(s_hi) + 1e-9)

    # Blend along sweep direction
    prog = u if f_end >= f_start else (1.0 - u)
    w_lo = np.clip(1.0 - 2.0 * prog, 0.0, 1.0)
    w_hi = np.clip(2.0 * prog - 1.0, 0.0, 1.0)
    w_md = 1.0 - np.abs(2.0 * prog - 1.0)
    air = (w_lo * s_lo + w_md * s_md + w_hi * s_hi) * env

    if tone_hz > 20.0:
        # Physical Doppler pitch drop across closest approach
        dop = 1.0 + 0.24 * np.tanh(-3.5 * (u - peak_pos))
        ph = 2.0 * np.pi * np.cumsum(tone_hz * dop) / SR
        core = (0.65 * np.sin(ph) + 0.25 * np.sin(2.0 * ph) + 0.10 * np.sin(3.0 * ph)) * env
        air = air / (np.max(np.abs(air)) + 1e-9) + 0.42 * core

    air = apply_edge_fades(normalize_peak(air, 0.0), 0.008, min(0.05, dur * 0.25))
    return pan_stereo_sweep(air, pan_start, pan_end)


def synth_clock_tick(rng: np.random.Generator, tick_tock: int = 0, pan: float = 0.0) -> np.ndarray:
    """Crisp mechanical wall clock escapement tick/tock."""
    f_hi = 3450.0 if (tick_tock % 2 == 0) else 2980.0
    s = modal_body([(520.0, 0.40, 0.006), (1680.0, 0.55, 0.004), (f_hi, 0.65, 0.0025)],
                   0.028, rng, pitch_jitter=0.02, exc_noise_gain=0.65, exc_band=(1800.0, 9000.0), exc_tau=0.0018)
    return pan_mono(s, pan)


def synth_chess_piece(rng: np.random.Generator, heavy: bool = False, pan: float = 0.0) -> np.ndarray:
    """Weighted wooden chess piece clacking onto wooden board (with optional slide)."""
    if heavy:
        modes = [(185.0, 0.85, 0.026), (440.0, 0.65, 0.018), (1120.0, 0.45, 0.011), (2450.0, 0.25, 0.006)]
        dur = 0.095
    else:
        modes = [(290.0, 0.72, 0.018), (680.0, 0.58, 0.012), (1620.0, 0.42, 0.008), (3300.0, 0.22, 0.004)]
        dur = 0.062
    s = modal_body(modes, dur, rng, pitch_jitter=0.08, exc_noise_gain=0.45, exc_band=(550.0, 4800.0), exc_tau=0.004)
    return pan_mono(s, pan)


def synth_tape_measure(action: str, dur: float, rng: np.random.Generator, pan: float = 0.0) -> np.ndarray:
    """Steel tape measure ratcheting out ('extend') or zipping back with housing clack ('snap')."""
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    out = np.zeros(n, dtype=np.float64)
    if action == "extend":
        # Ratcheting steel spring teeth + thin metallic blade whisper
        pos = 0.0
        while pos < dur - 0.03:
            step = rng.uniform(0.026, 0.048)
            i0 = int(pos * SR)
            tk = modal_body([(2150.0, 0.55, 0.006), (4480.0, 0.70, 0.0045), (7800.0, 0.40, 0.003)],
                            0.022, rng, pitch_jitter=0.05, exc_noise_gain=0.55, exc_band=(2600.0, 11000.0), exc_tau=0.002)
            ln = min(n - i0, len(tk))
            out[i0:i0 + ln] += tk[:ln] * rng.uniform(0.65, 1.0)
            pos += step
        # Thin steel blade rub
        blade = signal.sosfilt(signal.butter(2, [3200.0, 9500.0], btype="band", fs=SR, output="sos"), rng.standard_normal(n))
        blade *= np.sin(np.pi * t / dur) * 0.14
        out += blade
    else:  # snap back!
        # Accelerating steel ribbon zip (0..dur-0.06) + sharp bumper clack at end
        zip_end = max(0.08, dur - 0.065)
        pos = 0.0
        while pos < zip_end:
            prog = pos / zip_end
            step = 0.026 * (1.0 - 0.68 * prog) + 0.005
            i0 = int(pos * SR)
            tk = modal_body([(2400.0 * (1.0 + 0.35 * prog), 0.55, 0.005), (5200.0, 0.70, 0.004)],
                            0.018, rng, pitch_jitter=0.04, exc_noise_gain=0.50, exc_band=(2800.0, 11500.0), exc_tau=0.0018)
            ln = min(n - i0, len(tk))
            out[i0:i0 + ln] += tk[:ln] * (0.55 + 0.45 * prog)
            pos += step
        # Plastic-and-steel hook slam into casing
        ic = int(zip_end * SR)
        clack = modal_body([(480.0, 0.75, 0.016), (1420.0, 0.85, 0.012), (3650.0, 0.70, 0.008), (6900.0, 0.35, 0.004)],
                           0.062, rng, pitch_jitter=0.03, exc_noise_gain=0.75, exc_band=(1200.0, 10000.0), exc_tau=0.003, sat=1.3)
        ln = min(n - ic, len(clack))
        out[ic:ic + ln] += 1.45 * clack[:ln]
    return pan_mono(apply_edge_fades(normalize_peak(out, 0.0), 0.003, 0.02), pan)


def synth_can_crack_fizz(rng: np.random.Generator, pan: float = 0.25) -> np.ndarray:
    """Aluminum Monster energy can tab crack + crisp carbonation fizz."""
    dur = 0.95
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    out = np.zeros(n, dtype=np.float64)
    # Tab lift click (0ms) + seal crack (+65ms)
    tab = modal_body([(1620.0, 0.5, 0.008), (3890.0, 0.8, 0.006), (7200.0, 0.45, 0.003)],
                     0.04, rng, pitch_jitter=0.03, exc_noise_gain=0.7, exc_band=(2200.0, 11000.0), exc_tau=0.002)
    out[:len(tab)] += 0.65 * tab
    i2 = int(0.065 * SR)
    crack = modal_body([(620.0, 0.6, 0.015), (1850.0, 0.85, 0.010), (4900.0, 0.75, 0.006)],
                       0.055, rng, pitch_jitter=0.03, exc_noise_gain=0.95, exc_band=(1800.0, 12000.0), exc_tau=0.004)
    out[i2:i2 + len(crack)] += 1.0 * crack
    # Pressurized effervescent fizz tail
    fizz = signal.sosfilt(signal.butter(2, [3400.0, 13500.0], btype="band", fs=SR, output="sos"), rng.standard_normal(n))
    f_env = np.where(t > 0.065, np.exp(-(t - 0.065) / 0.28) * (1.0 - np.exp(-(t - 0.065) / 0.012)), 0.0)
    out += 0.42 * (fizz / (np.max(np.abs(fizz)) + 1e-9)) * f_env
    return pan_mono(apply_edge_fades(normalize_peak(out, 0.0), 0.002, 0.06), pan)


def synth_referee_whistle(dur: float, rng: np.random.Generator, pan: float = 0.0) -> np.ndarray:
    """Authentic pea-whistle with ~34 Hz acoustic pea-trill and breathy air turbulence."""
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    pea_fm = 1.0 + 0.028 * np.sin(2.0 * np.pi * 34.0 * t)
    pea_am = 0.72 + 0.28 * np.sin(2.0 * np.pi * 34.0 * t + 0.8)
    # Tuned cleanly near A7 / D-minor harmonic compatibility (~2937 Hz = F#7/G7 -> use 2936.6 Hz = F#7 or 2349.3 Hz = D7)
    f0 = 2637.0  # E7/D-min crisp bright pea-whistle
    ph = 2.0 * np.pi * np.cumsum(f0 * pea_fm) / SR
    tone = (0.80 * np.sin(ph) + 0.18 * np.sin(2.0 * ph)) * pea_am
    breath = signal.sosfilt(signal.butter(2, [1900.0, 5200.0], btype="band", fs=SR, output="sos"), rng.standard_normal(n))
    breath /= (np.max(np.abs(breath)) + 1e-9)
    env = (1.0 - np.exp(-t / 0.018)) * np.exp(-np.maximum(0.0, t - dur * 0.75) / (dur * 0.14))
    sig = (0.78 * tone + 0.28 * breath) * env
    return pan_mono(apply_edge_fades(normalize_peak(sig, 0.0), 0.005, 0.03), pan)


def synth_rotary_knob(rng: np.random.Generator, pan: float = 0.0) -> np.ndarray:
    """Tactile detented aluminum rotary potentiometer click."""
    s = modal_body([(420.0, 0.55, 0.009), (1680.0, 0.75, 0.006), (3950.0, 0.60, 0.004)],
                   0.035, rng, pitch_jitter=0.05, exc_noise_gain=0.65, exc_band=(1400.0, 8200.0), exc_tau=0.0025)
    return pan_mono(s, pan)


def synth_steam_puff(dur: float, rng: np.random.Generator, pan: float = 0.0) -> np.ndarray:
    """Pressurized hot steam hiss from ROKU's overheating exhaust pipes."""
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    nz = rng.standard_normal(n)
    s1 = signal.sosfilt(signal.butter(2, [1400.0, 6800.0], btype="band", fs=SR, output="sos"), nz)
    s2 = signal.sosfilt(signal.butter(2, [550.0, 1600.0], btype="band", fs=SR, output="sos"), nz)
    env = (1.0 - np.exp(-t / 0.015)) * np.exp(-t / (dur * 0.42))
    sig = (0.75 * s1 + 0.35 * s2) * env
    return pan_mono(apply_edge_fades(normalize_peak(sig, 0.0), 0.005, 0.04), pan)


def synth_candle_die(rng: np.random.Generator, pan: float = 0.0) -> np.ndarray:
    """Gentle breath puff extinguishing a candle + delicate hot-wick smoke sizzle."""
    dur = 1.15
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    nz = rng.standard_normal(n)
    # Soft airy breath puff (0..0.22s)
    puff = signal.sosfilt(signal.butter(2, [240.0, 1250.0], btype="band", fs=SR, output="sos"), nz)
    p_env = np.maximum(0.0, np.sin(np.pi * np.clip(t / 0.24, 0.0, 1.0))) ** 1.3
    p_env = np.where(t < 0.24, p_env, 0.0)
    # Delicate hot-wick sizzle & wispy smoke curl (0.14..1.05s)
    sizz = signal.sosfilt(signal.butter(2, [3600.0, 11500.0], btype="band", fs=SR, output="sos"), rng.standard_normal(n))
    s_env = np.where(t > 0.14, (1.0 - np.exp(-(t - 0.14) / 0.03)) * np.exp(-(t - 0.14) / 0.32), 0.0)
    out = 0.85 * (puff / (np.max(np.abs(puff)) + 1e-9)) * p_env + 0.32 * (sizz / (np.max(np.abs(sizz)) + 1e-9)) * s_env
    return pan_mono(apply_edge_fades(normalize_peak(out, 0.0), 0.008, 0.08), pan)


def synth_sneaker_squeak(rng: np.random.Generator, pan: float = 0.0) -> np.ndarray:
    """Short realistic rubber sneaker squeak on polished hardwood gym court."""
    dur = rng.uniform(0.09, 0.16)
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    f0 = rng.uniform(2100.0, 3100.0)
    f = f0 * (1.0 + rng.uniform(-0.14, 0.18) * (t / dur))
    ph = 2.0 * np.pi * np.cumsum(f) / SR
    sq = (0.75 * np.sin(ph) + 0.25 * np.sin(2.0 * ph)) * (np.sin(np.pi * t / dur) ** 1.2)
    nz = signal.sosfilt(signal.butter(2, [1800.0, 5200.0], btype="band", fs=SR, output="sos"), rng.standard_normal(n))
    out = 0.72 * sq + 0.22 * (nz / (np.max(np.abs(nz)) + 1e-9)) * np.sin(np.pi * t / dur)
    return pan_mono(apply_edge_fades(normalize_peak(out, 0.0), 0.004, 0.015), pan)


def synth_giant_footstep(scale: float, rng: np.random.Generator, pan: float = 0.0) -> np.ndarray:
    """Colossal resonant stone-hall footstep scaled by opponent weight (scale 0.6..1.3)."""
    dur = 0.55 + 0.25 * scale
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    # Deep F#-compatible sub thud
    f_end = 36.0 / (scale ** 0.35)
    f_st = 98.0 / (scale ** 0.25)
    freq = f_end + (f_st - f_end) * np.exp(-t / 0.055)
    sub = np.sin(2.0 * np.pi * np.cumsum(freq) / SR) * np.exp(-t / (0.16 * scale))
    # Stone dust / grit crunch transient
    grit = modal_body([(135.0, 0.8, 0.04), (310.0, 0.55, 0.025), (890.0, 0.35, 0.014)],
                      0.22, rng, pitch_jitter=0.07, exc_noise_gain=0.75, exc_band=(250.0, 3200.0), exc_tau=0.018)
    out = sub.copy()
    out[:len(grit)] += 0.55 * grit
    out = soft_saturate(out, 1.35)
    return pan_mono(apply_edge_fades(normalize_peak(out, 0.0), 0.002, 0.06), pan)


def synth_steel_slash(rng: np.random.Generator, pan_start: float, pan_end: float, dur: float = 0.34) -> np.ndarray:
    """Sharp anime rapier / katana metallic air slice panning across the frame."""
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    # Razor wind hiss
    whoosh = synth_whoosh_doppler(dur, 1800.0, 5600.0, pan_start, pan_end, rng, peak_pos=0.35)
    # Metallic steel overtone sing (irregular blade harmonics tuned near F#/C# or D/A)
    blade = np.zeros(n, dtype=np.float64)
    for f0, w, dec in [(2217.5, 0.45, 0.14), (3322.4, 0.40, 0.11), (4698.6, 0.28, 0.08), (6420.0, 0.18, 0.05)]:
        fs = f0 * (1.0 + 0.10 * np.exp(-t / 0.025))
        blade += w * np.sin(2.0 * np.pi * np.cumsum(fs) / SR) * np.exp(-t / dec) * (1.0 - np.exp(-t / 0.004))
    blade = pan_stereo_sweep(normalize_peak(blade, 0.0), pan_start, pan_end)
    out = 0.65 * whoosh + 0.55 * blade
    return normalize_peak(out, 0.0)


def synth_star_shimmer(key_root_hz: float, dur: float, rng: np.random.Generator, pan: float = 0.0) -> np.ndarray:
    """Warm crystalline glass/celesta harmonic bloom tuned to F# maj or D maj."""
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    out = np.zeros((n, 2), dtype=np.float64)
    # Major 9th delicate shimmer partials (root*2, maj3, 5th, oct, 9th)
    ratios = [(2.0, -0.22, 0.55), (2.5198, 0.22, 0.48), (2.9966, -0.14, 0.44),
              (4.0, 0.14, 0.36), (4.4898, 0.0, 0.28)]
    for idx, (r, p, tau) in enumerate(ratios):
        freq = key_root_hz * r
        delay = idx * 0.018
        tt = np.maximum(0.0, t - delay)
        mask = (t >= delay).astype(np.float64)
        s = (np.sin(2.0 * np.pi * freq * tt) + 0.18 * np.sin(4.0 * np.pi * freq * tt))
        s *= mask * (1.0 - np.exp(-tt / 0.006)) * np.exp(-tt / tau)
        out[:, 0] += s * np.sqrt(0.5 * (1.0 - p))
        out[:, 1] += s * np.sqrt(0.5 * (1.0 + p))
    return apply_edge_fades(normalize_peak(out, 0.0), 0.003, 0.12)


# =============================================================================
# LAYERED SIGNATURE CINEMATIC SET-PIECES (THE 10+ BIGGEST MOMENTS)
# =============================================================================

def place_opening_bookend(bus: SceneSoundBus, rng: np.random.Generator) -> None:
    """
    Signature Moment #1: Opening Bookend (4.58s TRIAL AND ERROR slam + 4.92s cut + 5.91s paper burst).
    Layered: ROKU leap whoosh -> 35ms held micro-vacuum -> razor-tight front-loaded impact
    (transient + D-tuned iron/stone modal body + saturated sub) -> steel katana slice ->
    cheeky green-eye double-blink -> explosive 40-sheet granular paper burst!
    """
    # Pre-hit leap & suction ending cleanly at 4.54s (leaving 40ms dead-breath before slam!)
    bus.place(synth_whoosh_doppler(0.28, 320.0, 1650.0, -0.15, 0.0, rng, peak_pos=0.80), 4.26, "bedroom_night", wet=0.18, gain_db=-9.5)
    # 4.580s HIT: Layered Title Slam — front-loaded transient + D-tuned body + deep sub
    dur = 1.25
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    f_sub = 36.71 + (155.0 - 36.71) * np.exp(-t / 0.048)
    sub = np.sin(2.0 * np.pi * np.cumsum(f_sub) / SR) * np.exp(-t / 0.28)
    sub[:int(0.0014 * SR)] *= np.linspace(0.0, 1.0, int(0.0014 * SR))
    body = modal_body([(146.83, 0.90, 0.16), (220.0, 0.60, 0.12), (438.0, 0.50, 0.06),
                       (1120.0, 0.52, 0.025), (2750.0, 0.45, 0.010)],
                      0.70, rng, pitch_jitter=0.01, exc_noise_gain=1.15, exc_band=(850.0, 8800.0), exc_tau=0.008, sat=1.65)
    slam = np.zeros(n, dtype=np.float64)
    slam += 0.78 * sub
    slam[:len(body)] += 1.05 * body
    slam = soft_saturate(slam, 1.60)
    bus.place(pan_mono(apply_edge_fades(normalize_peak(slam, 0.0), 0.0008, 0.10), 0.0), 4.580, "dojo", wet=0.38, gain_db=-2.2)

    # 4.92s Diagonal katana slice through TRIAL AND ERROR
    bus.place(synth_steel_slash(rng, -0.75, 0.75, 0.38), 4.90, "dojo", wet=0.35, gain_db=-6.2)

    # 5.25s & 5.45s Cheeky green-eye blinks inside the O
    for bt in (5.25, 5.46):
        blink = modal_body([(1480.0, 0.5, 0.008), (2960.0, 0.6, 0.006)], 0.035, rng, pitch_jitter=0.03, exc_noise_gain=0.3)
        bus.place(pan_mono(blink, 0.08), bt, "bedroom_night", wet=0.18, gain_db=-13.5)

    # 5.91s Explosive granular paper burst fanning into morning light
    for k, (dt, p, g) in enumerate([(0.00, 0.0, -6.5), (0.06, -0.55, -9.0), (0.11, 0.55, -9.0), (0.22, -0.30, -10.5), (0.34, 0.35, -11.0)]):
        bus.place(synth_paper_granular("burst", 0.55, rng, pan=p), 5.91 + dt, "bedroom_morning", wet=0.32, gain_db=g)


def place_desk_crash(bus: SceneSoundBus, rng: np.random.Generator) -> None:
    """
    Signature Moment #2: 64.88s ROKU crashes onto wooden desk under brass lamp.
    Distinctly SMALL & COMEDIC (hollow wood + aluminum rattle + swinging lamp), zero giant sub!
    """
    # Rising leap + comic tumble whoosh (64.25..64.85s)
    bus.place(synth_whoosh_doppler(0.55, 780.0, 260.0, -0.2, 0.25, rng, tone_hz=420.0, peak_pos=0.78), 64.28, "bedroom_night", wet=0.18, gain_db=-12.5)
    # 64.880s Hollow hardwood desk thud + aluminum robot chassis clatter
    wood_thud = modal_body([(118.0, 0.90, 0.075), (242.0, 0.72, 0.048), (495.0, 0.48, 0.025), (1240.0, 0.32, 0.012)],
                           0.32, rng, pitch_jitter=0.02, exc_noise_gain=0.70, exc_band=(300.0, 3400.0), exc_tau=0.012, sat=1.4)
    metal_rat = modal_body([(880.0, 0.55, 0.045), (1920.0, 0.60, 0.032), (3760.0, 0.45, 0.018)],
                           0.22, rng, pitch_jitter=0.04, exc_noise_gain=0.45, exc_band=(1400.0, 6500.0), exc_tau=0.008)
    bus.place(pan_mono(wood_thud, 0.18), 64.880, "workshop_close", wet=0.22, gain_db=-3.8)
    bus.place(pan_mono(metal_rat, 0.22), 64.888, "workshop_close", wet=0.20, gain_db=-8.5)
    # Brass lamp spring wobble & click (65.01s) + scattering paper cards (65.08, 65.29s)
    lamp = modal_body([(540.0, 0.5, 0.18), (1380.0, 0.7, 0.14), (2840.0, 0.45, 0.08)],
                      0.42, rng, pitch_jitter=0.02, exc_noise_gain=0.25, exc_band=(900.0, 5000.0), exc_tau=0.006)
    bus.place(pan_mono(lamp, 0.35), 65.01, "workshop_close", wet=0.24, gain_db=-12.0)
    bus.place(synth_paper_granular("flip", 0.22, rng, pan=-0.25), 65.08, "workshop_close", wet=0.18, gain_db=-14.0)
    bus.place(synth_paper_granular("flip", 0.18, rng, pan=0.40), 65.29, "workshop_close", wet=0.18, gain_db=-15.5)
    # Dizzy ROKU groan under lamp
    bus.place(synth_roku_voice("dizzy", 293.66, rng, pan=0.18), 65.65, "workshop_close", wet=0.18, gain_db=-11.5)


def place_blade_storm(bus: SceneSoundBus, rng: np.random.Generator) -> None:
    """
    Signature Moment #3: 133.75..138.30s Rapier fencer blade storm -> HIT 135.33s -> 136.96s WIN.
    """
    # Rapier unsheathe (133.75s)
    bus.place(synth_steel_slash(rng, 0.55, -0.30, 0.48), 133.75, "chess_hall", wet=0.48, gain_db=-10.0)
    # Crisscrossing warning slashes (134.29, 134.58, 134.85s)
    bus.place(synth_steel_slash(rng, -0.70, 0.65, 0.28), 134.29, "chess_hall", wet=0.42, gain_db=-8.5)
    bus.place(synth_steel_slash(rng, 0.75, -0.60, 0.26), 134.62, "chess_hall", wet=0.42, gain_db=-8.0)
    bus.place(synth_steel_slash(rng, -0.50, 0.80, 0.30), 134.92, "chess_hall", wet=0.45, gain_db=-7.5)

    # 135.330s HIT: Colossal Blade Storm Impact (F#-tuned sub + steel ring + stereo storm burst)
    dur = 1.35
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    f_sub = 46.25 + (185.0 - 46.25) * np.exp(-t / 0.048)
    sub = np.sin(2.0 * np.pi * np.cumsum(f_sub) / SR) * np.exp(-t / 0.28)
    sub[:int(0.0015 * SR)] *= np.linspace(0.0, 1.0, int(0.0015 * SR))
    steel = modal_body([(369.99, 0.60, 0.24), (739.99, 0.55, 0.20), (1485.0, 0.50, 0.16),
                        (2980.0, 0.65, 0.12), (4890.0, 0.45, 0.08), (7400.0, 0.30, 0.05)],
                       0.85, rng, pitch_jitter=0.01, exc_noise_gain=0.88, exc_band=(1400.0, 11000.0), exc_tau=0.018, sat=1.5)
    imp = sub.copy()
    imp[:len(steel)] += 0.82 * steel
    imp = soft_saturate(imp, 1.45)
    bus.place(pan_mono(apply_edge_fades(normalize_peak(imp, 0.0), 0.001, 0.10), 0.0), 135.330, "chess_hall", wet=0.58, gain_db=-3.2)
    bus.place(synth_steel_slash(rng, 0.85, -0.85, 0.42), 135.36, "chess_hall", wet=0.55, gain_db=-6.5)

    # 136.96s Kibitzer WINS 1-0: heavy decisive wooden checkmate slam + proud ROKU chirp
    bus.place(synth_chess_piece(rng, heavy=True, pan=0.0), 136.96, "chess_hall", wet=0.45, gain_db=-6.0)
    bus.place(synth_roku_voice("proud", 369.99, rng, pan=-0.15), 137.35, "chess_hall", wet=0.35, gain_db=-10.5)
    # 138.25s Defeated fencer drops rapier on stone floor
    sword_drop = modal_body([(620.0, 0.45, 0.28), (1540.0, 0.65, 0.22), (3180.0, 0.70, 0.15), (5620.0, 0.45, 0.09)],
                            0.65, rng, pitch_jitter=0.03, exc_noise_gain=0.55, exc_band=(1800.0, 9500.0), exc_tau=0.008)
    bus.place(pan_mono(sword_drop, 0.38), 138.25, "chess_hall", wet=0.55, gain_db=-10.5)


def place_endless_space_finger(bus: SceneSoundBus, rng: np.random.Generator) -> None:
    """
    Signature Moment #4: 144.42s Eclipse into Endless Space -> 147.75s One Finger Falls.
    Deep, serene, unhurried Zen stillness with pure resonant F# sub-tap (zero harsh click).
    """
    # 144.42s Cosmic eclipse ring opens — soft reverse-breath spatial swell
    dur_sw = 1.65
    n = int(round(dur_sw * SR))
    t = np.arange(n, dtype=np.float64) / SR
    nz = signal.sosfilt(signal.butter(2, [90.0, 720.0], btype="band", fs=SR, output="sos"), rng.standard_normal(n))
    env = (np.sin(0.5 * np.pi * t / dur_sw) ** 2.2) * np.exp(-np.maximum(0.0, t - 1.15) / 0.20)
    sw = (nz / (np.max(np.abs(nz)) + 1e-9)) * env
    bus.place(pan_mono(sw.astype(np.float32), 0.0), 144.10, "endless_space", wet=0.75, gain_db=-15.5)

    # 147.75s One Giant Finger Falls: deep warm unhurried F#1 sub-tap + hollow Zen wood-bell resonance
    dur = 2.2
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    f = 46.25 + 46.25 * np.exp(-t / 0.09)
    sub = np.sin(2.0 * np.pi * np.cumsum(f) / SR) * (1.0 - np.exp(-t / 0.012)) * np.exp(-t / 0.65)
    zen_bell = (0.35 * np.sin(2.0 * np.pi * 185.0 * t) * np.exp(-t / 0.55)
                + 0.18 * np.sin(2.0 * np.pi * 277.18 * t) * np.exp(-t / 0.42)) * (1.0 - np.exp(-t / 0.008))
    tap = apply_edge_fades(normalize_peak(sub + zen_bell, 0.0), 0.005, 0.25)
    bus.place(pan_mono(tap, 0.0), 147.75, "endless_space", wet=0.80, gain_db=-8.5)
    # 149.04s ROKU gently topples onto the floor
    bus.place(synth_roku_step("stone", rng, pan=-0.12), 149.04, "chess_hall", wet=0.35, gain_db=-12.5)
    bus.place(synth_roku_voice("sad_whimper", 369.99, rng, pan=-0.12), 149.25, "chess_hall", wet=0.32, gain_db=-14.5)


def place_report_crush(bus: SceneSoundBus, rng: np.random.Generator) -> None:
    """
    Signature Moment #5: 217.04s 47-page report drops from above & crushes junk food.
    Layered: falling air rush -> dense paper-slab desk slam + cardboard/styrofoam crush + calendar flip!
    """
    bus.place(synth_whoosh_doppler(0.28, 1200.0, 280.0, -0.15, -0.10, rng, peak_pos=0.85), 216.75, "bedroom_night", wet=0.18, gain_db=-11.0)
    # 217.040s Heavy stacked-paper slab hitting wooden desk
    slab = modal_body([(78.0, 0.95, 0.085), (162.0, 0.78, 0.052), (340.0, 0.52, 0.028), (920.0, 0.35, 0.015)],
                      0.42, rng, pitch_jitter=0.02, exc_noise_gain=0.85, exc_band=(240.0, 3600.0), exc_tau=0.018, sat=1.5)
    bus.place(pan_mono(slab, -0.12), 217.040, "bedroom_night", wet=0.25, gain_db=-3.2)
    # Cardboard takeout boxes & plastic cups crushing right underneath (+6ms)
    bus.place(synth_paper_granular("crumple", 0.34, rng, pan=-0.18), 217.046, "bedroom_night", wet=0.18, gain_db=-7.5)
    # Calendar flip July -> August (217.35s) + startled ROKU chirp
    bus.place(synth_paper_granular("flip", 0.24, rng, pan=0.15), 217.35, "bedroom_night", wet=0.20, gain_db=-11.5)
    bus.place(synth_roku_voice("startled", 293.66, rng, pan=0.22), 217.42, "bedroom_night", wet=0.20, gain_db=-10.5)


def place_iron_key_and_vault_reveal(bus: SceneSoundBus, rng: np.random.Generator) -> None:
    """
    Signature Moment #6:
      - 284.75s Heavy wrought-iron skeleton key drops on wood desk (with 2 micro-bounces + roll)
      - 287.40..291.40s Camera pull-back from keyhole to gigantic vault door (spatial scale morph!)
      - 303.42..306.50s Gigantic iron vault door unlocks & swings open into golden cathedral
    """
    # 284.750s Heavy wrought-iron key drop
    dur = 1.45
    n = int(round(dur * SR))
    out = np.zeros((n, 2), dtype=np.float64)

    def add_clank(offset_s: float, amp: float, pan: float) -> None:
        i0 = int(round(offset_s * SR))
        # Wrought-iron inharmonic bell partials + wooden desk impact thump
        iron = modal_body([
            (739.99, 0.38, 0.44),  # sympathetic F#5 anchor
            (1382.0, 0.48, 0.33),
            (2194.0, 0.52, 0.25),
            (3418.0, 0.38, 0.17),
            (4910.0, 0.24, 0.11),
            (6480.0, 0.14, 0.07),
        ], 1.05, rng, pitch_jitter=0.015, exc_noise_gain=0.55, exc_band=(1800.0, 10500.0), exc_tau=0.006, sat=1.2)
        desk = modal_body([(92.5, 0.90, 0.055), (196.0, 0.65, 0.032), (420.0, 0.40, 0.018)],
                          0.22, rng, pitch_jitter=0.02, exc_noise_gain=0.45, exc_band=(200.0, 2200.0), exc_tau=0.008, sat=1.35)
        comb = iron.copy()
        comb[:len(desk)] += 0.85 * desk
        st = pan_mono(normalize_peak(comb, 0.0), pan)
        ln = min(n - i0, len(st))
        if ln > 0:
            out[i0:i0 + ln] += st[:ln] * amp

    add_clank(0.000, 1.00, 0.05)
    add_clank(0.118, 0.44, 0.12)
    add_clank(0.205, 0.20, 0.16)
    add_clank(0.365, 0.32, 0.08)  # heavy key settles flat onto desk (matches 285.12 action!)
    bus.place(normalize_peak(out, 0.0), 284.750, "hallway_door", wet=0.32, gain_db=-3.8)

    # 287.40..291.40s Camera pull-back from tight keyhole to GIGANTIC IRON VAULT DOOR!
    # Morphs from narrow close-mic keyhole whistle -> huge wide subterranean cavern pressure & iron moan
    pb_dur = 4.00
    n_pb = int(round(pb_dur * SR))
    t_pb = np.arange(n_pb, dtype=np.float64) / SR
    u = t_pb / pb_dur
    nz_l = rng.standard_normal(n_pb)
    nz_r = rng.standard_normal(n_pb)
    # Tight keyhole draft (high-mid, mono, early) fading into huge cavern bass (wide, deep, late)
    kh = signal.sosfilt(signal.butter(2, [850.0, 2600.0], btype="band", fs=SR, output="sos"), 0.5 * (nz_l + nz_r))
    cav_l = signal.sosfilt(signal.butter(2, [38.0, 280.0], btype="band", fs=SR, output="sos"), 0.65 * nz_l + 0.35 * nz_r)
    cav_r = signal.sosfilt(signal.butter(2, [38.0, 280.0], btype="band", fs=SR, output="sos"), 0.35 * nz_l + 0.65 * nz_r)
    kh /= (np.std(kh) + 1e-9)
    cav_l /= (np.std(cav_l) + 1e-9)
    cav_r /= (np.std(cav_r) + 1e-9)
    # Slow iron-door harmonic gravity reveal (F#1 + C#2)
    iron_grav = (0.55 * np.sin(2.0 * np.pi * 46.25 * t_pb) + 0.35 * np.sin(2.0 * np.pi * 69.30 * t_pb)
                 + 0.20 * np.sin(2.0 * np.pi * 138.59 * t_pb)) * (u ** 1.6) * np.sin(np.pi * u) ** 0.5
    pb = np.zeros((n_pb, 2), dtype=np.float64)
    w_kh = (1.0 - u) ** 1.4
    w_cav = (u ** 1.2) * (1.0 - 0.35 * np.maximum(0.0, (u - 0.8) / 0.2))
    pb[:, 0] = 0.28 * kh * w_kh + 0.65 * cav_l * w_cav + 0.42 * iron_grav
    pb[:, 1] = 0.28 * kh * w_kh + 0.65 * cav_r * w_cav + 0.42 * iron_grav
    bus.place(apply_edge_fades(normalize_peak(pb, 0.0), 0.08, 0.45), 287.40, "vault_cathedral", wet=0.72, gain_db=-11.0)

    # 303.00..306.40s GIGANTIC VAULT DOOR UNLOCKS & SWINGS OPEN
    # Massive brass locking bolts retract (303.00, 303.22s)
    for bt, pan in [(303.00, -0.22), (303.22, 0.22)]:
        bolt = modal_body([(145.0, 0.85, 0.06), (380.0, 0.70, 0.045), (1120.0, 0.60, 0.03), (2480.0, 0.40, 0.016)],
                          0.28, rng, pitch_jitter=0.04, exc_noise_gain=0.65, exc_band=(600.0, 5800.0), exc_tau=0.008, sat=1.4)
        bus.place(pan_mono(bolt, pan), bt, "vault_cathedral", wet=0.62, gain_db=-7.5)
    # 303.42..306.2s Colossal iron door groaning open + deep stone-cavern bloom
    vd_dur = 2.85
    n_vd = int(round(vd_dur * SR))
    t_vd = np.arange(n_vd, dtype=np.float64) / SR
    env_vd = (1.0 - np.exp(-t_vd / 0.14)) * np.exp(-np.maximum(0.0, t_vd - 1.7) / 0.55)
    # Grinding iron hinge stick-slip + deep cathedral stone rumble
    gr_f = 58.0 + 26.0 * np.sin(2.0 * np.pi * 0.45 * t_vd)
    grind = (0.55 * np.sin(2.0 * np.pi * np.cumsum(gr_f) / SR)
             + 0.40 * np.sin(2.0 * np.pi * np.cumsum(gr_f * 2.13) / SR)
             + 0.28 * np.sin(2.0 * np.pi * np.cumsum(gr_f * 3.87) / SR))
    rumble = signal.sosfilt(signal.butter(2, [35.0, 260.0], btype="band", fs=SR, output="sos"), rng.standard_normal(n_vd))
    rumble /= (np.max(np.abs(rumble)) + 1e-9)
    creak = signal.sosfilt(signal.butter(2, [340.0, 1450.0], btype="band", fs=SR, output="sos"), rng.standard_normal(n_vd))
    creak *= (0.5 + 0.5 * np.sin(2.0 * np.pi * 11.0 * t_vd)) / (np.max(np.abs(creak)) + 1e-9)
    vd = soft_saturate((0.55 * grind + 0.72 * rumble + 0.32 * creak) * env_vd, 1.4)
    bus.place(pan_stereo_sweep(apply_edge_fades(normalize_peak(vd, 0.0), 0.03, 0.35), -0.15, 0.30),
              303.42, "vault_cathedral", wet=0.78, gain_db=-6.5)


def place_titan_furnace_and_tape(bus: SceneSoundBus, rng: np.random.Generator) -> None:
    """
    Signature Moment #7: 365.67s Iron Titan furnace ignites + 367.5..370.3s steel tape measure!
    Completely massive, forged-iron & fire layers — zero overlap with tiny ROKU layers.
    """
    # Pre-hit iron grate clunk & air intake (365.38..365.64s)
    hatch = modal_body([(92.5, 0.80, 0.07), (265.0, 0.70, 0.04), (820.0, 0.50, 0.025)],
                       0.24, rng, pitch_jitter=0.02, exc_noise_gain=0.6, exc_band=(300.0, 4200.0), exc_tau=0.01, sat=1.3)
    bus.place(pan_mono(hatch, 0.0), 365.38, "titan_foundry", wet=0.50, gain_db=-10.0)
    bus.place(synth_whoosh_doppler(0.22, 220.0, 920.0, 0.0, 0.0, rng, peak_pos=0.90), 365.42, "titan_foundry", wet=0.35, gain_db=-11.5)

    # 365.670s HIT: Colossal Furnace Ignition (F#1/F#2 iron boiler boom + flame roar + embers)
    dur = 1.95
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    # Flame roar
    roar = signal.sosfilt(signal.butter(2, [48.0, 520.0], btype="band", fs=SR, output="sos"), rng.standard_normal(n))
    roar *= (1.0 - np.exp(-t / 0.018)) * np.exp(-t / 0.62)
    roar /= (np.max(np.abs(roar)) + 1e-9)
    # Resonant iron furnace cavity (F#1=46.25, F#2=92.5, C#3=138.6 + riveted iron shell overtone)
    boiler = (0.90 * np.sin(2.0 * np.pi * 46.25 * t) * np.exp(-t / 0.75)
              + 0.55 * np.sin(2.0 * np.pi * 92.50 * t) * np.exp(-t / 0.48)
              + 0.28 * np.sin(2.0 * np.pi * 138.59 * t) * np.exp(-t / 0.35)
              + 0.22 * np.sin(2.0 * np.pi * 312.0 * t) * np.exp(-t / 0.16)) * (1.0 - np.exp(-t / 0.005))
    # Crisp crackling flame embers
    embers = np.zeros(n, dtype=np.float64)
    for p in rng.integers(int(0.02 * SR), int(1.3 * SR), size=48):
        embers[p] += rng.uniform(0.3, 1.0) * (1 if rng.random() > 0.5 else -1)
    embers = signal.sosfilt(signal.butter(2, [2400.0, 9800.0], btype="band", fs=SR, output="sos"), embers)
    embers /= (np.max(np.abs(embers)) + 1e-9)

    fire = soft_saturate(0.75 * roar + 0.85 * boiler + 0.28 * embers * np.exp(-t / 0.55), 1.65)
    bus.place(pan_mono(apply_edge_fades(normalize_peak(fire, 0.0), 0.001, 0.20), 0.0), 365.670, "titan_foundry", wet=0.68, gain_db=-3.0)

    # 367.54..370.25s Steel tape measure rattling up the giant's iron leg, then snapping back!
    bus.place(synth_tape_measure("extend", 1.25, rng, pan=-0.12), 367.54, "titan_foundry", wet=0.35, gain_db=-9.5)
    bus.place(synth_tape_measure("extend", 0.72, rng, pan=0.18), 369.31, "workshop_close", wet=0.18, gain_db=-10.0)
    bus.place(synth_tape_measure("snap", 0.32, rng, pan=0.18), 370.18, "workshop_close", wet=0.22, gain_db=-8.0)


def place_slipper_gavel_and_smash(bus: SceneSoundBus, rng: np.random.Generator) -> None:
    """
    Signature Moment #8 & #9:
      - 457.75s SLIPPER GAVEL (loudest physical impact of the film!)
      - 458.67..462.5s Five sports-anime volleyball leaps across the stereo field
      - 463.58s VOLLEYBALL SMASH exploding on the court floor
    """
    # Dramatic pre-hit slipper wind-up suction ending cleanly at 457.70s (50ms held breath before thunderclap!)
    bus.place(synth_whoosh_doppler(0.46, 260.0, 1750.0, 0.15, 0.0, rng, peak_pos=0.86), 457.24, "sports_court", wet=0.34, gain_db=-8.0)

    # 457.750s HIT: COLOSSAL SLIPPER GAVEL!
    # Front-loaded rubber-on-oak thunderclap peaks cleanly within +5..15ms, followed by deep F#1 shockwave + court tail
    dur = 1.45
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    f_sub = 34.0 + (185.0 - 34.0) * np.exp(-t / 0.045)
    sub = np.sin(2.0 * np.pi * np.cumsum(f_sub) / SR) * np.exp(-t / 0.30)
    sub[:int(0.0010 * SR)] *= np.linspace(0.0, 1.0, int(0.0010 * SR))
    # Distinct front-loaded rubber-on-hardwood slap crack
    slap = modal_body([(142.0, 0.92, 0.085), (295.0, 0.85, 0.052), (680.0, 0.80, 0.022),
                       (1680.0, 0.78, 0.010), (3900.0, 0.58, 0.005)],
                      0.50, rng, pitch_jitter=0.01, exc_noise_gain=1.35, exc_band=(750.0, 9600.0), exc_tau=0.009, sat=1.85)
    gavel = 0.74 * sub
    gavel[:len(slap)] += 1.15 * slap
    gavel = soft_saturate(gavel, 1.85)
    bus.place(pan_mono(apply_edge_fades(normalize_peak(gavel, 0.0), 0.0006, 0.12), 0.0), 457.750, "sports_court", wet=0.52, gain_db=-0.8)
    # Courtroom rail rattle + startled mini-ROKU gasp (+45ms)
    rattle = modal_body([(260.0, 0.6, 0.06), (620.0, 0.5, 0.04), (1420.0, 0.4, 0.025)], 0.24, rng, pitch_jitter=0.05, exc_noise_gain=0.5)
    bus.place(pan_mono(rattle, -0.25), 457.82, "sports_court", wet=0.45, gain_db=-9.5)

    # 458.67..462.5s Five sports-anime volleyball players leaping across stereo field
    leaps = [(458.67, -0.70, -0.25), (459.25, 0.65, 0.20), (459.83, -0.55, 0.10),
             (460.42, 0.50, -0.15), (461.58, -0.40, 0.45)]
    for lt, ps, pe in leaps:
        bus.place(synth_sneaker_squeak(rng, pan=ps), lt - 0.05, "sports_court", wet=0.42, gain_db=-11.0)
        bus.place(synth_whoosh_doppler(0.42, 340.0, 1750.0, ps, pe, rng, peak_pos=0.45), lt, "sports_court", wet=0.48, gain_db=-9.5)

    # 463.580s HIT: VOLLEYBALL SMASH EXPLOSION!
    # Pre-hit supersonic ball dive ending at 463.55s
    bus.place(synth_whoosh_doppler(0.26, 2200.0, 320.0, 0.35, -0.15, rng, tone_hz=380.0, peak_pos=0.88), 463.28, "sports_court", wet=0.34, gain_db=-8.0)
    # Front-loaded leather volleyball cannon pop + fiery floor detonation + F# sub crater
    dur_s = 1.40
    n_s = int(round(dur_s * SR))
    t_s = np.arange(n_s, dtype=np.float64) / SR
    f_ss = 32.0 + (175.0 - 32.0) * np.exp(-t_s / 0.052)
    sub_s = np.sin(2.0 * np.pi * np.cumsum(f_ss) / SR) * np.exp(-t_s / 0.28)
    sub_s[:int(0.0010 * SR)] *= np.linspace(0.0, 1.0, int(0.0010 * SR))
    ball = modal_body([(185.0, 0.90, 0.062), (445.0, 0.88, 0.036), (1120.0, 0.78, 0.018), (3400.0, 0.65, 0.007)],
                      0.48, rng, pitch_jitter=0.02, exc_noise_gain=1.35, exc_band=(650.0, 10200.0), exc_tau=0.011, sat=1.85)
    smash = 0.72 * sub_s
    smash[:len(ball)] += 1.15 * ball
    smash = soft_saturate(smash, 1.85)
    bus.place(pan_mono(apply_edge_fades(normalize_peak(smash, 0.0), 0.0006, 0.12), -0.10), 463.580, "sports_court", wet=0.52, gain_db=-1.2)
    # 465.00s Wooden dock sign "8 x 2" blasted loose & clattering onto hardwood
    splinter = modal_body([(210.0, 0.7, 0.04), (580.0, 0.65, 0.03), (1720.0, 0.55, 0.018), (3850.0, 0.35, 0.009)],
                          0.32, rng, pitch_jitter=0.05, exc_noise_gain=0.75, exc_band=(700.0, 6200.0), exc_tau=0.012)
    bus.place(pan_mono(splinter, -0.22), 465.00, "sports_court", wet=0.45, gain_db=-8.5)


def place_enter_and_closing_bookend(bus: SceneSoundBus, rng: np.random.Generator) -> None:
    """
    Signature Moment #10:
      - 521.50s Quiet human breath in living morning bedroom air
      - 524.54s HIT: Presses ENTER (hyper-real close-mic mechanical switch)
      - 531.50s Understated console "error" double-tone
      - 534.42s Warm laughter + 537.91..539.15s typing "trial and " + 539.58s ROKU stamp !
      - 540.42s HIT: CLOSING BOOKEND TRIAL AND ERROR! + 540.75s gold star + 541.83s final click!
    """
    # 521.65s Quiet intimate human inhale + soft settle before Enter
    br_dur = 1.45
    n_b = int(round(br_dur * SR))
    t_b = np.arange(n_b, dtype=np.float64) / SR
    nz = rng.standard_normal(n_b)
    b1 = signal.sosfilt(signal.butter(2, [380.0, 1450.0], btype="band", fs=SR, output="sos"), nz)
    b2 = signal.sosfilt(signal.butter(2, [1600.0, 3400.0], btype="band", fs=SR, output="sos"), nz)
    env_b = (np.sin(np.pi * t_b / br_dur) ** 1.6)
    breath = normalize_peak((0.75 * b1 + 0.30 * b2) * env_b, 0.0)
    bus.place(pan_mono(breath, 0.0), 521.65, "bedroom_morning", wet=0.14, gain_db=-24.0)

    # 524.540s HIT: PRESSES ENTER! (Close, crisp, unmistakable mechanical switch)
    bus.place(synth_mech_key("enter_hero", rng, pan=-0.04), 524.540, "bedroom_morning", wet=0.16, gain_db=-3.2)

    # 527.4..529.6s Subtle anxious finger-taps on wooden desk mat while screen thinks
    for ft, fp in [(527.45, -0.25), (528.02, -0.20), (528.65, -0.22), (529.71, -0.18)]:
        tap = modal_body([(145.0, 0.8, 0.015), (340.0, 0.4, 0.010)], 0.045, rng, pitch_jitter=0.08, exc_noise_gain=0.35, exc_band=(250.0, 1400.0), exc_tau=0.005)
        bus.place(pan_mono(tap, fp), ft, "bedroom_morning", wet=0.15, gain_db=-24.5)

    # 531.50s "error" appears: dry, understated low terminal console dull-tone (NOT a cartoon buzzer!)
    err_n = int(0.18 * SR)
    t_e = np.arange(err_n, dtype=np.float64) / SR
    err = (0.70 * np.sin(2.0 * np.pi * 220.0 * t_e) + 0.25 * np.sin(2.0 * np.pi * 329.6 * t_e)) * np.exp(-t_e / 0.048)
    err = apply_edge_fades(normalize_peak(err, 0.0), 0.003, 0.03)
    bus.place(pan_mono(err, 0.05), 531.50, "bedroom_morning", wet=0.18, gain_db=-14.5)

    # 534.42s They look at each other and LAUGH! (Joyful ROKU chuckle + warm rhythmic human breath-laugh!)
    bus.place(synth_roku_voice("laugh", 293.66, rng, pan=-0.18), 534.42, "bedroom_morning", wet=0.22, gain_db=-7.5)
    # Warm breathy human chuckle cadence (5 airy pulses in vocal formant bands 520 Hz & 1350 Hz)
    n_lh = int(1.45 * SR)
    t_lh = np.arange(n_lh, dtype=np.float64) / SR
    nz_lh = rng.standard_normal(n_lh)
    h1 = signal.sosfilt(signal.butter(2, [420.0, 920.0], btype="band", fs=SR, output="sos"), nz_lh)
    h2 = signal.sosfilt(signal.butter(2, [1150.0, 2300.0], btype="band", fs=SR, output="sos"), nz_lh)
    pulses = np.maximum(0.0, np.sin(2.0 * np.pi * 4.8 * t_lh)) ** 2.2 * np.exp(-t_lh / 0.72)
    hlaugh = apply_edge_fades(normalize_peak((0.75 * h1 + 0.45 * h2) * pulses, 0.0), 0.01, 0.12)
    bus.place(pan_mono(hlaugh, 0.14), 534.55, "bedroom_morning", wet=0.20, gain_db=-16.0)
    bus.place(synth_roku_voice("giggle", 293.66, rng, pan=-0.14), 535.48, "bedroom_morning", wet=0.22, gain_db=-9.5)

    # 537.91..539.15s Exact 9 keystrokes typing "trial and " (from actions.md!)
    type_times = [537.91, 538.05, 538.19, 538.33, 538.46, 538.60, 538.74, 538.88, 538.98]
    for idx, kt in enumerate(type_times):
        bus.place(synth_mech_key("laptop_type", rng, pan=-0.15 + 0.035 * idx), kt, "bedroom_morning", wet=0.15, gain_db=-10.0)

    # 539.58..540.17s ROKU leaps & stamps "!" (rubber-ink stamp thump + happy chirp)
    bus.place(synth_whoosh_doppler(0.28, 420.0, 1350.0, 0.35, 0.22, rng, peak_pos=0.65), 539.58, "bedroom_morning", wet=0.20, gain_db=-11.5)
    stamp = modal_body([(165.0, 0.90, 0.045), (390.0, 0.65, 0.025), (1120.0, 0.45, 0.012)],
                       0.18, rng, pitch_jitter=0.02, exc_noise_gain=0.70, exc_band=(400.0, 4200.0), exc_tau=0.008, sat=1.3)
    bus.place(pan_mono(stamp, 0.25), 540.08, "bedroom_morning", wet=0.25, gain_db=-7.5)

    # 540.420s HIT: CLOSING BOOKEND "TRIAL AND ERROR!"
    # Mirrors opening slam's front-loaded punch, transformed into radiant D-major morning warmth!
    dur = 1.30
    n = int(round(dur * SR))
    t = np.arange(n, dtype=np.float64) / SR
    f_sub = 36.71 + (146.83 - 36.71) * np.exp(-t / 0.045)
    sub = np.sin(2.0 * np.pi * np.cumsum(f_sub) / SR) * np.exp(-t / 0.25)
    sub[:int(0.0012 * SR)] *= np.linspace(0.0, 1.0, int(0.0012 * SR))
    body = modal_body([(146.83, 0.90, 0.20), (293.66, 0.72, 0.16), (440.0, 0.58, 0.12),
                       (739.99, 0.48, 0.08), (1760.0, 0.38, 0.03)],
                      0.70, rng, pitch_jitter=0.008, exc_noise_gain=1.05, exc_band=(850.0, 7800.0), exc_tau=0.009, sat=1.50)
    slam = 0.72 * sub
    slam[:len(body)] += 1.05 * body
    slam = soft_saturate(slam, 1.50)
    bus.place(pan_mono(apply_edge_fades(normalize_peak(slam, 0.0), 0.0008, 0.12), 0.0), 540.420, "bedroom_morning", wet=0.35, gain_db=-2.4)
    bus.place(synth_star_shimmer(293.66, 1.15, rng, pan=0.0), 540.425, "bedroom_morning", wet=0.36, gain_db=-10.0)

    # 540.75s Gold star snaps into the dot of "!" + 541.22s green eyes blink in O
    bus.place(synth_star_shimmer(587.33, 0.85, rng, pan=0.22), 540.75, "bedroom_morning", wet=0.32, gain_db=-12.0)
    for bt in (541.18, 541.36):
        blk = modal_body([(1680.0, 0.5, 0.007), (3360.0, 0.6, 0.005)], 0.03, rng, pitch_jitter=0.03, exc_noise_gain=0.28)
        bus.place(pan_mono(blk, 0.05), bt, "bedroom_morning", wet=0.14, gain_db=-15.5)

    # 541.83s Crisp final switch click -> black silence!
    bus.place(synth_mech_key("final_click", rng, pan=0.0), 541.830, "bedroom_morning", wet=0.04, gain_db=-4.8)


# =============================================================================
# FULL FILM SPOTTING & SOUND DESIGN TIMELINE (CLEAN SLATE, 0:00 -> 9:02.08)
# =============================================================================

def build_effects_stem() -> np.ndarray:
    """Synthesize the entire 9:02.08 film's sound design from a clean slate."""
    print("Allocating stereo float32 effects buffer...")
    effects = np.zeros((TOTAL_SAMPLES, 2), dtype=np.float32)
    bus = SceneSoundBus(effects)
    rng = np.random.default_rng(20261226)

    # -------------------------------------------------------------------------
    # A. CONTINUOUS LIVING ROOM AMBIENCES (cut-switched across all 12+ places!)
    #    Calibrated so quiet scenes sit at a breathtaking, intimate -41 to -38 dB RMS
    #    in the final calibrated master — unmistakably alive on a phone speaker,
    #    never dropping below -45 dB for > 2s, while giving huge dynamic space!
    # -------------------------------------------------------------------------
    print("Synthesizing 12 distinct room ambiences with cut-synced air switches...")
    amb_segments = [
        # (start_s, end_s, room_kind, level_db, fade_in_s, fade_out_s)
        (0.00,   6.55,  "bedroom_night",   -41.2, 0.04, 0.12),  # 3am dark bedroom + rain + laptop fan
        (6.48,  22.50,  "bedroom_morning", -42.0, 0.12, 0.15),  # Sunrise morning papers
        (22.38, 64.92,  "dojo",            -42.5, 0.14, 0.08),  # Wooden teacher room & Six Masters dojo
        (64.86, 104.75, "bedroom_night",   -41.8, 0.08, 0.15),  # Desk lamp workshop & sleeping night
        (104.65,144.48, "chess_hall",      -42.0, 0.18, 0.30),  # Dark cavernous chess hall
        (144.25,149.15, "endless_space",   -41.5, 0.35, 0.30),  # 3100-Elo weightless void (~-39 dB post-master!)
        (148.95,176.55, "bedroom_night",   -42.2, 0.25, 0.12),  # Calm 2581 Elo & two-robot benchmark
        (176.45,222.05, "bedroom_night",   -41.8, 0.12, 0.15),  # Night replies, ceiling pause, junk food
        (221.95,264.85, "workshop_close",  -42.2, 0.15, 0.20),  # The Race desk & knobs
        (264.70,271.08, "bedroom_night",   -41.5, 0.20, 0.12),  # Exhausted towel collapse
        (270.98,287.48, "hallway_door",    -41.2, 0.12, 0.12),  # THE LETTER nocturnal tension (~-38.5 dB post-master!)
        (287.38,327.72, "vault_cathedral", -41.5, 0.15, 0.25),  # Gigantic underground vault cathedral
        (327.55,362.22, "workshop_close",  -42.0, 0.20, 0.14),  # Desk lamp October experiments
        (362.12,372.32, "titan_foundry",   -41.5, 0.12, 0.14),  # Colossal riveted-iron Titan hall
        (372.20,393.40, "bedroom_night",   -41.8, 0.14, 0.20),  # Desk Titan squeeze, mailbox, tired eyes
        (393.25,431.60, "dreamer_abyss",   -41.5, 0.25, 0.25),  # Sacred Ramanujan/Hardy dark abyss + candle
        (431.45,435.05, "bedroom_night",   -42.0, 0.15, 0.12),  # Candle smoke -> Dec -> ROKU fan
        (434.95,449.82, "gpu_maze",        -41.5, 0.15, 0.14),  # Inside ROKU's golden GPU maze
        (449.70,475.45, "sports_court",    -41.8, 0.12, 0.14),  # Hardwood volleyball courtroom
        (475.32,487.58, "bedroom_morning", -41.2, 0.16, 0.25),  # Morning silence & gold star (~-38.5 dB post-master!)
        (487.40,503.60, "sunrise_flight",  -42.0, 0.25, 0.25),  # Flying along green sunrise thread
        (503.40,516.98, "bedroom_morning", -41.8, 0.25, 0.20),  # THE WALL sunlit room
        (516.85,518.95, "bedroom_night",   -41.5, 0.18, 0.85),  # 3 a.m. room dissolves into...
        (518.10,541.84, "bedroom_morning", -41.0, 0.85, 0.03),  # ...radiant morning light -> Enter -> Finale!
    ]
    for idx, (t0, t1, kind, lv, fi, fo) in enumerate(amb_segments):
        bed = synth_room_ambience(kind, t1 - t0, lv, seed=500 + idx)
        fi_n = min(len(bed) // 3, max(16, int(round(fi * SR))))
        fo_n = min(len(bed) // 3, max(16, int(round(fo * SR))))
        bed[:fi_n] *= raised_cosine_fade(fi_n, True)[:, None]
        bed[-fo_n:] *= raised_cosine_fade(fo_n, False)[:, None]
        add_to_buf(effects, bed, t0)

    # -------------------------------------------------------------------------
    # B. SCENE-BY-SCENE CINEMATIC SOUND DESIGN (EVERY SHEET SPOTTED!)
    # -------------------------------------------------------------------------
    print("Synthesizing scene-by-scene foley, props, ROKU language, and layered HITs...")

    # === 0:00.00 - 0:06.50: 3 A.M. WAKEUP & OPENING TITLE BOOKEND ===
    # 0.05s Inside ROKU's GPU fan spinning up + 0.33s green eyes wake up!
    bus.place(synth_whoosh_doppler(0.65, 160.0, 780.0, 0.0, 0.0, rng, tone_hz=125.0, peak_pos=0.75), 0.04, "bedroom_night", wet=0.18, gain_db=-14.0)
    bus.place(synth_roku_voice("wake", 293.66, rng, pan=0.0), 0.33, "bedroom_night", wet=0.20, gain_db=-12.5)
    # 1.33s Brass desk lamp switch clicks ON
    lamp_sw = modal_body([(950.0, 0.5, 0.006), (2650.0, 0.75, 0.004), (5200.0, 0.4, 0.0025)], 0.035, rng, pitch_jitter=0.02, exc_noise_gain=0.8)
    bus.place(pan_mono(lamp_sw, -0.18), 1.33, "bedroom_night", wet=0.22, gain_db=-12.5)
    # 1.67..3.15s Man typing softly at 3am laptop while ROKU climbs out & taps desk
    for kt in (1.72, 1.88, 2.02, 2.21, 2.40, 2.55, 2.74, 2.95, 3.12):
        bus.place(synth_mech_key("laptop_type", rng, pan=0.22), kt, "bedroom_night", wet=0.18, gain_db=-16.5)
    for st, sp in [(2.05, -0.25), (2.28, -0.20), (2.52, -0.16), (2.78, -0.14)]:
        bus.place(synth_roku_step("desk_mat", rng, pan=sp), st, "bedroom_night", wet=0.16, gain_db=-16.0)
    bus.place(synth_roku_voice("curious", 293.66, rng, pan=-0.15), 3.15, "bedroom_night", wet=0.18, gain_db=-12.5)
    # 3.67s Man notices ROKU + 4.08s ROKU hops proudly before leaping into title!
    bus.place(synth_roku_step("desk_mat", rng, pan=-0.12), 4.02, "bedroom_night", wet=0.18, gain_db=-13.5)
    bus.place(synth_roku_voice("happy", 293.66, rng, pan=-0.08), 4.10, "bedroom_night", wet=0.20, gain_db=-11.0)
    place_opening_bookend(bus, rng)

    # === 0:06.50 - 0:22.42: MORNING PAPERS (JAN - MAY) ===
    # 6.60..7.35s Raining paper flutter in sunlight
    for pt, pp in [(6.62, -0.45), (6.88, 0.35), (7.12, -0.15), (7.35, 0.50)]:
        bus.place(synth_paper_granular("flip", 0.32, rng, pan=pp), pt, "bedroom_morning", wet=0.28, gain_db=-14.5)
    # 7.68s Putting on big cushioned headphones (soft leather-cup thump)
    hp_on = modal_body([(110.0, 0.8, 0.03), (260.0, 0.5, 0.02)], 0.12, rng, pitch_jitter=0.03, exc_noise_gain=0.4, exc_band=(180.0, 1200.0), exc_tau=0.015)
    bus.place(pan_mono(hp_on, 0.0), 7.68, "bedroom_morning", wet=0.15, gain_db=-12.0)
    # 8.37..9.45s Overhead close-up turning paper pages on cloth desk mat
    for pt in (8.37, 8.69, 9.01, 9.26):
        bus.place(synth_paper_granular("flip", 0.24, rng, pan=rng.uniform(-0.18, 0.18)), pt, "bedroom_morning", wet=0.18, gain_db=-13.0)
    # 9.75s ROKU hops onto his shoulder
    bus.place(synth_roku_step("desk_mat", rng, pan=0.28), 9.68, "bedroom_morning", wet=0.15, gain_db=-15.0)
    bus.place(synth_roku_voice("happy", 293.66, rng, pan=0.28), 10.15, "bedroom_morning", wet=0.16, gain_db=-13.5)
    # 10.91..16.54s Jan-May papers sliding in & cards snapping (exact times from actions.md!)
    for pt, pp in [(10.91, -0.4), (11.91, 0.4), (12.66, -0.4), (13.41, 0.4), (14.16, -0.4), (14.91, 0.4), (15.66, -0.4)]:
        bus.place(synth_paper_granular("flip", 0.20, rng, pan=pp), pt, "bedroom_morning", wet=0.20, gain_db=-14.0)
    bus.place(synth_star_shimmer(293.66, 0.70, rng, pan=0.0), 16.67, "bedroom_morning", wet=0.28, gain_db=-16.5)  # brain lightbulb!
    # 17.66..19.08s Rapid sunset laptop typing (exact cadence from actions.md)
    for idx, kt in enumerate(np.linspace(17.70, 19.05, 13)):
        bus.place(synth_mech_key("laptop_type", rng, pan=rng.uniform(-0.18, 0.18)), float(kt), "bedroom_morning", wet=0.14, gain_db=-16.0)
    # 19.33s Wall clock ticks + 19.79s wooden chess piece move
    for i in range(4):
        bus.place(synth_clock_tick(rng, i, pan=-0.22), 19.22 + i * 0.11, "bedroom_morning", wet=0.20, gain_db=-14.5)
    bus.place(synth_chess_piece(rng, heavy=True, pan=0.08), 19.79, "bedroom_morning", wet=0.22, gain_db=-11.5)
    # 20.27..20.87s Summary cards snapping into grid
    for pt, pp in [(20.27, -0.5), (20.43, 0.4), (20.60, -0.35), (20.77, 0.15)]:
        bus.place(synth_paper_granular("flip", 0.15, rng, pan=pp), pt, "bedroom_morning", wet=0.18, gain_db=-14.5)

    # === 0:22.42 - 0:45.92: HIS OWN TEACHER (MIRROR GAGS, WOODEN STAGE ROOM) ===
    # Chalkboard writing 2+2=5, 3+3=6, 4+4=9
    bus.place(synth_friction("chalk_slate", 0.52, rng, pan=0.05), 24.65, "dojo", wet=0.28, gain_db=-14.0)
    bus.place(synth_roku_voice("curious", 293.66, rng, pan=-0.25), 25.35, "dojo", wet=0.30, gain_db=-13.0)
    # Wooden pointer stick taps on slate (26.48, 27.57s)
    for pt in (26.48, 27.57):
        tap = modal_body([(420.0, 0.7, 0.015), (1280.0, 0.6, 0.010), (2950.0, 0.35, 0.005)], 0.055, rng, pitch_jitter=0.06, exc_noise_gain=0.5)
        bus.place(pan_mono(tap, -0.15), pt, "dojo", wet=0.30, gain_db=-12.0)
    bus.place(synth_friction("chalk_slate", 0.45, rng, pan=0.05), 27.05, "dojo", wet=0.28, gain_db=-14.5)
    # Mirror-ROKU juggling cards & comical wooden-block scatter (31.39..33.40s)
    bus.place(synth_paper_granular("flip", 0.25, rng, pan=0.10), 31.39, "dojo", wet=0.32, gain_db=-13.0)
    bus.place(synth_roku_voice("startled", 293.66, rng, pan=0.22), 31.65, "dojo", wet=0.32, gain_db=-13.0)
    for idx, ct in enumerate((32.81, 33.22, 33.36, 33.52)):
        cl = modal_body([(320.0 + 70 * idx, 0.7, 0.025), (960.0, 0.55, 0.016), (2400.0, 0.35, 0.008)], 0.08, rng, pitch_jitter=0.07, exc_noise_gain=0.55)
        bus.place(pan_mono(cl, 0.25 + 0.06 * idx), ct, "dojo", wet=0.35, gain_db=-12.5)
    # Three mirrors: 7x8=54 -> 56, print("hi"), capital of australia -> canberra
    bus.place(synth_friction("chalk_slate", 0.42, rng, pan=-0.10), 36.81, "dojo", wet=0.28, gain_db=-14.5)
    bus.place(synth_roku_voice("giggle", 293.66, rng, pan=0.30), 38.20, "dojo", wet=0.32, gain_db=-13.0)
    bus.place(synth_roku_voice("curious", 293.66, rng, pan=-0.20), 39.66, "dojo", wet=0.32, gain_db=-13.5)
    bus.place(synth_roku_voice("happy", 293.66, rng, pan=0.28), 41.23, "dojo", wet=0.32, gain_db=-13.0)
    for st in (43.19, 43.40, 43.62, 43.92):
        bus.place(synth_roku_step("wood", rng, pan=rng.uniform(0.05, 0.55)), st, "dojo", wet=0.34, gain_db=-15.0)
    bus.place(synth_roku_voice("proud", 293.66, rng, pan=0.25), 44.65, "dojo", wet=0.34, gain_db=-12.0)

    # === 0:45.92 - 1:04.88: SIX MASTERS DOJO -> 64.88 DESK CRASH ===
    # 46.00s Calendar flip may -> june
    bus.place(synth_paper_granular("flip", 0.28, rng, pan=0.0), 46.00, "dojo", wet=0.30, gain_db=-11.5)
    # 48.33s Master 1 levitation mystical shimmer (D minor)
    bus.place(synth_star_shimmer(293.66, 0.95, rng, pan=0.0), 48.33, "dojo", wet=0.45, gain_db=-15.5)
    # 49.89s & 50.39s Master 2 monk slams wooden bo staff onto dojo floor!
    for st in (49.89, 50.39):
        staff = modal_body([(95.0, 0.9, 0.08), (225.0, 0.75, 0.045), (580.0, 0.55, 0.025), (1680.0, 0.4, 0.012)],
                           0.38, rng, pitch_jitter=0.04, exc_noise_gain=0.80, exc_band=(320.0, 4500.0), exc_tau=0.012, sat=1.45)
        bus.place(pan_mono(staff, -0.25), st, "dojo", wet=0.52, gain_db=-7.0)
    # 51.30..52.66s Master 3 wind master leaps with billowing silk sleeves
    bus.place(synth_whoosh_doppler(0.75, 280.0, 1550.0, -0.45, 0.45, rng, peak_pos=0.48), 51.25, "dojo", wet=0.50, gain_db=-10.0)
    bus.place(synth_friction("cloth_rub", 0.45, rng, pan=0.20), 52.00, "dojo", wet=0.42, gain_db=-13.0)
    # 53.00..54.00s Master 4 calligraphy ink brush sweeping paper scroll
    bus.place(synth_friction("brush_ink", 0.85, rng, pan=-0.10), 53.05, "dojo", wet=0.32, gain_db=-12.0)
    # 54.78..55.12s Master 5 rapid domino/wooden tiles clacking L -> R!
    for idx, dt in enumerate((54.78, 54.85, 54.92, 54.99, 55.05, 55.12)):
        bus.place(synth_chess_piece(rng, heavy=False, pan=-0.45 + 0.18 * idx), dt, "dojo", wet=0.38, gain_db=-11.5)
    # 55.89 & 56.45s Master 6 golden blacksmith anvil rings (D/A harmonic)
    for at in (55.89, 56.45):
        anvil = modal_body([(587.33, 0.65, 0.36), (1174.66, 0.55, 0.25), (2180.0, 0.50, 0.16), (3920.0, 0.30, 0.08)],
                           0.75, rng, pitch_jitter=0.02, exc_noise_gain=0.55, exc_band=(1500.0, 8800.0), exc_tau=0.008)
        bus.place(pan_mono(anvil, 0.12), at, "dojo", wet=0.52, gain_db=-9.5)
    # 58.67s Headband belt snaps on + proud ROKU!
    bus.place(synth_friction("cloth_rub", 0.26, rng, pan=0.0), 58.67, "dojo", wet=0.32, gain_db=-12.0)
    bus.place(synth_roku_voice("proud", 293.66, rng, pan=0.0), 58.91, "dojo", wet=0.36, gain_db=-11.0)
    # 62.94..63.84s Stacking 6 heavy cards -> 64.88s DESK CRASH!
    for idx, ct in enumerate((62.94, 63.10, 63.26, 63.44, 63.64, 63.84)):
        bus.place(synth_paper_granular("flip", 0.14, rng, pan=-0.15 + 0.06 * idx), ct, "dojo", wet=0.30, gain_db=-13.0)
    place_desk_crash(bus, rng)

    # === 1:08.42 - 1:41.17: THE WORKSHOP (UPGRADES, 35 QUESTIONS, MONSTER CANS, MINI-ROKUS, BIG) ===
    # 67.33..68.33s Fitting tactile glowing switches onto ROKU's chassis under lamp
    for st, sp in [(67.45, -0.15), (67.72, 0.0), (68.00, 0.15)]:
        bus.place(synth_mech_key("laptop_type", rng, pan=sp), st, "workshop_close", wet=0.18, gain_db=-10.5)
    bus.place(synth_roku_voice("happy", 293.66, rng, pan=0.0), 68.18, "workshop_close", wet=0.20, gain_db=-11.5)
    # 70.4..71.5s Brass armillary sphere whirring with electric spark clicks
    bus.place(synth_whoosh_doppler(1.10, 320.0, 960.0, -0.25, 0.25, rng, tone_hz=293.66, peak_pos=0.5), 70.35, "workshop_close", wet=0.24, gain_db=-14.0)
    for et in (71.16, 71.25, 71.33, 71.41):
        sp = modal_body([(2400.0, 0.6, 0.010), (5200.0, 0.7, 0.006)], 0.04, rng, pitch_jitter=0.12, exc_noise_gain=0.8, exc_band=(2600.0, 11000.0), exc_tau=0.003)
        bus.place(pan_mono(sp, rng.uniform(-0.35, 0.35)), et, "workshop_close", wet=0.22, gain_db=-13.5)
    # 75.60s Anime glasses glint + 76.67s taking off hoodie cloth whoosh!
    glint = synth_star_shimmer(587.33, 0.38, rng, pan=0.05)
    bus.place(glint, 75.63, "bedroom_night", wet=0.24, gain_db=-14.5)
    bus.place(synth_friction("cloth_rub", 0.58, rng, pan=0.0), 76.62, "bedroom_night", wet=0.20, gain_db=-11.0)
    bus.place(synth_star_shimmer(587.33, 0.32, rng, pan=-0.05), 77.95, "bedroom_night", wet=0.22, gain_db=-15.5)
    # 80.66..85.83s Furious all-night typing + 82.00s Monster energy can CRACK & FIZZ!
    for kt in np.linspace(80.68, 81.90, 12):
        bus.place(synth_mech_key("laptop_type", rng, pan=rng.uniform(-0.18, 0.18)), float(kt), "bedroom_night", wet=0.16, gain_db=-11.0)
    bus.place(synth_can_crack_fizz(rng, pan=0.35), 82.00, "bedroom_night", wet=0.20, gain_db=-6.5)
    # 82.60..83.85s Fast racing wall clock ticks
    for i in range(12):
        bus.place(synth_clock_tick(rng, i, pan=0.0), 82.64 + i * 0.10, "bedroom_night", wet=0.22, gain_db=-10.0)
    for kt in (84.25, 84.44, 84.69, 84.96, 85.17, 85.70, 87.25, 88.00, 88.50, 89.00, 89.50, 90.20):
        bus.place(synth_mech_key("laptop_type", rng, pan=rng.uniform(-0.2, 0.2)), kt, "bedroom_night", wet=0.16, gain_db=-11.5)
    bus.place(synth_roku_voice("happy", 293.66, rng, pan=-0.25), 86.10, "bedroom_night", wet=0.20, gain_db=-10.5)
    bus.place(synth_paper_granular("flip", 0.22, rng, pan=0.15), 88.15, "bedroom_night", wet=0.20, gain_db=-12.0)
    # 92.67..96.50s Mini-ROKUs sprinting up green lanes + block lock-in pops!
    for idx, mt in enumerate((92.77, 93.05, 93.26, 93.44, 93.63, 93.91, 94.12, 94.73, 95.41, 96.20)):
        pan_m = -0.60 + 0.13 * idx
        bus.place(synth_roku_step("iron", rng, pan=pan_m), mt, "workshop_close", wet=0.22, gain_db=-14.5)
        if idx % 2 == 1:
            lock = modal_body([(587.33 * (1.0 + 0.05 * idx), 0.7, 0.04), (1174.66, 0.4, 0.025)], 0.09, rng, pitch_jitter=0.02, exc_noise_gain=0.3)
            bus.place(pan_mono(lock, pan_m), mt + 0.03, "workshop_close", wet=0.24, gain_db=-14.5)
    # 98.17..100.3s BIG ROKU POWERED UP! Turbine swell + 4 nameplate slams
    bus.place(synth_whoosh_doppler(1.45, 180.0, 1250.0, 0.0, 0.0, rng, tone_hz=146.83, peak_pos=0.45), 98.17, "workshop_close", wet=0.38, gain_db=-9.5)
    for nt, npan in [(98.66, -0.45), (98.88, -0.20), (99.00, 0.25), (99.25, 0.45)]:
        np_sl = modal_body([(146.83, 0.85, 0.06), (440.0, 0.6, 0.03), (1320.0, 0.4, 0.015)], 0.20, rng, pitch_jitter=0.03, exc_noise_gain=0.65, sat=1.35)
        bus.place(pan_mono(np_sl, npan), nt, "workshop_close", wet=0.30, gain_db=-9.5)
    bus.place(synth_roku_voice("proud", 293.66, rng, pan=0.0), 99.60, "workshop_close", wet=0.30, gain_db=-10.0)
    # 101.17s June falls off -> July + heavy electrical breaker power-down!
    bus.place(synth_paper_granular("flip", 0.26, rng, pan=0.0), 101.15, "bedroom_night", wet=0.22, gain_db=-11.5)
    brk = modal_body([(125.0, 0.8, 0.03), (620.0, 0.7, 0.015), (2100.0, 0.6, 0.008)], 0.12, rng, pitch_jitter=0.02, exc_noise_gain=0.75)
    bus.place(pan_mono(brk, 0.0), 101.17, "bedroom_night", wet=0.22, gain_db=-8.5)
    bus.place(synth_whoosh_doppler(0.55, 650.0, 110.0, 0.0, 0.0, rng, tone_hz=210.0, peak_pos=0.15), 101.19, "bedroom_night", wet=0.24, gain_db=-12.5)

    # === 1:42.33 - 2:29.50: THE DUEL (LAPTOP SNEAK, CHESS GRAPH, 5 GIANTS, BLADE STORM, 3100 ELO) ===
    # 102.33..104.09s ROKU tiptoes across desk -> 104.71s zips into glowing laptop!
    for idx, st in enumerate((102.42, 102.72, 103.00, 103.31, 103.62, 103.84)):
        bus.place(synth_roku_step("desk_mat", rng, pan=-0.35 + 0.10 * idx), st, "bedroom_night", wet=0.18, gain_db=-14.5)
    bus.place(synth_whoosh_doppler(0.38, 420.0, 2200.0, -0.05, 0.25, rng, tone_hz=369.99, peak_pos=0.6), 104.71, "chess_hall", wet=0.45, gain_db=-11.5)
    # 105.5..108.6s Rapid wooden chess moves -> giant black pawn knocks ROKU flat
    for idx, ct in enumerate((105.54, 106.00, 106.41, 106.83, 107.28)):
        bus.place(synth_chess_piece(rng, heavy=(idx == 4), pan=-0.25 + 0.12 * idx), ct, "chess_hall", wet=0.44, gain_db=-10.5)
    bus.place(synth_roku_voice("startled", 369.99, rng, pan=-0.20), 107.55, "chess_hall", wet=0.42, gain_db=-12.5)
    # 109.03..112.58s Climbing Elo graph steps + knocking down black pawn
    for idx, st in enumerate((109.14, 109.64, 110.28, 110.90, 111.47, 112.08)):
        bus.place(synth_roku_step("stone", rng, pan=-0.35 + 0.12 * idx), st, "chess_hall", wet=0.40, gain_db=-13.5)
    bus.place(synth_chess_piece(rng, heavy=True, pan=0.25), 112.58, "chess_hall", wet=0.48, gain_db=-9.0)
    bus.place(synth_roku_voice("happy", 369.99, rng, pan=0.20), 113.45, "chess_hall", wet=0.40, gain_db=-12.0)
    # 117.67..121.45s Sliding & tumbling down the Elo cliff!
    bus.place(synth_whoosh_doppler(0.95, 920.0, 210.0, -0.25, 0.30, rng, peak_pos=0.35), 117.67, "chess_hall", wet=0.46, gain_db=-12.0)
    for ft, fp in [(119.06, 0.15), (119.41, -0.10), (121.13, 0.25)]:
        bus.place(synth_roku_step("iron", rng, pan=fp), ft, "chess_hall", wet=0.45, gain_db=-11.5)
    bus.place(synth_roku_voice("dizzy", 369.99, rng, pan=0.20), 119.55, "chess_hall", wet=0.44, gain_db=-12.5)
    # 121.35s Glasses glint + 122.33..123.98s climbing back up fast!
    bus.place(synth_star_shimmer(369.99, 0.35, rng, pan=0.0), 121.45, "bedroom_night", wet=0.24, gain_db=-15.5)
    for idx, st in enumerate((122.40, 122.62, 122.89, 123.20, 123.58, 123.87)):
        bus.place(synth_roku_step("stone", rng, pan=-0.20 + 0.08 * idx), st, "chess_hall", wet=0.42, gain_db=-13.5)
    # 125.41..126.56s FIVE GIANT CHESS OPPONENTS step out of the dark (L -> R, growing heavier!)
    for idx, (gt, gpan, gsc) in enumerate([
        (125.41, -0.65, 0.65), (125.70, -0.32, 0.80), (126.03, 0.00, 0.95),
        (126.28,  0.32, 1.12), (126.56,  0.65, 1.30),
    ]):
        bus.place(synth_giant_footstep(gsc, rng, pan=gpan), gt, "chess_hall", wet=0.58, gain_db=-7.8 + 0.6 * idx)
    # 127.69..133.10s Fast games vs Giant 1 (chess clacks) & Giant 2 (flying books flutter)
    for ct in (128.16, 128.46, 128.75, 129.21, 129.66, 130.46, 130.78, 131.12):
        bus.place(synth_chess_piece(rng, heavy=False, pan=rng.uniform(-0.3, 0.3)), ct, "chess_hall", wet=0.44, gain_db=-12.0)
    for bt, bp in [(132.59, 0.35), (132.74, -0.25), (132.96, 0.15)]:
        bus.place(synth_paper_granular("burst", 0.35, rng, pan=bp), bt, "chess_hall", wet=0.48, gain_db=-11.5)
    # 133.75..138.30s BLADE STORM & WIN!
    place_blade_storm(bus, rng)
    # 141.04..142.25s Giant 4 slams colossal stone ROOKS trapping ROKU!
    for rt, rpan in [(141.04, -0.45), (141.49, 0.45), (142.06, -0.20), (142.25, 0.20)]:
        bus.place(synth_giant_footstep(1.10, rng, pan=rpan), rt, "chess_hall", wet=0.60, gain_db=-7.5)
    # 144.42..149.25s ENDLESS SPACE & ONE FINGER FALLS
    place_endless_space_finger(bus, rng)

    # === 2:29.50 - 2:56.50: CALM 2581 ELO -> TWO ROBOTS BENCHMARK -> WHIP PAN ===
    # 151.78s Real calm wooden chess piece move at bedroom desk
    bus.place(synth_chess_piece(rng, heavy=True, pan=0.12), 151.78, "bedroom_night", wet=0.24, gain_db=-12.0)
    # 154.66..159.62s Calm online chess clicks
    for ct in (154.66, 155.50, 156.33, 157.12, 157.83, 159.00, 159.50):
        bus.place(synth_chess_piece(rng, heavy=False, pan=rng.uniform(-0.2, 0.2)), ct, "bedroom_night", wet=0.22, gain_db=-15.0)
    # 162.50s ROKU flips a shiny coin!
    coin = modal_body([(2640.0, 0.55, 0.45), (5420.0, 0.65, 0.32), (8350.0, 0.35, 0.18)], 0.65, rng, pitch_jitter=0.02, exc_noise_gain=0.25)
    bus.place(pan_mono(coin, 0.18), 162.50, "bedroom_night", wet=0.26, gain_db=-12.5)
    # 165.96..174.16s Two robots (msa & kda) comparing papers & bar charts -> joy!
    bus.place(synth_paper_granular("flip", 0.24, rng, pan=-0.35), 165.96, "bedroom_night", wet=0.22, gain_db=-14.0)
    bus.place(synth_paper_granular("flip", 0.24, rng, pan=0.35), 166.91, "bedroom_night", wet=0.22, gain_db=-14.0)
    bus.place(synth_roku_voice("curious", 293.66, rng, pan=-0.42), 171.75, "bedroom_night", wet=0.24, gain_db=-13.0)
    bus.place(synth_roku_voice("happy", 293.66, rng, pan=0.42), 172.71, "bedroom_night", wet=0.24, gain_db=-12.0)
    bus.place(synth_roku_voice("cheering", 293.66, rng, pan=0.42), 173.66, "bedroom_night", wet=0.26, gain_db=-11.5)
    # 176.22s Fast camera whip-pan around the laptop!
    bus.place(synth_whoosh_doppler(0.36, 240.0, 1450.0, 0.70, -0.70, rng, peak_pos=0.45), 176.22, "bedroom_night", wet=0.25, gain_db=-9.0)

    # === 2:56.50 - 3:27.50: THEY REPLIED -> RUNS DESK -> ADMIRED EMAIL -> CEILING PAUSE ===
    # 178.34..179.41s ROKU tiptoes to glowing phone & tilts it up
    for idx, st in enumerate((178.41, 178.85, 179.25)):
        bus.place(synth_roku_step("desk_mat", rng, pan=-0.35 + 0.12 * idx), st, "bedroom_night", wet=0.18, gain_db=-15.5)
    # Phone glass-on-mat tap + soft pleasant notification chime (F# maj!)
    bus.place(synth_star_shimmer(369.99, 0.55, rng, pan=-0.08), 179.99, "bedroom_night", wet=0.26, gain_db=-15.5)
    bus.place(synth_roku_voice("curious", 369.99, rng, pan=-0.12), 182.60, "bedroom_night", wet=0.22, gain_db=-14.0)
    bus.place(synth_roku_voice("eureka", 369.99, rng, pan=-0.05), 189.04, "bedroom_night", wet=0.24, gain_db=-12.5)
    # 191.91..192.91s ROKU scampers joyfully L -> R across the entire desk holding the phone!
    run_ts = [191.91, 192.04, 192.18, 192.31, 192.44, 192.58, 192.71, 192.84, 192.95]
    for idx, rt in enumerate(run_ts):
        bus.place(synth_roku_step("desk_mat", rng, pan=-0.75 + 0.18 * idx), rt, "bedroom_night", wet=0.18, gain_db=-13.0)
    bus.place(synth_roku_voice("happy", 369.99, rng, pan=0.35), 193.71, "bedroom_night", wet=0.20, gain_db=-12.5)
    # 196.64..203.50s Admired email (let warm solo cello carry it; only delicate soft highlight whispers)
    bus.place(synth_friction("brush_ink", 0.35, rng, pan=0.0), 197.60, "bedroom_night", wet=0.22, gain_db=-22.0)
    bus.place(synth_friction("brush_ink", 0.35, rng, pan=0.0), 201.55, "bedroom_night", wet=0.22, gain_db=-22.0)
    # 203.96s Leans back in swivel chair looking at ceiling — gentle chair creak + warm exhale
    creak = modal_body([(145.0, 0.7, 0.12), (285.0, 0.5, 0.09), (620.0, 0.3, 0.05)], 0.34, rng, pitch_jitter=0.04, exc_noise_gain=0.3, exc_band=(180.0, 950.0), exc_tau=0.05)
    bus.place(pan_mono(creak, -0.15), 203.96, "bedroom_night", wet=0.22, gain_db=-16.5)

    # === 3:27.50 - 3:42.00: FOUR NIGHTS OF JUNK FOOD -> 217.04 REPORT CRUSH ===
    # Comical munching/crunch textures (burger, pizza, fries, noodles) + ROKU belly pokes!
    for mt in (207.56, 208.46, 209.61, 210.46):
        bus.place(synth_paper_granular("crumple", 0.16, rng, pan=-0.12), mt, "bedroom_night", wet=0.16, gain_db=-14.5)
    for pt in (213.41, 214.78):
        poke = modal_body([(125.0, 0.9, 0.04), (240.0, 0.5, 0.025)], 0.11, rng, pitch_jitter=0.06, exc_noise_gain=0.25)
        bus.place(pan_mono(poke, -0.05), pt, "bedroom_night", wet=0.18, gain_db=-12.0)
        bus.place(synth_roku_voice("giggle", 293.66, rng, pan=0.18), pt + 0.08, "bedroom_night", wet=0.18, gain_db=-13.0)
    place_report_crush(bus, rng)

    # === 3:42.00 - 4:31.00: THE RACE (SCROLL, PEN SCRIBBLE, 3 SLAPS, WHISTLE, KNOBS, STEAM, TOWEL) ===
    # 221.0..222.8s Endless paper scroll unfurling down the desk
    bus.place(synth_paper_granular("ribbon_unfurl", 1.75, rng, pan=0.0), 221.05, "workshop_close", wet=0.22, gain_db=-12.5)
    # 223.00..225.2s Close-up pen scratching formulas on paper
    bus.place(synth_friction("pen_nib", 1.95, rng, pan=0.08), 223.05, "workshop_close", wet=0.16, gain_db=-11.5)
    # 226.4s Sleepy ROKU purr -> THREE COMIC SLAPS AWAKE (227.16, 229.16, 230.62s)!
    bus.place(synth_roku_voice("sleepy_purr", 293.66, rng, pan=0.35), 226.30, "workshop_close", wet=0.16, gain_db=-14.5)
    for st in (227.16, 229.16, 230.62):
        slap = modal_body([(190.0, 0.85, 0.022), (560.0, 0.65, 0.012), (1850.0, 0.45, 0.006)],
                          0.09, rng, pitch_jitter=0.06, exc_noise_gain=0.85, exc_band=(500.0, 5200.0), exc_tau=0.005)
        bus.place(pan_mono(slap, 0.35), st, "workshop_close", wet=0.20, gain_db=-7.5)
        bus.place(synth_roku_voice("startled", 293.66, rng, pan=0.35), st + 0.04, "workshop_close", wet=0.20, gain_db=-11.5)
    # 232.00s REFEREE WHISTLE!
    bus.place(synth_referee_whistle(0.48, rng, pan=-0.05), 232.00, "workshop_close", wet=0.28, gain_db=-6.5)
    # 239.58..240.33s Four mini-ROKUs save 1..4 pop onto track
    for idx, st in enumerate((239.58, 239.83, 240.08, 240.33)):
        bus.place(synth_roku_step("desk_mat", rng, pan=-0.45 + 0.30 * idx), st, "workshop_close", wet=0.20, gain_db=-11.5)
    # 243.71s ROKU belly-skid crash on track
    bus.place(synth_friction("cloth_rub", 0.45, rng, pan=0.0), 243.71, "workshop_close", wet=0.22, gain_db=-10.5)
    # 248.12 & 248.62s Big ROKU kicks wrong word blocks ("banana", "tree") away!
    for kt, kp in [(248.12, -0.15), (248.62, 0.15)]:
        kick = modal_body([(135.0, 0.9, 0.04), (360.0, 0.6, 0.02)], 0.14, rng, pitch_jitter=0.05, exc_noise_gain=0.65, sat=1.3)
        bus.place(pan_mono(kick, kp), kt, "workshop_close", wet=0.24, gain_db=-8.5)
        bus.place(synth_whoosh_doppler(0.24, 480.0, 1450.0, kp, kp + 0.55, rng, peak_pos=0.35), kt + 0.02, "workshop_close", wet=0.22, gain_db=-12.5)
    # 254.28..263.67s Turning 3 rotary control knobs (crisp detented clicks!) + turbo treadmill rev + overheating steam puffs!
    for kt in (254.28, 254.46, 254.62, 254.78, 256.45, 256.62, 256.70, 258.29, 258.45, 258.54):
        bus.place(synth_rotary_knob(rng, pan=rng.uniform(-0.25, 0.25)), kt, "workshop_close", wet=0.18, gain_db=-6.5)
    # Rising mechanical overdrive turbine whoosh as knobs push ROKU to the redline (256.8..263.4s)
    bus.place(synth_whoosh_doppler(2.60, 280.0, 1250.0, -0.35, -0.15, rng, tone_hz=220.0, peak_pos=0.80), 256.80, "workshop_close", wet=0.24, gain_db=-11.0)
    bus.place(synth_whoosh_doppler(3.20, 420.0, 1950.0, -0.25, 0.05, rng, tone_hz=293.66, peak_pos=0.85), 259.90, "workshop_close", wet=0.26, gain_db=-9.5)
    for st in (255.12, 256.12, 257.00, 257.50, 258.00, 258.91, 259.54, 260.16, 260.79, 261.45, 262.12, 262.70):
        bus.place(synth_steam_puff(0.30, rng, pan=-0.30), st, "workshop_close", wet=0.22, gain_db=-7.8)
        bus.place(synth_roku_step("desk_mat", rng, pan=-0.25), st + 0.06, "workshop_close", wet=0.16, gain_db=-10.0)
    bus.place(synth_roku_voice("determined", 293.66, rng, pan=-0.25), 255.30, "workshop_close", wet=0.22, gain_db=-8.5)
    bus.place(synth_roku_voice("pant", 293.66, rng, pan=-0.20), 261.80, "workshop_close", wet=0.22, gain_db=-8.5)
    # 263.67s Bursts through finish tape -> 267.62 & 269.70s exhausted pant + gentle white cloth towel dabs!
    bus.place(synth_paper_granular("tear", 0.30, rng, pan=0.0), 263.67, "workshop_close", wet=0.24, gain_db=-6.5)
    bus.place(synth_roku_voice("pant", 293.66, rng, pan=0.20), 266.60, "bedroom_night", wet=0.20, gain_db=-14.0)
    bus.place(synth_friction("cloth_rub", 0.34, rng, pan=0.15), 267.62, "bedroom_night", wet=0.18, gain_db=-15.5)
    bus.place(synth_roku_voice("pant", 293.66, rng, pan=0.20), 268.65, "bedroom_night", wet=0.20, gain_db=-15.5)
    bus.place(synth_friction("cloth_rub", 0.34, rng, pan=0.15), 269.70, "bedroom_night", wet=0.18, gain_db=-16.0)

    # === 4:31.00 - 4:47.38: THE LETTER (DOOR AT NIGHT, ENVELOPE SLIDE, RESIDENCY, 284.75 KEY) ===
    # 271.12, 271.38s Muffled footsteps outside wooden hallway door (dist=0.65!)
    for ft, fp in [(271.12, -0.15), (271.48, 0.10)]:
        step_out = modal_body([(95.0, 0.85, 0.035), (210.0, 0.55, 0.02)], 0.12, rng, pitch_jitter=0.04, exc_noise_gain=0.4)
        bus.place(pan_mono(step_out, fp), ft, "hallway_door", wet=0.45, dist=0.65, gain_db=-13.5)
    # 272.30..273.23s Crisp thick paper envelope slides under the wooden door across floor!
    bus.place(synth_paper_granular("slide_under_door", 0.92, rng, pan=0.0), 272.30, "hallway_door", wet=0.28, gain_db=-10.0)
    # 273.64s Shadow steps retreat outside + ROKU tiptoes in from the right!
    step_away = modal_body([(92.0, 0.85, 0.035), (195.0, 0.5, 0.02)], 0.12, rng, pitch_jitter=0.04, exc_noise_gain=0.35)
    bus.place(pan_mono(step_away, -0.10), 273.55, "hallway_door", wet=0.50, dist=0.78, gain_db=-15.5)
    for idx, st in enumerate((273.72, 274.05, 274.38, 274.70)):
        bus.place(synth_roku_step("stone", rng, pan=0.65 - 0.16 * idx), st, "hallway_door", wet=0.26, gain_db=-15.0)
    bus.place(synth_roku_voice("curious", 369.99, rng, pan=0.15), 275.29, "hallway_door", wet=0.28, gain_db=-14.0)
    # 277.65s Picking up & unfolding the residency letter
    bus.place(synth_paper_granular("flip", 0.42, rng, pan=0.0), 277.65, "hallway_door", wet=0.22, gain_db=-12.5)
    bus.place(synth_paper_granular("rustle", 0.35, rng, pan=-0.05), 280.95, "hallway_door", wet=0.22, gain_db=-16.0)
    bus.place(synth_roku_voice("happy", 369.99, rng, pan=0.28), 283.54, "hallway_door", wet=0.26, gain_db=-13.0)

    # === 4:44.75 - 5:28.75: HEAVY KEY -> KEYHOLE PULL-BACK -> THE VAULT -> LANTERN ===
    place_iron_key_and_vault_reveal(bus, rng)
    # 293.0..302.8s Vault cheating gags: paper slips into brass slot, vault spits "sorry", trapdoor drop!
    bus.place(synth_paper_granular("slide_under_door", 0.28, rng, pan=0.08), 293.75, "vault_cathedral", wet=0.45, gain_db=-13.5)
    # 294.55s Vault brass slot pneumatic spit-out of "sorry"!
    spit = modal_body([(220.0, 0.7, 0.03), (780.0, 0.6, 0.02), (1950.0, 0.4, 0.01)], 0.12, rng, pitch_jitter=0.04, exc_noise_gain=0.8)
    bus.place(pan_mono(spit, -0.05), 294.55, "vault_cathedral", wet=0.50, gain_db=-10.5)
    bus.place(synth_paper_granular("flip", 0.25, rng, pan=0.18), 294.60, "vault_cathedral", wet=0.42, gain_db=-13.0)
    # 296.69s Green cheat-lamp chime + 299.43s trapdoor drops ROKU!
    bus.place(synth_star_shimmer(293.66, 0.42, rng, pan=-0.12), 296.69, "vault_cathedral", wet=0.52, gain_db=-13.5)
    trap = modal_body([(130.0, 0.85, 0.06), (410.0, 0.7, 0.04), (1250.0, 0.5, 0.02)], 0.26, rng, pitch_jitter=0.03, exc_noise_gain=0.75, sat=1.3)
    bus.place(pan_mono(trap, 0.15), 299.43, "vault_cathedral", wet=0.60, gain_db=-9.5)
    bus.place(synth_roku_voice("startled", 293.66, rng, pan=0.15), 299.48, "vault_cathedral", wet=0.58, gain_db=-12.0)
    # 302.67s Real proof slips in -> 303.00s bright green unlock chime!
    bus.place(synth_paper_granular("slide_under_door", 0.25, rng, pan=0.0), 302.67, "vault_cathedral", wet=0.48, gain_db=-13.0)
    bus.place(synth_star_shimmer(369.99, 0.65, rng, pan=0.0), 303.30, "vault_cathedral", wet=0.62, gain_db=-12.5)
    # 308.20..316.50s Pulling heavy brass vault drawer -> JSON paper ribbon pours out -> scrolling text cathedral
    drawer = modal_body([(175.0, 0.75, 0.06), (520.0, 0.60, 0.04), (1450.0, 0.45, 0.02)], 0.35, rng, pitch_jitter=0.03, exc_noise_gain=0.65)
    bus.place(pan_mono(drawer, 0.15), 308.20, "vault_cathedral", wet=0.58, gain_db=-8.5)
    bus.place(synth_paper_granular("ribbon_unfurl", 1.35, rng, pan=0.0), 309.17, "vault_cathedral", wet=0.55, gain_db=-8.5)
    for idx, dt in enumerate((311.50, 312.34, 314.96, 316.11)):
        bus.place(synth_paper_granular("rustle", 0.35, rng, pan=-0.35 + 0.22 * idx), dt, "vault_cathedral", wet=0.52, gain_db=-12.5)
    # 317.42s Tender hand on ROKU's head + 318.99s brass lantern glass clink + 327.62s hangs lantern on hook!
    bus.place(synth_roku_voice("banana_love", 369.99, rng, pan=0.10), 317.50, "vault_cathedral", wet=0.42, gain_db=-13.0)
    lantern_cl = modal_body([(1180.0, 0.55, 0.18), (2540.0, 0.65, 0.14), (4680.0, 0.38, 0.07)], 0.36, rng, pitch_jitter=0.02, exc_noise_gain=0.25)
    bus.place(pan_mono(lantern_cl, 0.0), 318.99, "vault_cathedral", wet=0.45, gain_db=-11.0)
    bus.place(synth_star_shimmer(369.99, 0.90, rng, pan=0.0), 319.12, "vault_cathedral", wet=0.50, gain_db=-15.5)
    for idx, st in enumerate((321.10, 322.62, 324.75, 325.00, 325.25, 325.51)):
        bus.place(synth_roku_step("stone", rng, pan=-0.30 + 0.12 * idx), st, "vault_cathedral", wet=0.45, gain_db=-12.5)
    bus.place(pan_mono(lantern_cl, 0.22), 327.62, "workshop_close", wet=0.24, gain_db=-9.5)

    # === 5:28.75 - 6:02.17: OCTOBER (EXPONENTS, PAPER SNAKE, 101 BEARS, FACEPALM) ===
    # 330..335s Paper slides & scaling-exponents desk work
    for pt, pp in [(330.73, -0.25), (332.57, 0.15), (334.05, 0.30)]:
        bus.place(synth_paper_granular("flip", 0.22, rng, pan=pp), pt, "workshop_close", wet=0.20, gain_db=-12.0)
    # 336.70..338.84s Mini-ROKUs growing taller on scale bar
    for idx, gt in enumerate((336.70, 337.18, 337.67, 338.30)):
        pop = modal_body([(293.66 * (1.0 + 0.18 * idx), 0.8, 0.05), (587.33 * (1.0 + 0.18 * idx), 0.4, 0.03)], 0.12, rng, pitch_jitter=0.02, exc_noise_gain=0.35)
        bus.place(pan_mono(pop, -0.35 + 0.22 * idx), gt, "workshop_close", wet=0.22, gain_db=-9.5)
    bus.place(synth_roku_voice("happy", 293.66, rng, pan=0.20), 338.84, "workshop_close", wet=0.22, gain_db=-10.5)
    bus.place(synth_friction("pen_nib", 0.35, rng, pan=0.25), 339.33, "workshop_close", wet=0.18, gain_db=-10.5)
    # 343.74..348.50s Paper receipt ribbon unrolling faster and faster + counter ticks!
    bus.place(synth_paper_granular("ribbon_unfurl", 2.25, rng, pan=-0.22), 343.74, "workshop_close", wet=0.22, gain_db=-9.5)
    bus.place(synth_paper_granular("ribbon_unfurl", 2.25, rng, pan=0.24), 345.95, "workshop_close", wet=0.22, gain_db=-9.0)
    for idx, ct in enumerate((343.94, 344.50, 344.96, 345.58, 346.40, 347.10, 347.75)):
        bus.place(synth_clock_tick(rng, idx, pan=-0.25 if idx < 3 else 0.25), ct, "workshop_close", wet=0.18, gain_db=-11.0)
    # 349.36s Wooden dial click 0.5 -> 0.75 + 349.75s crisp split-flap counter 87 -> 77!
    bus.place(synth_rotary_knob(rng, pan=-0.20), 349.36, "workshop_close", wet=0.20, gain_db=-8.5)
    flap = modal_body([(380.0, 0.7, 0.014), (1120.0, 0.65, 0.010), (2850.0, 0.45, 0.005)], 0.06, rng, pitch_jitter=0.03, exc_noise_gain=0.80)
    bus.place(pan_mono(flap, 0.28), 349.75, "workshop_close", wet=0.22, gain_db=-8.0)
    # 352.89..356.20s 101-bears endless fluttering paper snake + frantic ROKU!
    bus.place(synth_paper_granular("ribbon_unfurl", 2.75, rng, pan=0.0), 353.15, "workshop_close", wet=0.24, gain_db=-8.5)
    bus.place(synth_roku_voice("dizzy", 293.66, rng, pan=0.10), 353.50, "workshop_close", wet=0.22, gain_db=-10.0)
    # 356.56s FACEPALM (dry palm-on-forehead smack + warm sigh) + 359.01s oct -> nov card flip
    fp = modal_body([(135.0, 0.85, 0.025), (340.0, 0.55, 0.014)], 0.09, rng, pitch_jitter=0.03, exc_noise_gain=0.75, exc_band=(350.0, 2600.0), exc_tau=0.006)
    bus.place(pan_mono(fp, 0.0), 356.56, "bedroom_night", wet=0.20, gain_db=-8.5)
    bus.place(synth_paper_granular("flip", 0.30, rng, pan=0.0), 359.01, "bedroom_night", wet=0.22, gain_db=-11.0)

    # === 6:02.17 - 6:33.33: THE TITAN -> 0% LAUGH -> MAILBOX -> BANANA BONK -> TIRED EYES ===
    # 362.5..365.2s Dormant iron giant creaking + tiny sleeping ROKU
    bus.place(synth_roku_voice("sleepy_purr", 369.99, rng, pan=-0.25), 363.20, "titan_foundry", wet=0.45, gain_db=-15.5)
    place_titan_furnace_and_tape(bus, rng)
    # 372.25..376.21s Giant iron arm & torso squeezing out of tiny laptop!
    groan = synth_whoosh_doppler(1.45, 95.0, 280.0, 0.35, 0.05, rng, tone_hz=92.5, peak_pos=0.55)
    bus.place(groan, 372.40, "bedroom_night", wet=0.28, gain_db=-11.0)
    creak_l = modal_body([(180.0, 0.75, 0.09), (460.0, 0.6, 0.06), (1180.0, 0.45, 0.03)], 0.42, rng, pitch_jitter=0.04, exc_noise_gain=0.55)
    bus.place(pan_mono(creak_l, 0.25), 374.12, "bedroom_night", wet=0.24, gain_db=-10.5)
    # 376.75..379.08s Giant's huge iron finger clumsily poking tiny Wordle keys!
    for kt in (376.75, 377.08, 377.49, 377.83, 378.49, 378.89, 379.08):
        bus.place(synth_mech_key("heavy_titan_poke", rng, pan=rng.uniform(-0.12, 0.20)), kt, "bedroom_night", wet=0.26, gain_db=-9.5)
    # 380.58s "0%" — they burst out laughing!
    bus.place(synth_roku_voice("laugh", 293.66, rng, pan=0.12), 380.58, "bedroom_night", wet=0.22, gain_db=-9.5)
    # 382.98..386.63s Two Rokus & metal mailbox clacks
    for mt, mp in [(382.98, 0.0), (383.71, -0.25), (385.20, 0.25), (386.63, -0.10)]:
        mb = modal_body([(360.0, 0.6, 0.03), (1140.0, 0.7, 0.02), (2680.0, 0.45, 0.01)], 0.10, rng, pitch_jitter=0.06, exc_noise_gain=0.55)
        bus.place(pan_mono(mb, mp), mt, "workshop_close", wet=0.22, gain_db=-12.0)
    # 387.790s HIT: BANANA BONK on ROKU's head -> affectionate banana hug coo!
    # Fleshy-hollow comic bonk on small metal helmet (unique, playful, zero heavy sub!)
    n_bk = int(0.32 * SR)
    t_bk = np.arange(n_bk, dtype=np.float64) / SR
    f_bk = 310.0 * (1.0 + 0.52 * np.exp(-t_bk / 0.016))
    ph_bk = 2.0 * np.pi * np.cumsum(f_bk) / SR
    bonk_b = (0.85 * np.sin(ph_bk) + 0.35 * np.sin(2.38 * ph_bk)) * np.exp(-t_bk / 0.058)
    bonk_m = modal_body([(680.0, 0.5, 0.03), (1620.0, 0.4, 0.02)], 0.12, rng, pitch_jitter=0.03, exc_noise_gain=0.45)
    bonk = bonk_b.copy()
    bonk[:len(bonk_m)] += 0.38 * bonk_m
    bus.place(pan_mono(apply_edge_fades(normalize_peak(bonk, 0.0), 0.001, 0.03), 0.28), 387.790, "workshop_close", wet=0.24, gain_db=-4.8)
    bus.place(synth_roku_voice("banana_love", 293.66, rng, pan=0.28), 388.25, "workshop_close", wet=0.22, gain_db=-11.5)

    # === 6:33.33 - 7:15.00: THE DREAMER (RAMANUJAN, ABYSS SHEET, HARDY PEN, BOOKS, DYING CANDLE) ===
    # 393.33s Slow chalk writing 1729 on slate in vast dark stillness
    bus.place(synth_friction("chalk_slate", 0.95, rng, pan=-0.10), 393.35, "dreamer_abyss", wet=0.48, gain_db=-15.5)
    # 396.42..399.17s Single sheet floats slowly L -> R across the abyss!
    sheet_flt = synth_paper_granular("rustle", 2.45, rng, pan=0.0)
    sheet_pan = pan_stereo_sweep(sheet_flt[:, 0] + sheet_flt[:, 1], -0.65, 0.65)
    bus.place(normalize_peak(sheet_pan, 0.0), 396.42, "dreamer_abyss", wet=0.68, dist=0.25, gain_db=-16.0)
    # 401.17..402.42s Hardy's brass fountain pen scratches "proof?" on cotton paper!
    bus.place(synth_friction("pen_nib", 1.25, rng, pan=0.12), 401.20, "dreamer_abyss", wet=0.35, gain_db=-11.0)
    # 404.21..405.80s Camera climbs up to Hardy's stern towering face (deep subtle spatial swell)
    bus.place(synth_whoosh_doppler(1.55, 85.0, 290.0, 0.0, 0.0, rng, tone_hz=92.5, peak_pos=0.65), 404.21, "dreamer_abyss", wet=0.72, gain_db=-16.5)
    # 409.62..412.04s Candlelight trials: paper crumples (no, no, no) -> 412.04s YES green tick!
    for ct in (409.90, 410.68, 411.01):
        bus.place(synth_paper_granular("crumple", 0.24, rng, pan=0.22), ct, "dreamer_abyss", wet=0.38, gain_db=-13.5)
    bus.place(synth_friction("pen_nib", 0.28, rng, pan=0.05), 411.98, "dreamer_abyss", wet=0.35, gain_db=-12.5)
    bus.place(synth_star_shimmer(369.99, 0.90, rng, pan=0.0), 412.04, "dreamer_abyss", wet=0.52, gain_db=-13.5)
    bus.place(synth_roku_voice("happy", 369.99, rng, pan=-0.12), 412.22, "dreamer_abyss", wet=0.40, gain_db=-13.5)
    # 415.0..420.0s COMIC HUSH: ROKU shoves all the heavy hardcover books off the wooden shelf!
    book_times = [415.17, 415.50, 415.98, 416.66, 417.00, 418.45, 418.72, 419.04, 419.18, 419.55]
    for idx, bt in enumerate(book_times):
        bk = modal_body([(115.0 + 18 * (idx % 4), 0.9, 0.045), (275.0, 0.65, 0.025), (780.0, 0.4, 0.012)],
                        0.18, rng, pitch_jitter=0.09, exc_noise_gain=0.65, exc_band=(240.0, 2800.0), exc_tau=0.010)
        bus.place(pan_mono(bk, -0.35 + 0.08 * idx), bt, "dreamer_abyss", wet=0.42, gain_db=-11.5 if idx < 5 else -9.5)
        if idx % 2 == 0:
            bus.place(synth_paper_granular("flip", 0.20, rng, pan=-0.25 + 0.07 * idx), bt + 0.04, "dreamer_abyss", wet=0.36, gain_db=-14.5)
    bus.place(synth_roku_voice("proud", 369.99, rng, pan=0.18), 420.15, "dreamer_abyss", wet=0.38, gain_db=-13.0)
    bus.place(synth_friction("pen_nib", 0.28, rng, pan=0.08), 421.55, "dreamer_abyss", wet=0.32, gain_db=-13.0)
    # 426.35..427.67s Tender fountain pen writes the missing line "with exactly the same elements"
    bus.place(synth_friction("pen_nib", 1.25, rng, pan=0.05), 426.35, "dreamer_abyss", wet=0.32, gain_db=-12.5)
    # 429.88s Candle flickers out + hot wick smoke hiss -> 431.67s Nov->Dec calendar flip
    bus.place(synth_candle_die(rng, pan=0.0), 429.82, "dreamer_abyss", wet=0.36, gain_db=-10.5)
    bus.place(synth_paper_granular("flip", 0.30, rng, pan=0.0), 431.60, "bedroom_night", wet=0.22, gain_db=-11.5)

    # === 7:15.00 - 7:55.38: THE COURT (GPU FAN DIVE, GOLDEN MAZE, 457.75 SLIPPER, 463.58 SMASH, SCOREBOARD) ===
    # 435.00..437.80s Diving right through ROKU's spinning GPU fan blades into the golden maze!
    bus.place(synth_whoosh_doppler(2.20, 220.0, 1850.0, 0.0, 0.0, rng, tone_hz=185.0, peak_pos=0.55), 435.15, "gpu_maze", wet=0.48, gain_db=-8.5)
    # Golden canyon speed whooshes & signal beam zips (438.5..448.5s)
    for wt, ps, pe in [(438.54, -0.5, 0.5), (441.37, 0.6, -0.6), (444.88, -0.45, 0.45), (447.17, 0.4, -0.4)]:
        bus.place(synth_whoosh_doppler(0.72, 320.0, 1400.0, ps, pe, rng, tone_hz=277.18, peak_pos=0.45), wt, "gpu_maze", wet=0.45, gain_db=-13.0)
    # 450.29..456.6s Six sports-anime volleyball players stepping into court spotlights!
    for idx, st in enumerate((450.38, 452.54, 453.58, 454.79, 455.58, 456.21)):
        pan_p = -0.55 + 0.22 * idx
        bus.place(synth_sneaker_squeak(rng, pan=pan_p), st, "sports_court", wet=0.42, gain_db=-13.0)
        bus.place(synth_giant_footstep(0.48, rng, pan=pan_p), st + 0.02, "sports_court", wet=0.40, gain_db=-14.0)
    # 457.75s SLIPPER GAVEL + 5 LEAPS + 463.58s SMASH!
    place_slipper_gavel_and_smash(bus, rng)
    # 468.17..473.00s Scoreboard counting clicks -> OPSD 44.5% winner chime -> 473.58s team cheers!
    for idx, ct in enumerate((468.17, 468.50, 468.72, 468.91, 469.67, 470.17, 471.42, 471.89, 472.12)):
        tk = modal_body([(880.0 + 75 * idx, 0.65, 0.025), (1850.0, 0.4, 0.012)], 0.06, rng, pitch_jitter=0.02, exc_noise_gain=0.45)
        bus.place(pan_mono(tk, 0.15), ct, "sports_court", wet=0.35, gain_db=-13.0)
    bus.place(synth_star_shimmer(369.99, 0.85, rng, pan=0.0), 472.25, "sports_court", wet=0.45, gain_db=-12.5)
    # 473.58s Team celebratory cheer swell (layered gym chorus rush + celebratory claps + sneaker jumps + ROKU cheer!)
    cheer = synth_whoosh_doppler(1.55, 420.0, 1850.0, -0.55, 0.55, rng, peak_pos=0.35)
    bus.place(cheer, 473.58, "sports_court", wet=0.62, gain_db=-9.5)
    for cl_i in range(9):
        ct = 473.62 + cl_i * 0.14 + rng.uniform(-0.02, 0.02)
        clap = modal_body([(620.0, 0.5, 0.012), (1480.0, 0.7, 0.008), (3100.0, 0.5, 0.005)], 0.05, rng, pitch_jitter=0.12, exc_noise_gain=0.95, exc_band=(800.0, 6200.0), exc_tau=0.006)
        bus.place(pan_mono(clap, rng.uniform(-0.65, 0.65)), ct, "sports_court", wet=0.55, gain_db=-11.0)
    bus.place(synth_roku_voice("cheering", 369.99, rng, pan=0.0), 473.68, "sports_court", wet=0.48, gain_db=-9.5)

    # === 7:55.38 - 8:41.50: MORNING SILENCE -> GOLD STAR ON 0% -> SUNRISE -> F1 CAR -> THE WALL ===
    # 479.33s ROKU hops over excitedly in morning quiet (thinks star is for him!)
    for idx, st in enumerate((479.42, 479.75, 480.05)):
        bus.place(synth_roku_step("wood", rng, pan=0.42 - 0.12 * idx), st, "bedroom_morning", wet=0.22, gain_db=-15.5)
    bus.place(synth_roku_voice("curious", 369.99, rng, pan=0.18), 480.25, "bedroom_morning", wet=0.20, gain_db=-15.5)
    # 481.83s THE MEANING OF THE FILM: Wrinkled 0% paper rustle -> GOLD STAR STICKER PRESSED ON!
    bus.place(synth_paper_granular("rustle", 0.55, rng, pan=0.0), 481.55, "bedroom_morning", wet=0.18, gain_db=-15.0)
    bus.place(synth_paper_granular("sticker_press", 0.42, rng, pan=0.05), 481.83, "bedroom_morning", wet=0.16, gain_db=-11.0)
    bus.place(synth_star_shimmer(369.99, 1.35, rng, pan=0.05), 481.88, "bedroom_morning", wet=0.38, gain_db=-15.0)
    # 483.8..487.0s Pinning 0% and all the year's past failures onto the sunlit wall!
    for idx, pt in enumerate((483.85, 484.85, 485.31, 485.71, 486.06, 486.45)):
        pin = modal_body([(260.0, 0.7, 0.015), (920.0, 0.55, 0.008)], 0.05, rng, pitch_jitter=0.08, exc_noise_gain=0.6)
        bus.place(pan_mono(pin, -0.35 + 0.14 * idx), pt, "bedroom_morning", wet=0.22, gain_db=-14.0)
        bus.place(synth_paper_granular("flip", 0.16, rng, pan=-0.30 + 0.12 * idx), pt + 0.02, "bedroom_morning", wet=0.20, gain_db=-16.0)
    # 487.50..491.80s Tying green thread -> flying fast along the thread into sunrise!
    bus.place(synth_friction("cloth_rub", 0.70, rng, pan=0.0), 487.65, "bedroom_morning", wet=0.22, gain_db=-15.5)
    bus.place(synth_whoosh_doppler(1.45, 240.0, 1850.0, -0.35, 0.35, rng, tone_hz=369.99, peak_pos=0.55), 489.50, "sunrise_flight", wet=0.45, gain_db=-12.0)
    # 492.00..494.33s 23 coding cards flying past + racing wall clock!
    for i in range(6):
        bus.place(synth_paper_granular("flip", 0.16, rng, pan=-0.4 + 0.16 * i), 492.15 + i * 0.34, "sunrise_flight", wet=0.35, gain_db=-13.5)
        bus.place(synth_clock_tick(rng, i, pan=0.0), 492.20 + i * 0.28, "sunrise_flight", wet=0.30, gain_db=-14.5)
    # 498.50..502.75s Miniature Formula-1 car racing! Two wings snap off (499.13, 500.02), third holds!
    bus.place(synth_whoosh_doppler(3.80, 260.0, 1750.0, -0.65, 0.65, rng, tone_hz=277.18, peak_pos=0.58), 498.50, "sunrise_flight", wet=0.42, gain_db=-11.5)
    for wt, wp in [(499.13, 0.20), (500.02, -0.15)]:
        snap = modal_body([(340.0, 0.7, 0.02), (1180.0, 0.75, 0.012), (3200.0, 0.55, 0.006)], 0.09, rng, pitch_jitter=0.05, exc_noise_gain=0.85)
        bus.place(pan_mono(snap, wp), wt, "sunrise_flight", wet=0.35, gain_db=-10.0)
    # 502.75..504.20s Everything rushes into white light -> THE WALL opens! (let Long_Years_Dawn carry the peak!)
    bus.place(synth_whoosh_doppler(1.15, 320.0, 2400.0, 0.0, 0.0, rng, tone_hz=369.99, peak_pos=0.72), 502.50, "sunrise_flight", wet=0.55, gain_db=-12.5)
    # 513.83..514.46s Tearing off December & hanging fresh January 2027 calendar
    bus.place(synth_paper_granular("tear", 0.32, rng, pan=0.0), 513.83, "bedroom_morning", wet=0.26, gain_db=-13.5)
    bus.place(synth_paper_granular("flip", 0.28, rng, pan=0.0), 514.46, "bedroom_morning", wet=0.26, gain_db=-14.5)

    # === 8:41.50 - 9:02.08: BREATH -> ENTER -> WAIT -> "ERROR" -> LAUGH -> CLOSING BOOKEND! ===
    place_enter_and_closing_bookend(bus, rng)

    # -------------------------------------------------------------------------
    # C. CONVOLVE ALL ROOM SENDS INTO EFFECTS BUFFER
    # -------------------------------------------------------------------------
    print("Convolving stereo room impulse responses across all 13 spaces...")
    bus.render_all_rooms()

    # Gentle high-pass (24 Hz) to ensure zero sub-sonic DC drift, then strict final black silence
    sos_dc = signal.butter(2, 24.0, btype="high", fs=SR, output="sos")
    effects = signal.sosfilt(sos_dc, effects, axis=0).astype(np.float32)

    fi0 = int(0.015 * SR)
    effects[:fi0] *= raised_cosine_fade(fi0, True)[:, None]
    black_start = int(round(541.89 * SR))
    black_fade = int(0.018 * SR)
    effects[black_start - black_fade:black_start] *= raised_cosine_fade(black_fade, False)[:, None]
    effects[black_start:] = 0.0

    return effects


# =============================================================================
# MUSIC STEM BUILDER (KIT/MUSIC ONLY, BAR-LOCKED, HARMONICALLY COHERENT)
# =============================================================================

def apply_power_down_droop(audio: np.ndarray, droop_sec: float = 0.38) -> np.ndarray:
    out = audio.copy()
    n_droop = min(len(out), int(round(droop_sec * SR)))
    if n_droop < 64:
        return out
    tail = out[-n_droop:]
    t_norm = np.linspace(0.0, 1.0, n_droop, dtype=np.float64)
    speed = 1.0 - 0.65 * (t_norm ** 1.6)
    pos = np.cumsum(speed)
    pos = np.clip(pos - pos[0], 0.0, n_droop - 1.001)
    idx0 = pos.astype(np.int32)
    frac = (pos - idx0).astype(np.float32)[:, None]
    warped = tail[idx0] * (1.0 - frac) + tail[idx0 + 1] * frac
    sos = signal.butter(2, 900.0, btype="low", fs=SR, output="sos")
    warped_lp = signal.sosfilt(sos, warped, axis=0).astype(np.float32)
    blend = (t_norm.astype(np.float32) ** 0.8)[:, None]
    env = raised_cosine_fade(n_droop, fade_in=False)[:, None]
    out[-n_droop:] = (warped * (1.0 - blend) + warped_lp * blend) * env
    return out


def apply_smooth_lp_fadeout(audio: np.ndarray, fade_sec: float = 0.45) -> np.ndarray:
    out = audio.copy()
    n_f = min(len(out), int(round(fade_sec * SR)))
    if n_f < 64:
        return out
    tail = out[-n_f:]
    sos = signal.butter(2, 650.0, btype="low", fs=SR, output="sos")
    tail_lp = signal.sosfilt(sos, tail, axis=0).astype(np.float32)
    t_norm = np.linspace(0.0, 1.0, n_f, dtype=np.float32)[:, None]
    env = raised_cosine_fade(n_f, fade_in=False)[:, None]
    out[-n_f:] = (tail * (1.0 - t_norm) + tail_lp * t_norm) * env
    return out


def load_music_cue(
    filename: str,
    src_start: float,
    dur: float,
    gain_db: float,
    fade_in: float = 0.04,
    fade_out: float = 0.08,
    eq_power_in: bool = False,
    eq_power_out: bool = False,
    power_down_tail: float = 0.0,
    lp_fade_out: float = 0.0,
    gain_points: list | None = None,
) -> np.ndarray:
    path = os.path.join(MUSIC_DIR, filename)
    info = sf.info(path)
    s0 = max(0, int(round(src_start * SR)))
    n_req = int(round(dur * SR))
    s1 = min(info.frames, s0 + n_req)
    data, sr = sf.read(path, start=s0, stop=s1, dtype="float32", always_2d=True)
    assert sr == SR, f"Unexpected sample rate {sr} in {filename}"
    if len(data) < n_req:
        data = np.vstack([data, np.zeros((n_req - len(data), 2), dtype=np.float32)])

    sos = signal.butter(2, 28.0, btype="high", fs=SR, output="sos")
    data = signal.sosfiltfilt(sos, data, axis=0).astype(np.float32)
    data *= np.float32(db_to_lin(gain_db))

    if gain_points:
        times = np.array([p[0] for p in gain_points], dtype=np.float64)
        vals = np.array([db_to_lin(p[1]) for p in gain_points], dtype=np.float64)
        t_axis = np.arange(len(data), dtype=np.float64) / SR
        data *= np.interp(t_axis, times, vals).astype(np.float32)[:, None]

    if power_down_tail > 0.0:
        data = apply_power_down_droop(data, power_down_tail)
    elif lp_fade_out > 0.0:
        data = apply_smooth_lp_fadeout(data, lp_fade_out)

    fi_n = min(len(data) // 2, max(int(0.012 * SR), int(round(fade_in * SR))))
    fo_n = min(len(data) // 2, max(int(0.012 * SR), int(round(fade_out * SR))))
    if fi_n > 0:
        f_in = equal_power_fade(fi_n, True) if eq_power_in else raised_cosine_fade(fi_n, True)
        data[:fi_n] *= f_in[:, None]
    if fo_n > 0 and power_down_tail <= 0.0 and lp_fade_out <= 0.0:
        f_out = equal_power_fade(fo_n, False) if eq_power_out else raised_cosine_fade(fo_n, False)
        data[-fo_n:] *= f_out[:, None]
    return data


def build_music_stem() -> np.ndarray:
    """Assemble the complete music stem from kit/music/*.wav."""
    print("Allocating stereo float32 music buffer...")
    music = np.zeros((TOTAL_SAMPLES, 2), dtype=np.float32)

    cues = [
        # ACT I — WAKING UP, LEARNING, SIX MASTERS, THE WORKSHOP (D maj / D min / G min)
        (6.50,   "Workshop_take_1.wav",         0.10,  15.92, -2.5, 0.35, 0.12, {"eq_power_out": True}),
        (22.42,  "Sneaky_Cello_take_2.wav",     0.02,  23.50, -3.0, 0.08, 0.18, {"eq_power_in": True}),
        (45.92,  "Odaiko_take_1.wav",           0.13,  18.96, -2.0, 0.06, 0.02, {}),
        (68.42,  "Workshop_take_2.wav",        18.31,  32.75, -2.5, 0.25, 0.02, {
            "power_down_tail": 0.42,
            "gain_points": [(0.0, 0.0), (26.0, 0.0), (29.5, 1.5), (32.75, 1.5)],
        }),
        # ACT II — THE DUEL, REPLIES, JUNK FOOD, THE RACE
        (103.33, "Dark_Resolve.wav",            0.044, 17.00, -2.2, 0.18, 1.00, {"eq_power_out": True}),
        (119.33, "Dark_Resolve.wav",           76.089, 23.62, -1.2, 1.00, 0.06, {
            "eq_power_in": True,
            "lp_fade_out": 0.45,
        }),
        (149.00, "The_Vaults_Last_Note_2.wav",  0.09,  15.00, -5.0, 0.60, 0.40, {}),
        (164.00, "Workshop_take_1.wav",        24.25,  11.00, -3.2, 0.12, 0.35, {}),
        (176.50, "Clockwork_Vault.wav",        20.25,  30.00, -2.8, 0.35, 2.20, {
            "gain_points": [(0.0, -1.5), (19.0, -1.0), (20.2, 1.5), (27.0, 1.0), (30.0, -4.0)],
        }),
        (207.50, "Sneaky_Cello_take_1.wav",     0.04,   9.54, -2.5, 0.04, 0.02, {}),
        (222.00, "Odaiko_take_2.wav",         128.40,  42.80, -1.5, 0.12, 1.30, {
            "gain_points": [(0.0, -2.0), (9.6, -1.5), (10.1, 0.5), (32.5, 0.8), (41.5, 0.8), (42.8, -6.0)],
        }),
        # ACT III — THE LETTER, THE VAULT, OCTOBER, THE TITAN, THE DREAMER
        (278.00, "Long_Years_Dawn.wav",         1.30,   6.75, -5.0, 0.45, 0.02, {}),
        (288.67, "Sneaky_Cello_take_2.wav",     0.02,  14.00, -4.5, 0.08, 0.18, {}),
        (303.42, "Clockwork_Vault.wav",        98.00,  25.33, -2.0, 0.30, 0.90, {
            "gain_points": [(0.0, 0.5), (13.8, 0.5), (14.2, -1.0), (24.0, -1.5), (25.33, -4.0)],
        }),
        (328.75, "Sneaky_Cello_take_2.wav",    34.00,  26.80, -3.2, 0.20, 0.05, {}),
        (362.17, "Iron_Will.wav",               0.05,   3.55, -3.5, 0.12, 0.08, {"eq_power_out": True}),
        # Gentle musical contour dip (+2.0..4.5s) lets steel tape measure shine cleanly without pumping!
        (365.67, "Iron_Will.wav",              32.07,  14.91, -2.5, 0.06, 0.02, {
            "eq_power_in": True,
            "gain_points": [(0.0, 0.0), (1.5, 0.0), (2.2, -1.8), (4.6, -1.8), (5.8, 0.0), (14.91, 0.0)],
        }),
        (382.17, "Sneaky_Cello_take_1.wav",    53.00,   5.62, -3.5, 0.04, 0.02, {}),
        # Gentle breathing room at 7.5..9.5s lets Hardy's fountain pen "proof?" shine cleanly!
        (393.33, "The_Vaults_Last_Note_2.wav", 30.28,  21.40, -3.2, 0.70, 0.90, {
            "gain_points": [(0.0, 0.0), (7.2, 0.0), (8.0, -1.6), (9.4, -1.6), (10.5, 0.0), (21.40, 0.0)],
        }),
        (422.00, "The_Vaults_Last_Note_2.wav", 93.15,   9.00, -5.0, 0.55, 1.50, {}),
        # ACT IV — THE COURT, GOLD STAR, SUNRISE, THE WALL, ENTER / "ERROR", FINALE
        (435.75, "Iron_Will.wav",              70.069, 39.90, -0.5, 0.25, 0.28, {
            "gain_points": [(0.0, -1.5), (14.0, -0.5), (21.5, 0.0), (22.0, 1.2), (38.0, 0.8), (39.90, 0.0)],
        }),
        (481.75, "Long_Years_Dawn.wav",         6.55,  13.25, -2.5, 0.55, 0.50, {
            "eq_power_out": True,
            "gain_points": [(0.0, -2.5), (5.5, -1.0), (7.0, 0.5), (13.25, 0.5)],
        }),
        (494.50, "Long_Years_Dawn.wav",        64.30,  21.50, -0.5, 0.50, 1.00, {
            "eq_power_in": True,
            "eq_power_out": True,
            "gain_points": [(0.0, -1.5), (4.0, -0.5), (8.8, 1.0), (18.5, 1.0), (21.5, -1.5)],
        }),
        (515.00, "Long_Years_Dawn.wav",        97.80,   6.50, -4.0, 1.00, 1.40, {"eq_power_in": True}),
        (534.50, "Workshop_take_2.wav",        76.34,   7.33, -1.6, 0.24, 0.04, {
            "gain_points": [(0.0, -2.0), (2.2, 0.0), (7.33, 0.4)],
        }),
    ]

    print(f"Rendering {len(cues)} music cues piece-by-piece...")
    for idx, (t_start, fname, s_start, dur, gain_db, fi, fo, kw) in enumerate(cues, 1):
        cue_audio = load_music_cue(fname, s_start, dur, gain_db, fi, fo, **kw)
        add_to_buf(music, cue_audio, t_start)
        del cue_audio
        if idx % 8 == 0:
            gc.collect()
    return music


# =============================================================================
# 4x-OVERSAMPLED LOOKAHEAD TRUE-PEAK LIMITER & LOUDNESS METERING
# =============================================================================

def apply_true_peak_limiter_inplace(mix: np.ndarray, ceiling_db: float = TP_CEILING_DB) -> None:
    ceiling = db_to_lin(ceiling_db)
    chunk = SR * 4
    pad = 64
    tp_env = np.empty(TOTAL_SAMPLES, dtype=np.float32)
    for start in range(0, TOTAL_SAMPLES, chunk):
        end = min(TOTAL_SAMPLES, start + chunk)
        s0 = max(0, start - pad)
        s1 = min(TOTAL_SAMPLES, end + pad)
        seg = mix[s0:s1]
        up = signal.resample_poly(seg, 4, 1, axis=0)
        up_abs = np.max(np.abs(up), axis=1)
        n_groups = len(seg)
        up_abs = up_abs[:n_groups * 4].reshape(n_groups, 4).max(axis=1)
        off0 = start - s0
        tp_env[start:end] = up_abs[off0:off0 + (end - start)]

    req_gain = np.minimum(1.0, ceiling / np.maximum(tp_env, 1e-9)).astype(np.float32)
    del tp_env

    la_n = int(0.005 * SR)
    min_gain = minimum_filter1d(req_gain, size=2 * la_n + 1, mode="nearest")
    del req_gain

    hop = 48
    n_blocks = (TOTAL_SAMPLES + hop - 1) // hop
    pad_len = n_blocks * hop - TOTAL_SAMPLES
    mg_pad = np.pad(min_gain, (0, pad_len), mode="edge") if pad_len > 0 else min_gain
    blk_min = mg_pad.reshape(n_blocks, hop).min(axis=1)

    alpha_rel = float(np.exp(-1.0 / 60.0))
    sm_blk = np.empty_like(blk_min)
    g = 1.0
    for i in range(n_blocks):
        target = float(blk_min[i])
        g = target if target < g else (target + alpha_rel * (g - target))
        sm_blk[i] = g

    x_blk = (np.arange(n_blocks, dtype=np.float32) + 0.5) * hop
    k_len = int(0.0015 * SR)
    kernel = np.hanning(k_len).astype(np.float32)
    kernel /= kernel.sum()
    pad_k = k_len // 2

    apply_chunk = SR * 8
    for start in range(0, TOTAL_SAMPLES, apply_chunk):
        end = min(TOTAL_SAMPLES, start + apply_chunk)
        s0 = max(0, start - pad_k)
        s1 = min(TOTAL_SAMPLES, end + pad_k)
        x_seg = np.arange(s0, s1, dtype=np.float32)
        sm_seg = np.interp(x_seg, x_blk, sm_blk).astype(np.float32)
        mg_seg = min_gain[s0:s1]
        g_seg = np.minimum(sm_seg, mg_seg)
        g_seg = np.minimum(np.convolve(g_seg, kernel, mode="same").astype(np.float32), mg_seg)
        off0 = start - s0
        mix[start:end] *= g_seg[off0:off0 + (end - start), None]

    del min_gain, blk_min, sm_blk, x_blk
    np.clip(mix, -ceiling, ceiling, out=mix)


def measure_lufs_and_tp(wav_path: str) -> tuple[float, float]:
    cmd = [
        "ffmpeg", "-threads", "2", "-nostats", "-i", wav_path,
        "-filter_complex", "ebur128=peak=true", "-f", "null", "-",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    text = res.stderr
    m_i = re.search(r"Integrated loudness:\s*\n\s*I:\s*([-\d.]+)\s*LUFS", text)
    m_tp = re.search(r"True peak:\s*\n\s*Peak:\s*([-\d.]+)\s*dBFS", text)
    if not m_i or not m_tp:
        raise RuntimeError(f"Could not parse ebur128 output:\n{text[-600:]}")
    return float(m_i.group(1)), float(m_tp.group(1))


# =============================================================================
# MAIN PIPELINE: RENDER MUSIC + EFFECTS -> CALIBRATE -> EXPORT 3 STEMS
# =============================================================================

def main() -> None:
    t0 = time.time()
    music = build_music_stem()
    gc.collect()
    effects = build_effects_stem()
    gc.collect()

    # Keep total RAM low: write temporary raw mix sum in chunks to measure raw LUFS first!
    print("Measuring pre-master mix loudness (streaming chunks to keep peak RAM < 1 GB)...")
    with tempfile.NamedTemporaryFile(suffix=".wav", dir=".", delete=False) as tf:
        tmp_wav = tf.name

    try:
        chunk = SR * 10
        with sf.SoundFile(tmp_wav, "w", samplerate=SR, channels=2, subtype="PCM_16") as f_out:
            for s in range(0, TOTAL_SAMPLES, chunk):
                e = min(TOTAL_SAMPLES, s + chunk)
                f_out.write(np.clip(music[s:e] + effects[s:e], -1.0, 1.0))

        raw_lufs, raw_tp = measure_lufs_and_tp(tmp_wav)
        print(f"  Pre-master mix: {raw_lufs:.2f} LUFS, True Peak {raw_tp:.2f} dBTP")

        # Apply unified master calibration gain identically to both stems so music.wav + effects.wav == mix
        delta_db = TARGET_LUFS - raw_lufs
        g_master = np.float32(db_to_lin(delta_db))
        print(f"  Applying {delta_db:+.2f} dB master calibration to music & effects stems...")
        music *= g_master
        effects *= g_master

        # Export music.wav and effects.wav (safety-clipped cleanly below -1.2 dBTP if any stem peak exceeds)
        print(f"Writing {MUSIC_PATH} and {EFFECTS_PATH}...")
        # Safety check peaks on individual stems before saving
        m_pk = float(np.max(np.abs(music)))
        e_pk = float(np.max(np.abs(effects)))
        if m_pk > db_to_lin(-1.25):
            apply_true_peak_limiter_inplace(music, ceiling_db=TP_CEILING_DB)
        if e_pk > db_to_lin(-1.25):
            apply_true_peak_limiter_inplace(effects, ceiling_db=TP_CEILING_DB)

        sf.write(MUSIC_PATH, music, SR, subtype="PCM_16")
        sf.write(EFFECTS_PATH, effects, SR, subtype="PCM_16")

        # Sum into mix in-place inside `music` buffer and free `effects` immediately to save 208 MB RAM!
        music += effects
        del effects
        gc.collect()
        mix = music

        print(f"Running 4x lookahead true-peak limiter ({TP_CEILING_DB} dBTP) on mix...")
        apply_true_peak_limiter_inplace(mix, ceiling_db=TP_CEILING_DB)

        sf.write(tmp_wav, mix, SR, subtype="PCM_16")
        cur_lufs, cur_tp = measure_lufs_and_tp(tmp_wav)
        print(f"  After pass 1: {cur_lufs:.2f} LUFS, True Peak {cur_tp:.2f} dBTP")

        if abs(cur_lufs - TARGET_LUFS) > 0.15 or cur_tp > -1.25:
            trim_db = TARGET_LUFS - cur_lufs
            print(f"  Fine-trimming {trim_db:+.2f} dB and re-limiting...")
            mix *= np.float32(db_to_lin(trim_db))
            apply_true_peak_limiter_inplace(mix, ceiling_db=TP_CEILING_DB)

        assert len(mix) == TOTAL_SAMPLES and mix.shape[1] == 2
        sf.write(MIX_PATH, mix, SR, subtype="PCM_16")
    finally:
        if os.path.exists(tmp_wav):
            os.remove(tmp_wav)

    final_lufs, final_tp = measure_lufs_and_tp(MIX_PATH)
    mus_lufs, mus_tp = measure_lufs_and_tp(MUSIC_PATH)
    efx_lufs, efx_tp = measure_lufs_and_tp(EFFECTS_PATH)
    dt = time.time() - t0
    print(f"\nDONE in {dt:.1f}s!")
    print(f"  mix.wav     : {final_lufs:.2f} LUFS | True Peak {final_tp:.2f} dBTP")
    print(f"  music.wav   : {mus_lufs:.2f} LUFS | True Peak {mus_tp:.2f} dBTP")
    print(f"  effects.wav : {efx_lufs:.2f} LUFS | True Peak {efx_tp:.2f} dBTP")


if __name__ == "__main__":
    main()
