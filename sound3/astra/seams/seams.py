#!/usr/bin/env python3
"""Rebuild the sixteen music-only seam edits, sequentially, from supplied WAVs.
Only this directory's requested outputs and notes.md are written. No subprocesses.
"""
import os
for name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[name] = '1'
from pathlib import Path
import hashlib
import resource
import numpy as np
import soundfile as sf
from scipy import signal

ROOT = Path(__file__).resolve().parent
KIT = ROOT.parent / 'kit/music'
SR = 48000
# Window start; outgoing film/source anchor; incoming film/source anchor.
CUES = {
 1: (10, 'Workshop_take_1', 22.15, 23.545, 'Sneaky_Cello_take_1', 22.42, 4.05),
 2: (103, 'Sneaky_Cello_take_2', 113.10, 18.75, 'Dark_Resolve', 113.33, 40),
 3: (195, 'Long_Years_Dawn', 207.10, 30.6, 'Sneaky_Cello_take_1', 207.50, 39.83),
 4: (223, 'Sneaky_Cello_take_2', 231.70, 57.745, 'Odaiko_take_2', 232, 116.01),
 5: (320, 'Clockwork_Vault', 321.5, 116.08, 'Sneaky_Cello_take_2', 331.75, 59.92),
 6: (350, 'Sneaky_Cello_take_2', 362, 90.17, 'Iron_Will', 365.17, 96),
 7: (440, 'Clockwork_Vault', 452.40, 94.4, 'Odaiko_take_2', 452.75, 147.825),
}

def read(path, start=0, end=None):
    with sf.SoundFile(path) as f:
        assert f.samplerate == SR and f.channels == 2
        f.seek(round(start*SR))
        return f.read(-1 if end is None else round((end-start)*SR), dtype='float32')

def digest(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1048576), b''):
            h.update(block)
    return h.hexdigest()

def rms(x):
    return float(np.sqrt(np.mean(np.square(x, dtype=np.float64)))) if len(x) else 0.

def db(x):
    return 20*np.log10(max(float(x), 1e-12))

def ramp(t, a, b):
    return (.5-.5*np.cos(np.pi*np.clip((t-a)/(b-a), 0, 1))).astype('float32')

def envelope(t, points):
    y = np.full(len(t), points[0][1], dtype='float32')
    for (a, va), (b, vb) in zip(points, points[1:]):
        y += (vb-va)*ramp(t, a, b)
    return y

def filt(x, hz, kind='highpass', order=2):
    return signal.sosfilt(signal.butter(order, hz, kind, fs=SR, output='sos'), x, axis=0).astype('float32')

def source(name, positions):
    # Read only the portion needed; interpolation is linked across stereo channels.
    lo = max(0, np.floor(float(np.min(positions))-.01))
    hi = min(sf.info(KIT/f'{name}.wav').duration, float(np.max(positions))+.02)
    x = read(KIT/f'{name}.wav', lo, hi)
    p = (positions-lo)*SR
    return np.column_stack([np.interp(p, np.arange(len(x)), x[:,c], left=0, right=0)
                            for c in range(2)]).astype('float32')

