#!/usr/bin/env python3
"""Build three 36–60 s music-only alternatives. python3 june.py"""
import os
for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = '1'
from pathlib import Path
import hashlib
import resource
import numpy as np
import soundfile as sf
from scipy import signal

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
SR, N = 48000, 1152000
T = 36 + np.arange(N) / SR

def read(path, start, end, dtype='float32'):
    with sf.SoundFile(path) as f:
        assert f.samplerate == SR and f.channels == 2
        f.seek(round(start * SR))
        return f.read(round((end-start)*SR), dtype=dtype)

def digest(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1024*1024), b''):
            h.update(block)
    return h.hexdigest()

def db(x):
    return 20*np.log10(max(float(x), 1e-12))

def rms(x):
    return np.sqrt(np.mean(x.astype('float64')**2))

def ramp(t, a, b):
    return .5-.5*np.cos(np.pi*np.clip((t-a)/(b-a), 0, 1))

def onsets(x, origin=0, threshold=.12):
    # Positive spectral flux: 21 ms windows, 5 ms hop; report peak times.
    _, times, z = signal.stft(x.mean(axis=1), SR, nperseg=1024, noverlap=784)
    flux = np.maximum(np.diff(abs(z), axis=1), 0).sum(axis=0)
    peaks, _ = signal.find_peaks(flux, distance=28, prominence=max(flux)*threshold)
    return origin+times[peaks+1]

def sample(x, positions):
    idx = np.arange(len(x))
    return np.column_stack([np.interp(positions*SR, idx, x[:,c], left=0, right=0)
                            for c in range(2)]).astype('float32')

def hp(x, hz):
    return signal.sosfilt(signal.butter(2, hz, 'highpass', fs=SR, output='sos'), x, axis=0).astype('float32')

protected = ['music.wav', 'effects.wav', 'mix.wav', 'build.py', 'notes.md']
before = {p: digest(p) for p in protected}
original_pcm = read('music.wav', 36, 60, 'int16')
original = original_pcm.astype('float32')/32768
cello = read('kit/music/Sneaky_Cello_take_1.wav', 0, 30)
taiko = read('kit/music/Odaiko_take_1.wav', 0, 30)
c_on = onsets(cello[20*SR:29*SR], 38.37)
t_on = onsets(taiko[:5*SR])
# Measure the actual mastered cello gain, rather than assuming the master gain.
ref = sample(cello, T-18.37)
mask = (T>=39)&(T<42)
gain = float(np.sum(ref[mask]*original[mask], dtype='float64') /
             np.sum(ref[mask]**2, dtype='float64'))

def nearest(values, target):
    return float(values[np.argmin(abs(values-target))])

# All pickups use isolated recorded opening strokes (no following source attack).
configs = {
 'a': ([43.46,44.44,45.39], [-31,-28,-25], 1.38, -4.7, 45.40, .43),
 'b': ([45.39], [-29], 2.40, -6.0, 45.65, .55),
 'c': ([42.49,43.46,44.44,44.90,45.39], [-34,-31,-28,-27,-25], 3.395, -4.0, 45.25, .33),
}
report = ['# June transition alternatives', '',
 'All files cover film **36.000–60.000 s**; file time 0 is film time 36. '
 'Only the supplied cello and Odaiko recordings are used. Rebuild with `python3 june.py`.', '',
 '**A — sparse pickups.** Quiet drum strokes at 43.46, 44.44 and 45.39 follow the cello attacks, '
 'with shorter gaps toward June. The cello carries across the softened arrival at 45.92 and leaves by 46.12; '
 'the taiko reaches its original timing at 48.50 and original level at 51.00.', '',
 '**B — cello-led.** The cello stays forward longer, with just one quiet drum pickup at 45.39. '
 'The 45.92 arrival is the softest of the three, with cello ringing through 46.12 and the drums growing to their old level by 51.00.', '',
 '**C — gathering pulse.** Five drum strokes start at 42.49 and become closer and louder through 45.39. '
 'The cello yields earlier, giving the 45.92 arrival more weight while keeping it below the original entry level; '
 'the old timing and level return at 48.50 and 51.00.', '',
 '**My choice: A.** Its three pickups give June a clear lead-in without making the transition as busy as C or as restrained as B. '
 'This is an editorial choice based on the timing and measurements; headphone audition remains necessary because this environment provides no audible monitoring.', '',
 '## Method and measured checks', '',
 'Onsets use positive spectral flux with a 1024-frame window and 240-frame hop (5 ms resolution). '
 'Pickup positions come from measured cello attacks, not a guessed BPM. The last cello attack is moved from 45.885 to 45.920 '
 'by a smooth 35 ms delay after 45.40; the next attack is excluded. '
 'The complete taiko attack near source 12.080 replaces the original entry at source 12.130. '
 'Its 50 ms offset is smoothly recovered by 48.50 using stereo-linked interpolation. '
 'Pickups are high-passed at 100 Hz; cello bass is progressively reduced with a 180 Hz high-pass during the handoff. '
 'Short raised-cosine edits preserve recorded decays, with no generated instruments or added reverb.', '',
 f'Measured cello-to-master gain: {db(gain):.3f} dB. '
 'Levels below are stereo RMS dBFS in non-overlapping 0.25 s windows, not LUFS.', '']
