#!/usr/bin/env python3
"""Rebuild two music-only seams from the supplied WAVs; no generated music."""
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfiltfilt, fftconvolve

ROOT = Path(__file__).resolve().parent
SR = 48000
N = 2780000

def read(name):
    x, sr = sf.read(ROOT / 'in' / name, dtype='float64')
    assert sr == SR and x.shape[1] == 2
    return x

def idx(sec):
    return round((sec - 520) * SR)

def rise(t, a, b):
    u = np.clip((t - a) / (b - a), 0, 1)
    return u * u * (3 - 2 * u)

def common_tone(x):
    # Only F# octaves; exclude the title's D/A and the credits' A#.
    out = np.zeros_like(x)
    for hz in [184.9972, 369.9944, 739.9888, 1479.9777]:
        sos = butter(3, [hz * .985, hz * 1.015], 'bandpass', fs=SR, output='sos')
        out += sosfiltfilt(sos, x, axis=0)
    return out

def db(x):
    return 20 * np.log10(max(float(np.sqrt(np.mean(x * x))), 1e-12))

def longest(mask, origin=544):
    edges = np.diff(np.r_[False, mask, False].astype(int))
    starts, ends = np.flatnonzero(edges == 1), np.flatnonzero(edges == -1)
    if not len(starts):
        return 0., None
    k = np.argmax(ends - starts)
    return (ends[k] - starts[k]) / SR, origin + starts[k] / SR