def chroma(x, active=None):
    # Whitened spectral chroma, 46.9 ms hop, with low-frequency drum energy excluded.
    mono = signal.resample_poly(x.mean(axis=1), 1, 4)
    if len(mono)<4096:
        mono=np.pad(mono,(0,4096-len(mono)))
    f, times, z = signal.stft(mono, SR//4, nperseg=4096, noverlap=3533)
    use = (f>=150)&(f<=2200)
    midi = np.round(69+12*np.log2(f[use]/440)).astype(int)%12
    weights=np.ones(len(times)) if active is None else np.interp(times*SR,np.arange(len(active)),active)
    power = np.average(abs(z[use])**2, axis=1, weights=weights+1e-12)**.6
    c = np.bincount(midi, weights=power, minlength=12)
    return c / max(np.linalg.norm(c), 1e-12)

def onsets(x, origin):
    _, t, z = signal.stft(x.mean(axis=1), SR, nperseg=1024, noverlap=784)
    flux = np.maximum(np.diff(abs(z), axis=1), 0).sum(axis=0)
    p, _ = signal.find_peaks(flux, distance=20, prominence=max(flux, default=0)*.18)
    return origin+t[p+1]

def room(x, decay=.35):
    # Sparse, damped early room reflections of the recording, no generated excitation.
    wet = filt(x, 2600, 'lowpass')
    y = np.zeros_like(x)
    for delay in (.019,.037,.061,.083,.107,.137,.173,.211,.257,.307,.367,.431,.503,.587,.677,.773,.887):
        level = .075*np.exp(-4.6*delay/max(decay,.1))
        n = round(delay*SR)
        y[n:] += wet[:-n]*level
    return y

class Edit:
    def __init__(self, s, extra=0):
        self.s = s
        self.w, self.oldname, self.of, self.op, self.newname, self.nf, self.np = CUES[s]
        self.input = read(ROOT/f'in/s{s}_music.wav')
        self.fx = read(ROOT/f'in/s{s}_effects.wav')
        self.extra = extra/SR
        cut = round((self.nf-self.w)*SR)
        self.base = np.concatenate((self.input[:cut], np.zeros((extra,2),dtype='float32'), self.input[cut:]))
        self.t = self.w+np.arange(len(self.base))/SR
        self.nt = self.t-self.extra
        # Gain from a clean, aligned second in each provided window.
        self.gains = []
        for name, film, pos, a in ((self.oldname,self.of,self.op,self.w+2),
                                   (self.newname,self.nf,self.np,self.nf+4)):
            ref = source(name, pos+np.arange(SR)/SR+a-film)
            dst = self.input[round((a-self.w)*SR):round((a-self.w)*SR)+SR]
            self.gains.append(float(np.sum(ref*dst,dtype='float64')/np.sum(ref*ref,dtype='float64')))
        self.old = source(self.oldname, self.op+self.t-self.of)*self.gains[0]
        self.new = np.zeros_like(self.old)
        self.events = []
        self.pitch = 0

    def outgoing(self, takeover, finish, tail=.3, bass=150):
        t = self.t
        blend = ramp(t,*takeover)
        # Preserve the original processing up to the repair, then restore the phrase.
        self.old = self.base*(1-blend[:,None])+self.old*blend[:,None]
        self.old[t>=finish[1]] = 0
        self.old *= (1-ramp(t,*finish))[:,None]
        if tail:
            # Send only the final note to the room, never the following phrase.
            send = self.old*ramp(t,finish[0]-.18,finish[0])[:,None]
            self.old += room(send,tail)
        weight = ramp(t,finish[0]-.35,finish[1])
        self.old = self.old*(1-weight[:,None])+filt(self.old,bass)*weight[:,None]
        self.edit_start = takeover[0]

    def incoming(self, start, gain_points, offset=0, recover=None, bass=130):
        t = self.nt
        shift = np.full(len(t),offset)
        if recover:
            shift *= 1-ramp(t,*recover)
        y = source(self.newname,self.np+t-self.nf+shift)*self.gains[1]
        y *= ramp(t,start,start+.025)[:,None]
        gains = 10**(envelope(t,gain_points)/20)
        y *= gains[:,None]
        # Only one stem owns the bass during the overlap.
        weight = 1-ramp(t,start+.25,start+1.2)
        y = y*(1-weight[:,None])+filt(y,bass)*weight[:,None]
        self.new += y

    def pickup(self, source_hit, target, level=-24, duration=.20):
        q = np.arange(round(duration*SR))/SR
        hit = source(self.newname,source_hit-.025+q)
        hit = filt(hit,180)
        hit *= (ramp(q,0,.008)*(1-ramp(q,duration-.05,duration)))[:,None]
        hit *= 10**(level/20)/max(rms(hit),1e-8)
        i = round((target-.025-self.w)*SR)
        self.new[i:i+len(hit)] += hit
        self.events.append((source_hit,target))

    def finish(self, recover):
        # At this point source timing is already identical; recover mastering too.
        join = ramp(self.nt,*recover)
        self.old *= (1-join[:,None])
        self.new = self.new*(1-join[:,None])+self.base*join[:,None]
        y = self.old+self.new
        y[self.t<self.edit_start] = self.base[self.t<self.edit_start]
        y[self.nt>=recover[1]] = self.base[self.nt>=recover[1]]
        # Smooth stereo-linked gain ceiling, only if the reconstructed phrase needs it.
        cap = np.max(abs(self.input))*10**(.5/20)
        peak = np.max(abs(y))
        self.attenuation = min(1., cap/max(peak,1e-12))
        if self.attenuation < 1:
            region = ramp(self.t,self.edit_start,self.edit_start+.3)*(1-ramp(self.nt,recover[0],recover[1]))
            y *= (1-(1-self.attenuation)*region)[:,None]
            # A soft ceiling catches only isolated residual peaks in a fade boundary.
            excess = np.maximum(np.max(abs(y),axis=1)/cap,1)
            from scipy.ndimage import maximum_filter1d, gaussian_filter1d
            reduction = maximum_filter1d(excess, size=4801)
            reduction = gaussian_filter1d(reduction,480)
            y /= reduction[:,None]
        y[:SR] = self.input[:SR]
        y[-SR:] = self.input[-SR:]
        assert np.max(abs(y)) <= cap+1e-7
        return y.astype('float32')


def build(s, version, extra=0):
    e = Edit(s,extra)
    t = e.t
    a = version=='a'
    if s == 1:
        if a:
            e.outgoing((20.7,21.2),(22.39,22.59),.28)
            e.pickup(4.05,21.85,-29,.205)
            e.incoming(22.335,[(22.335,-9),(22.65,-6),(25.2,0)],.045,(23,25))
        else:
            e.outgoing((20.7,21.2),(22.65,22.84),.35)
            # Later answer: start on the complete original entry note, then regain phase.
            e.incoming(22.85,[(22.85,-7),(23.2,-5),(26,0)],-.47,(23.7,34.7))
        recover=(34.7,35) if not a else (25.2,26.2)
    elif s == 2:
        if a:
            e.outgoing((111.5,112),(113.215,113.28),.2)
            e.incoming(113.30,[(113.30,-10),(113.65,-7),(116.6,0)],.05,(114,116))
        else:
            e.outgoing((111.4,111.8),(113.075,113.18),.32)
            # Dark Resolve's preceding quarter-note is the quiet answer to the loss.
            e.incoming(112.77,[(112.77,-26),(113.1,-16),(113.38,-8),(116,0)],.08,(113.6,116))
        recover=(116.6,118)
    elif s == 3:
        if a:
            # The recording's own final cadence replaces the restless middle at the ceiling.
            ending = source(e.oldname,110+t-203.58)*e.gains[0]*1.35
            blend=ramp(t,203.58,204.35)
            e.old=e.old*(1-blend[:,None])+ending*blend[:,None]
            e.outgoing((203.3,203.58),(207.05,207.47),.45)
            e.incoming(207.20,[(207.20,-25),(207.50,-16),(208,-8),(211,0)])
        else:
            # Let the existing melody breathe, then let its last note ring into the joke.
            e.outgoing((203.58,204.2),(207.11,207.28),.55)
            e.old += 3*room(e.old*ramp(t,206.95,207.10)[:,None],.65)
            e.incoming(207.22,[(207.22,-26),(207.50,-20),(207.74,-10),(208.05,-6),(211.5,0)],-.24,(208.5,213.5))
        recover=(213.5,214.7)
    elif s == 4:
        if a:
            e.outgoing((230.5,230.9),(231.77,231.88),.3)
            e.pickup(116.15,231.515,-30,.205)
            e.incoming(231.97,[(231.97,-18),(232.45,-18),(233,-9),(235.8,0)])
        else:
            e.outgoing((230.5,230.9),(231.77,231.89),.65)
            e.incoming(232.31,[(232.31,-24),(232.55,-16),(232.7,-10),(234.5,-3),(236.4,0)])
        # Whistle's 2–4 kHz band gets additional space without altering the effect.
        notch=signal.sosfilt(signal.butter(2,[1700,4200],'bandstop',fs=SR,output='sos'),e.new,axis=0)
        w=ramp(t,231.85,231.98)*(1-ramp(t,232.5,232.85))
        e.new=e.new*(1-w[:,None])+notch*w[:,None]
        recover=(236.4,238)
    elif s == 5:
        # The actual vault outro already contains a final note and a long recorded decay.
        e.old=filt(e.old,1800,'lowpass')
        e.outgoing((326,327),(332.3+e.extra,333.1+e.extra),.25,180)
        if a:
            e.incoming(331.475,[(331.475,-22),(331.75,-13),(332.25,-9),(335.5,0)])
        else:
            e.pickup(59.92,330.44+e.extra,-34,.20)
            e.incoming(331.22,[(331.22,-25),(331.75,-12),(332.7,-6),(336,0)])
        # Chroma screening favors a semitone up on the released vault note.
        # Resample only its recorded decay, after the attack, then remove it entirely.
        pivot=330.65+e.extra
        positions=(pivot-e.w)+(e.t-pivot)*2**(1/12)
        shifted=np.column_stack([np.interp(positions*SR,np.arange(len(e.old)),e.old[:,c],left=0,right=0) for c in range(2)]).astype('float32')
        blend=ramp(e.t,pivot,pivot+.3)
        e.old=e.old*(1-blend[:,None])+shifted*blend[:,None]
        e.pitch=1
        recover=(336.2,338)
    elif s == 6:
        e.outgoing((359.5,360),(361.75,361.91),.55)
        if a:
            e.incoming(365.13,[(365.13,-23),(366,-16),(367.7,-7),(368.67,0)],.07,(369.3,372))
        else:
            # An almost inaudible prelap develops out of the wind, then reveals the titan.
            e.incoming(364.22,[(364.22,-34),(365.17,-22),(367,-12),(368.67,0)],.07,(369.3,372))
        recover=(372,373)
    else:
        if a:
            e.outgoing((450.4,450.8),(452.78,452.96),.28)
            bass=ramp(t,450.8,451.5)
            e.old=e.old*(1-bass[:,None])+filt(e.old,220)*bass[:,None]
            e.incoming(452.70,[(452.70,-10),(453.25,-7),(456.75,-2),(459.5,0)],.09,(454.5,458))
        else:
            e.outgoing((450.3,450.7),(452.04,452.23),.5)
            # One isolated low stroke anticipates the procession; no competing drum grid.
            e.pickup(147.915,451.75,-29,.22)
            e.incoming(452.22,[(452.22,-28),(452.75,-13),(453.75,-8),(456.75,-3),(459.5,0)],.09,(454.5,458))
        # Keep the gavel singular: remove the late music stroke's attack under its decay.
        e.new *= (1-.65*ramp(t,460.73,460.78)*(1-ramp(t,460.96,461.17)))[:,None]
        recover=(462,464)
    return e,e.finish(recover)

DESCRIPTIONS = {
1: ('The workshop finishes its small flourish while a quiet cello pickup answers on its pulse. The dojo entry is softened and grows to the old level by 25.2 seconds.',
    'The workshop gets a longer last gesture and a short room tail. The cello answers later at 22.85 seconds and eases back to its original timing.', 'a'),
2: ('The cello completes its last gesture into the graph scene. Dark Resolve enters underneath its release and gains weight over the first few steps.',
    'A quiet preceding beat of Dark Resolve anticipates the graph while the cello releases. The new pulse becomes clear at the picture change and grows with the climb.', 'b'),
3: ('At the ceiling glance, the warm cue moves into its own recorded closing cadence. The food montage arrives with restrained cello notes as that cadence disappears.',
    'The existing warm melody continues to its last gesture and leaves a short room tail. A quiet pickup leads to a slightly delayed comic answer that grows into the food montage.', 'a'),
4: ('One quiet drum pickup follows the cello pulse before the whistle. The race starts low with space in the whistle band, then the drums open up.',
    'The last cello note rings into the whistle without a drum pickup. The drums wait until 232.31 seconds and gather speed in level as the race begins.', 'b'),
5: ('The vault recording continues through its own final note and natural decay. A soft cello pickup introduces October, including the later October in the long version.',
    'One very quiet cello note answers the final vault attack before October. Its level turns upward at the card, with the same gesture delayed by exactly 64000 frames in the long version.', 'a'),
6: ('The cello finishes and leaves the wind alone before the Titan. Iron Will begins quietly and grows into the furnace ignition at 368.67 seconds.',
    'A very quiet Iron Will prelap emerges from the last part of the wind. The Titan gains weight gradually until the furnace hit rather than arriving at full level.', 'b'),
7: ('The vault phrase carries into the first player entrance and hands over to aligned drums. The procession grows in weight, with the late drum attack lowered to leave the gavel clear.',
    'One quiet drum stroke answers the maze pulse before the vault note releases. The players enter over a restrained drum build, with room left for the gavel.', 'a'),
}

def measure(e,y,path):
    sf.write(path,y,SR,subtype='FLOAT')
    z=read(path)
    info=sf.info(path)
    assert info.frames==len(e.input)+round(e.extra*SR) and info.subtype=='FLOAT'
    assert np.array_equal(z[:SR].view('uint32'),e.input[:SR].view('uint32'))
    assert np.array_equal(z[-SR:].view('uint32'),e.input[-SR:].view('uint32'))
    assert np.all(np.isfinite(z))
    assert np.max(abs(z))<=np.max(abs(e.input))*10**(.5/20)+1e-7
    center=e.nf+e.extra
    mask=(e.t>=center-1)&(e.t<center+1)
    low=db(rms(filt(z,120,'lowpass')[mask]))
    oldlow=db(rms(filt(e.base,120,'lowpass')[mask]))
    section=z[round((center-e.w-1)*SR):round((center-e.w+1)*SR)]
    blocks=section.reshape(-1,480,2)
    floor=20*np.log10(np.maximum(np.sqrt(np.mean(blocks**2,axis=(1,2))),1e-12))
    pre=db(rms(z[round((center-e.w-.25)*SR):round((center-e.w)*SR)]))
    post=db(rms(z[round((center-e.w)*SR):round((center-e.w+.25)*SR)]))
    # Restrict harmonic comparison to simultaneous audible stems, and count
    # cross-stem attacks only when neither is masked by a >10 dB level difference.
    left=e.old[mask]; right=e.new[mask]
    hop=2400
    active=[]
    for i in range(0,len(left)-hop+1,hop):
        la=db(rms(left[i:i+hop])); lb=db(rms(right[i:i+hop]))
        if min(la,lb)>-45 and abs(la-lb)<15:
            active.extend(range(i,i+hop))
    if len(active)>=7200:
        weight=np.zeros(len(left)); weight[active]=1
        ca=chroma(left,weight); cb=chroma(right,weight)
        similarity=float(ca@cb)
        shifts=[float(np.roll(ca,k)@cb) for k in range(-2,3)]
        chroma_text=f'{similarity:.2f}'
    else:
        similarity=0.; shifts=[]; chroma_text='no sustained overlap'
    onset_a=onsets(left,center-1); onset_b=onsets(right,center-1)
    pairs=[]
    for x in onset_a:
        for b in onset_b:
            if .025<abs(x-b)<.100:
                ia=round((x-e.w)*SR); ib=round((b-e.w)*SR)
                la=db(rms(e.old[ia:ia+2400])); lb=db(rms(e.new[ib:ib+2400]))
                if min(la,lb)>-36 and abs(la-lb)<10:
                    pairs.append((x,b,la,lb))
    flams=len(pairs)
    assert flams==0, 'Competing audible attacks'
    if e.s!=6:
        assert post-pre<6, 'Abrupt level increase at arrival'
    if pairs:
        print('AUDIBLE ONSET PAIRS',path.name,pairs,flush=True)
    # Music can pause after the released cello in s6; no other seam may contain
    # an all-zero 10 ms block at its handoff.
    if e.s!=6:
        assert min(floor)>-100, 'Unfilled handoff'
    assert low<=max(oldlow+1.5,-28), 'Excess low bass during overlap'

    print(f'{path.name}: frames={len(z)} peak={db(np.max(abs(z))):.2f} dBFS; '
          f'floor10ms={min(floor):.1f}; arrival_delta={post-pre:+.1f} dB; '
          f'low120={low:.1f}/{oldlow:.1f}; chroma={similarity:.3f}; '
          f'shift_candidates={np.round(shifts,3).tolist()}; audible_onset_pairs25-100ms={flams}; '
          f'gain_ceiling={db(e.attenuation):.2f} dB',flush=True)
    return f'| {path.stem} | {len(z)} | {db(np.max(abs(z))):.2f} | {min(floor):.1f} | {post-pre:+.1f} | {low:.1f} / {oldlow:.1f} | {chroma_text} | {flams} |'


def main():
    protected=[*sorted((ROOT/'in').glob('*.wav')),*sorted(KIT.glob('*.wav'))]
    before={p:digest(p) for p in protected}
    rows=[]
    for s in CUES:
        for version in ('a','b'):
            for extra in ((0,64000) if s==5 else (0,)):
                e,y=build(s,version,extra)
                suffix='_long' if extra else ''
                rows.append(measure(e,y,ROOT/f's{s}_{version}{suffix}.wav'))
                del e,y
    assert all(digest(p)==h for p,h in before.items())
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024
    assert rss<2048
    notes=['# Seven music transitions','',
           'Rebuild with `python3 seams/seams.py`. All outputs are 48 kHz stereo float WAV, music only.','']
    for s,(a,b,choice) in DESCRIPTIONS.items():
        notes += [f'## s{s}', '', f'A: {a}', '', f'B: {b}', '',f'Choose **{choice.upper()}**.','']
    notes += ['## Measured checks','',
      'Every file passed the stated audible-attack, bass and gap checks, plus exact first/last 48000-frame float-bit comparisons, length, format, finite-sample and input-peak +0.5 dB assertions. The two long edits have exactly 64000 additional frames; their final second matches the original final second. Input and source SHA-256 hashes were unchanged. No effects were mixed into these files.','',
      'The large downward level change in s4 B deliberately opens space for the whistle; the upward reading in s6 A compares the wind pause with a quiet fade-in. The floor is the quietest 10 ms block within one second of the incoming cue; the arrival difference compares adjacent 250 ms RMS blocks. Low bass is RMS below 120 Hz across that two-second interval, output / input. Chroma is cosine similarity across the overlapping stems, excluding frequencies below 150 Hz and blocks with a stem below -45 dBFS or more than 15 dB apart; it is a screening measure rather than a perceptual-consonance verdict. Onset pairs count cross-stem attacks 25–100 ms apart only when both exceed -36 dBFS and are within 10 dB of each other. These thresholds exclude masked room reflections and very quiet pickups. Only s5 uses pitch adjustment: its released vault note is raised one semitone during the handoff, following chroma screening; the incoming cello remains unshifted.','',
      '| File | Frames | Peak dBFS | Floor dBFS | Arrival dB | Bass out / in dBFS | Chroma | Onset pairs |',
      '|---|---:|---:|---:|---:|---:|---:|---:|',*rows,'',
      f'Peak process RSS: {rss:.1f} MiB; one process and one numerical worker thread. The s6 wind pause is intentional after a released cello note. Choices above are editorial judgments based on the picture brief and signal measurements; this environment has no audible monitoring, so these are not claimed as headphone-auditioned approvals.','']
    (ROOT/'notes.md').write_text('\n'.join(notes))
    print(f'Validated 16 outputs; peak RSS {rss:.1f} MiB.',flush=True)

if __name__=='__main__':
    main()