levels = {}
for name,(targets, loudness, hit, entry_db, yield_start, cut_cello) in configs.items():
    # Keep the original PCM until the edit; crossfade to the unfaded cello source.
    delay = .035*ramp(T,45.40,45.82)
    c = sample(cello, T-18.37-delay)*gain
    bass_share = ramp(T,43.8,45.80)
    c = c*(1-bass_share[:,None]) + hp(c,180)*bass_share[:,None]
    c *= (1-(1-cut_cello)*ramp(T,yield_start,45.92))[:,None]
    c *= (1-ramp(T,45.96,46.12))[:,None]
    takeover = ramp(T,42,42.40)
    c = original*(1-takeover[:,None]) + c*takeover[:,None]
    c[T>=46.12] = 0
    drums = np.zeros_like(c)
    events = []
    source_hit = nearest(t_on,hit)
    for target, target_db in zip(targets,loudness):
        target = nearest(c_on,target)
        start = target-.04
        duration = min(.72,45.89-start)
        q = np.arange(round(duration*SR))/SR
        stroke = sample(taiko,source_hit-.04+q)
        stroke = hp(stroke,100)
        stroke *= (ramp(q,0,.008)*(1-ramp(q,duration-.12,duration)))[:,None]
        stroke *= 10**(target_db/20)/rms(stroke[:min(len(stroke),12000)])
        a=round((start-36)*SR)
        drums[a:a+len(stroke)] += stroke
        events.append((source_hit,target))
    # Start before the spectral peak so the entire recorded attack is included.
    source_pos = T-33.79-.05*(1-ramp(T,46.30,48.50))
    main = sample(taiko,source_pos)*gain
    main *= ramp(T,45.88,45.895)[:,None]
    main *= (10**(entry_db*(1-ramp(T,46.20,51))/20))[:,None]
    # Same source phase by 48.50; recover the actual mastered waveform by 49.50.
    recover = ramp(T,48.50,49.50)
    old_scaled = original*10**(entry_db*(1-ramp(T,46.20,51))/20)[:,None]
    main = main*(1-recover[:,None])+old_scaled*recover[:,None]
    drums += main
    result = c+drums
    pcm = np.rint(result*32768)
    assert np.max(abs(pcm))<32767, 'Clipping: reduce edit gain'
    pcm = pcm.astype('int16')
    # Exact copied samples, not a float round-trip, outside the local edit.
    pcm[T<42] = original_pcm[T<42]
    pcm[T>=51] = original_pcm[T>=51]
    path = f'june_{name}.wav'
    sf.write(path,pcm,SR,subtype='PCM_16')
    check=sf.read(path,dtype='int16')[0]
    info=sf.info(path)
    assert info.frames==N and info.channels==2 and info.samplerate==SR and info.subtype=='PCM_16'
    assert np.array_equal(check[:24000],original_pcm[:24000])
    assert np.array_equal(check[-24000:],original_pcm[-24000:])
    assert np.array_equal(check[15*SR:],original_pcm[15*SR:])
    y=check.astype('float32')/32768
    levels[name]=[db(rms(y[round((s-36)*SR):round((s-35.75)*SR)])) for s in np.arange(43,50,.25)]
    # Check output stems independently so masking cannot hide a rhythmic clash.
    cs=onsets(c[6*SR:11*SR],42,.14)
    ds=onsets(drums[6*SR:11*SR],42,.10)
    pickups=[float(v) for v in ds if v<45.8]
    errors=[min(abs(cs-v))*1000 for v in pickups]
    low=signal.sosfilt(signal.butter(2,120,'lowpass',fs=SR,output='sos'),y,axis=0)
    local=(T>=43)&(T<46.5)
    ref_low=signal.sosfilt(signal.butter(2,120,'lowpass',fs=SR,output='sos'),original,axis=0)
    true_peak=0.
    for a in range(0,N,SR):
        chunk=y[max(0,a-128):min(N,a+SR+128)]
        true_peak=max(true_peak,float(np.max(abs(signal.resample_poly(chunk,4,1,axis=0)))))
    assert true_peak<1
    floor_blocks = y[7*SR:14*SR].reshape(-1,480,2)
    floor_db = 20*np.log10(np.maximum(np.sqrt(np.mean(floor_blocks**2,axis=(1,2))),1e-12))
    assert np.min(floor_db)>-50, 'Unexpected gap in transition'
    arrival_c = nearest(cs,45.92)
    arrival_d = nearest(ds,45.92)
    assert abs(arrival_c-45.92)<.006 and abs(arrival_d-45.92)<.006
    report += [f'### {name.upper()}', '',
      f'{info.frames} frames; 48 kHz, stereo PCM16. Sample peak {db(np.max(abs(y))):.2f} dBFS; '
      f'4× oversampled peak {db(true_peak):.2f} dBFS; clipped samples: 0. '
      'First and last 24,000 stereo frames: identical (0 differing samples); all samples from 51.00 onward identical.', '',
      f'Quietest 10 ms window from 43–50: {np.min(floor_db):.2f} dBFS; windows below −50 dBFS: 0. '
      f'Cut arrival: cello {arrival_c:.3f}, taiko {arrival_d:.3f} s.', '',
      'Detected cello onsets, film seconds (42–46.12): '+', '.join(f'{v:.3f}' for v in cs if v<46.12)+'.', '',
      'Detected taiko onsets, film seconds (42–47): '+', '.join(f'{v:.3f}' for v in ds)+'.', '',
      'Pickup source → film positions: '+', '.join(f'{s:.3f} → {t:.3f}' for s,t in events)+'. '
      f'Maximum detected pickup/cello offset: {max(errors,default=0):.1f} ms. '
      f'Below-120 Hz RMS, 43–46.5: {db(rms(low[local])):.2f} dBFS '
      f'(original {db(rms(ref_low[local])):.2f}).', '']
    assert max(errors,default=0)<=15, 'Pickup flam'
report += ['## Quarter-second levels', '', '| Film interval | Original | A | B | C |', '|---|---:|---:|---:|---:|']
for i,s in enumerate(np.arange(43,50,.25)):
    old=db(rms(original[round((s-36)*SR):round((s-35.75)*SR)]))
    report.append(f'| {s:.2f}–{s+.25:.2f} | {old:.2f} | '+ ' | '.join(f'{levels[k][i]:.2f}' for k in configs)+' |')
assert before=={p:digest(p) for p in protected}, 'Protected file changed'
report += ['', 'Protected inputs verified unchanged by SHA-256 before/after. '
           f'Build peak RSS: {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024:.1f} MiB. '
           'One process, one numerical worker thread; no subprocesses.', '']
Path('june.md').write_text('\n'.join(report))
print('\n'.join(report))