def main():
    title, credits = read('title_music.wav'), read('credits_music.wav')
    original = np.concatenate([title, credits])
    effects = np.concatenate([read('title_effects.wav'), read('credits_effects.wav')])
    source = read('Long_Years_Dawn.wav')
    assert original.shape == effects.shape == (N, 2)
    seam = len(title)
    start, end = idx(541.9), idx(556.)
    t = 520 + np.arange(start, end) / SR
    dry = original[start:end].copy()
    dry[np.arange(start, end) >= seam] = 0
    # Continue the exact source clock backwards from credits sample zero.
    source_indices = 97 * SR + np.arange(start, end) - seam
    bed = source[source_indices] * 10 ** (-2 / 20)
    credit_reference = original[start:end].copy()
    credit_reference[np.arange(start, end) < seam] = 0

    # A short, deterministic reverb of the title's shared F# component.
    feed = common_tone(dry)
    feed *= (rise(t, 543.2, 543.6) * (1 - rise(t, 545.1, 545.35)))[:, None]
    rng = np.random.default_rng(719)
    rt = np.arange(round(3.2 * SR)) / SR
    ir = rng.normal(size=len(rt)) * np.exp(-rt / .62)
    ir[:round(.025 * SR)] = 0
    tail = np.column_stack([fftconvolve(feed[:, ch], ir)[:len(t)] for ch in range(2)])
    # Fixed gain, not a compressor: no pumping or level-dependent processing.
    measure = (t >= 545.5) & (t < 545.9)
    tail *= 10 ** (-27 / 20) / np.sqrt(np.mean(tail[measure] ** 2))
    bass = common_tone(bed)
    outputs = {}
    for name in ['a', 'b']:
        if name == 'a':
            title_part = dry * (1 - rise(t, 545.15, 545.70))[:, None]
            ring = tail * (rise(t, 545., 545.30) * (1 - rise(t, 547.3, 548.5)))[:, None]
            gain = .68 * rise(t, 545.70, 547.42) + .32 * rise(t, 547.42, 551.5)
            blend = rise(t, 548.5, 551.5)
            credit_part = ((1 - blend[:, None]) * bed + blend[:, None] * credit_reference) * gain[:, None]
        else:
            title_part = dry * (1 - rise(t, 545.05, 545.70))[:, None]
            ring = .55 * tail * (rise(t, 545., 545.25) * (1 - rise(t, 546.3, 547.3)))[:, None]
            # Earlier F# pickup, then open the harmony once D/A has gone.
            reveal = rise(t, 545.70, 546.25)
            pickup = bass * (1 - reveal[:, None]) + bed * reveal[:, None]
            gain = .48 * rise(t, 545., 545.70) + .37 * rise(t, 545.70, 547.42) + .15 * rise(t, 547.42, 550.)
            blend = rise(t, 548., 550.)
            credit_part = ((1 - blend[:, None]) * pickup + blend[:, None] * credit_reference) * gain[:, None]
        result = original.copy()
        result[start:end] = title_part + ring + credit_part
        # Deliberately retain the exact title hit and copy the original after restoration.
        result[:idx(545.)] = original[:idx(545.)]
        restore = 551.5 if name == 'a' else 550.
        result[idx(restore):] = original[idx(restore):]
        result = result.astype(np.float32)
        assert np.array_equal(result[:start], original[:start])
        assert np.array_equal(result[end:], original[end:])
        assert np.array_equal(result[idx(541.9):idx(545.)], original[idx(541.9):idx(545.)])
        assert np.max(np.abs(result.astype(float) + effects)) < .83
        sf.write(ROOT / f'tail_{name}.wav', result, SR, subtype='FLOAT')
        check, sr = sf.read(ROOT / f'tail_{name}.wav', dtype='float32')
        assert check.shape == (N, 2) and sr == SR and np.array_equal(check, result)
        outputs[name] = result

    lines = ['# Title into credits', '',
        '**A — shared-tone ring (chosen).** The title hit remains sample-identical through 545.0. Its D/A body releases by 545.70 while a reverberated F# extracted from the supplied title carries into the dark. The original-clock credits preroll grows from 545.70, reaches 68% of its bed gain at the lamp click, and returns sample-for-sample to the original credits at 551.50. I choose A for the longer title release and gentler credits entrance.', '',
        '**B — earlier pickup.** An F#-only version of the supplied credits preroll enters at 545.0 under a shorter title ring. The full credits harmony opens from 545.70 to 546.25, reaches 85% of bed gain at the lamp click, and returns exactly to the original at 550.0. This gives the credits more forward motion and a clearer pickup.', '',
        '## Checks', '',
        'Harmonic check: FFT peaks in the title tail are D (~589 Hz), A (~440 Hz), and F# (~185 Hz); the credits entry is F# major (F#, A#, C#). Full chords therefore do not overlap: the D/A title body is gone at 545.70 before the full credits chord enters. Only F# octave bands bridge the harmony. No pitch shift or time stretch. Source alignment is exactly 97.000 seconds at credits sample zero; both crossfades use that same sample clock. All reverb comes from the supplied title. Effects are used only for checking, never written into the deliverables.', '',
        'Validation below is signal-based, including the supplied effects; it is not a claim of a completed human listening audition. Levels are stereo RMS dBFS over each 0.1-second interval. Quiet measurements cover the seam window 544–550, avoiding intentional silence at the film ending. “Quiet” means both channels below -60 dBFS sample magnitude; a separate 10 ms RMS measurement is included.', '']
    for name, x in outputs.items():
        mix = x.astype(float) + effects
        segment = x[idx(544):idx(550)]
        duration, at = longest(np.max(abs(segment), axis=1) < .001)
        blocks = segment.reshape(-1, 480, 2)
        quiet = np.sqrt(np.mean(blocks ** 2, axis=(1, 2))) < .001
        qdur, _ = longest(np.repeat(quiet, 480))
        zeros, _ = longest(np.all(segment == 0, axis=1))
        # Boundary differences are compared with adjacent natural sample slopes.
        boundaries = [545., 545.70, 520 + seam / SR, 550. if name == 'b' else 551.5, 556.]
        boundary_checks = []
        for sec in boundaries:
            j = idx(sec)
            jump = np.max(abs(x[j].astype(float) - x[j-1]))
            local = np.max(abs(np.diff(x[j-480:j+480].astype(float), axis=0)))
            boundary_checks.append(f'{sec:.5f}: {jump:.6f}/{local:.6f}')
        full_quiet = np.max(abs(x), axis=1) < .001
        full_duration, full_at = longest(full_quiet, origin=520)
        lines.append(f'- **{name.upper()}** full-file longest sample quiet stretch: {full_duration:.6f} s beginning at film {full_at:.6f} s (includes all untouched quiet passages). Boundary adjacent-sample differences / local ±10 ms maximum: ' + '; '.join(boundary_checks) + '. Smooth envelopes have zero endpoint slope; no hard splice is introduced.')
        lines.append(f'- **{name.upper()}**: {len(x):,} frames, 48 kHz stereo FLOAT; music peak {abs(x).max():.8f}; music + effects peak {abs(mix).max():.8f}; longest sample quiet stretch {duration*1000:.3f} ms'+(f' at {at:.6f} s' if at else '')+f'; longest quiet 10 ms RMS run {qdur*1000:.1f} ms; digital silence {zeros*1000:.3f} ms. Outside 541.90–556.0: exact float32 equality, max difference 0; title hit 541.90–545.0: exact equality. All assertions passed after WAV round trip.')
    lines += ['', '| Film interval (s) | Original RMS | A RMS | B RMS | A + FX peak | B + FX peak |', '|---|---:|---:|---:|---:|---:|']
    for i in range(60):
        sec = 544 + i / 10
        sl = slice(idx(sec), idx(sec + .1))
        lines.append(f'| {sec:.1f}–{sec+.1:.1f} | {db(original[sl]):.2f} | {db(outputs["a"][sl]):.2f} | {db(outputs["b"][sl]):.2f} | {abs(outputs["a"][sl]+effects[sl]).max():.5f} | {abs(outputs["b"][sl]+effects[sl]).max():.5f} |')
    lines += ['', 'Rebuild: `python tail/tail.py` (Python, NumPy, SciPy, SoundFile). No limiter, compressor, normalization of the completed mix, or edits outside the permitted interval. Exact original samples resume well before the 556.0 deadline.']
    (ROOT / 'notes.md').write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines[10:15]))

if __name__ == '__main__':
    main()
