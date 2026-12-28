#!/usr/bin/env python3
"""Rebuild the two music edits. Requires numpy, soundfile and ffmpeg with rubberband."""
from pathlib import Path
import argparse
import json
import subprocess
import tempfile
import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parent
SR = 48000
EXTRA = 436000
START = round(8.370 * SR)  # take 1 transient at 9.765; film offset is 1.395 s
END = START + EXTRA
FADE = round(.120 * SR)
HANDLE = round(.200 * SR)


def stretch(source, a, b, length):
    """Pitch-preserving stereo stretch, including source tails on both sides."""
    rate = (b - a) * SR / length
    handle = round(HANDLE * rate)
    clip = source[round(a * SR) - handle:round(b * SR) + handle]
    with tempfile.TemporaryDirectory(dir=ROOT) as directory:
        inp, out = Path(directory) / 'in.wav', Path(directory) / 'out.wav'
        sf.write(inp, clip, SR, subtype='FLOAT')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(inp),
                        '-af', f'rubberband=tempo={rate:.12f}:transients=crisp:detector=compound:phase=laminar:channels=together',
                        '-c:a', 'pcm_f32le', str(out)], check=True)
        audio, _ = sf.read(out, dtype='float32', always_2d=True)
    required = length + 2 * HANDLE
    if len(audio) < required:
        raise RuntimeError(f'Stretcher returned {len(audio)} samples; need {required}')
    return audio[:required].astype(np.float64)


def blend(left, right):
    # Complementary raised cosine: shared stereo weights, smooth endpoints.
    t = np.linspace(0, 1, len(left))[:, None]
    w = .5 - .5 * np.cos(np.pi * t)
    return left * (1 - w) + right * w


def make_insert(source, idea):
    if idea == 'a':
        audio = stretch(source, 17.765, 26.765, EXTRA)
    else:
        first = round(EXTRA * 4 / 9)
        x = stretch(source, 13.765, 17.765, first)
        y = stretch(source, 29.765, 34.765, EXTRA - first)
        join = HANDLE + first
        audio = np.empty((EXTRA + 2 * HANDLE, 2))
        audio[:join] = x[:join]
        audio[join:] = y[HANDLE:]
        audio[join-FADE:join+FADE] = blend(
            x[join-FADE:join+FADE], y[HANDLE-FADE:HANDLE+FADE])
    # Match the surrounding short-term RMS with a single gain per idea.
    body = audio[HANDLE:HANDLE + EXTRA]
    audio *= .158 / np.sqrt(np.mean(body ** 2))
    time = (np.arange(len(audio)) - HANDLE + START) / SR
    # Gentle March dip; no gating, no added material.
    march = np.clip((time - 11.25) / .7, 0, 1) * np.clip((14.2 - time) / .7, 0, 1)
    audio *= (1 - (.10 if idea == 'a' else .14) * march)[:, None]
    # Reserve headroom within the editable passage without altering protected audio.
    if np.max(np.abs(audio)) >= .79:
        audio *= .79 / np.max(np.abs(audio))
    return audio


def build(music, source, idea):
    insert = make_insert(source, idea)
    result = np.concatenate([music[:START], insert[HANDLE:HANDLE + EXTRA], music[START:]]).astype(np.float64)
    result[START-FADE:START+FADE] = blend(
        music[START-FADE:START+FADE], insert[HANDLE-FADE:HANDLE+FADE])
    result[END-FADE:END+FADE] = blend(
        insert[HANDLE+EXTRA-FADE:HANDLE+EXTRA+FADE], music[START-FADE:START+FADE])
    return result.astype(np.float32)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-only', action='store_true', help='Measure candidates without writing deliverables.')
    args = parser.parse_args()
    music, rate = sf.read(ROOT / 'in/music.wav', dtype='float32', always_2d=True)
    source, source_rate = sf.read(ROOT / 'in/Workshop_take_1.wav', dtype='float32', always_2d=True)
    assert rate == source_rate == SR and music.shape == (1536000, 2)
    report = {}
    for idea in ['a', 'b']:
        audio = build(music, source, idea)
        prefix = np.array_equal(audio[:379200], music[:379200])
        suffix = np.array_equal(audio[912000:], music[476000:])
        arrival = round(9.5 * SR) + EXTRA
        arrival_exact = np.array_equal(audio[arrival:arrival+20000], music[456000:476000])
        assert audio.shape == (1972000, 2) and prefix
        assert suffix and arrival_exact and np.isfinite(audio).all()
        # The user's approved original peak is allowed in protected audio only.
        assert np.max(np.abs(audio[379200:912000])) < .8
        joins = [START-FADE, START+FADE, END-FADE, END+FADE]
        if idea == 'b':
            join = START + round(EXTRA * 4 / 9)
            joins.extend([join-FADE, join+FADE])
        report[idea] = dict(samples=len(audio), sample_rate=SR, channels=2,
            prefix_exact=prefix, suffix_exact=suffix, arrival_exact=arrival_exact,
            global_peak=float(np.max(np.abs(audio))),
            editable_peak=float(np.max(np.abs(audio[379200:912000]))),
            edited_rms=float(np.sqrt(np.mean(audio[START:END] ** 2))),
            reference_rms=float(np.sqrt(np.mean(music[384000:480000] ** 2))),
            max_boundary_step=max(float(np.max(np.abs(audio[j] - audio[j-1]))) for j in joins),
            changed_protected_samples=int(np.count_nonzero(audio[:379200] != music[:379200])
                                          + np.count_nonzero(audio[912000:] != music[476000:])))
        if not args.check_only:
            path = ROOT / f'read_{idea}.wav'
            sf.write(path, audio, SR, subtype='FLOAT')
            decoded, decoded_rate = sf.read(path, dtype='float32', always_2d=True)
            assert decoded_rate == SR and sf.info(path).subtype == 'FLOAT'
            assert np.array_equal(decoded, audio)
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
