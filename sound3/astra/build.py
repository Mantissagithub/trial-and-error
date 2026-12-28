#!/usr/bin/env python3
"""Local, deterministic soundtrack edit. Run: python3 build.py."""
import os
for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[key] = '1'
import csv
import json
from pathlib import Path
import resource
import subprocess
import time
import numpy as np
import soundfile as sf
from scipy import signal

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
SR, N = 48000, 26020000
DURATION = N / SR
# Piece, picture in/out, proposed source in, gain dB, fade in/out, intention.
CUES = [
 ('Clockwork_Vault',0,4.35,0,-13,1.2,.6,'A small machine wakes in a large room'),
 ('Workshop_take_1',6.5,22.15,8,-1,.025,.45,'Curiosity; establish the theme that returns with the laugh'),
 ('Sneaky_Cello_take_1',22.42,45.5,4,-2,.025,.7,'Self-teaching is a comedy of very serious mistakes'),
 ('Odaiko_take_1',45.92,64.75,12,-2,.025,.5,'Give each master weight; stop before the desk crash'),
 ('Workshop_take_2',68.42,101.17,12,0,.025,1.3,'Building becomes confident and busy'),
 ('Sneaky_Cello_take_2',102.33,113.1,8,-4,.025,.5,'A small intruder enters the chess world'),
 ('Dark_Resolve',113.33,142.5,40,0,.6,1.1,'Persistence grows into a confrontation; withdraw for the old man'),
 ('Workshop_take_1',150,174.5,30,-3,1,.8,'Recover from the loss and discover the useful wrong answer'),
 ('Long_Years_Dawn',176.5,207.1,0,-4,2,2.5,'A first glimpse of the warmth that will belong to the failed page'),
 ('Sneaky_Cello_take_1',207.5,217.0,40,-3,.025,.15,'Food becomes an absurd little march; report ends it'),
 ('Sneaky_Cello_take_2',222,231.7,48,-4,.025,.5,'Sleepy preparation before the whistle'),
 ('Odaiko_take_2',232,267.5,116,0,.025,3.8,'An accelerating-feeling race, then all the energy drains away'),
 ('Long_Years_Dawn',278,284.4,101,-10,1.5,1.6,'Disbelief before the key: a private reward'),
 ('Clockwork_Vault',288.67,316.8,68,-2,1,2.5,'Mechanical riddles open into golden scale'),
 ('The_Vaults_Last_Note_2',317.42,328.4,99,-6,1.2,2.5,'The huge vault reduces to the gift of one lantern'),
 ('Sneaky_Cello_take_2',328.75,359,60,-2,.025,2,'Playful October paper snakes and bears'),
 ('Iron_Will',362.17,380.4,96,0,.6,.5,'Overstate the titan so that zero percent punctures it'),
 ('Sneaky_Cello_take_1',382.17,389.5,56,-5,.025,.8,'Mailbox confusion and the banana are affectionate comedy'),
 ('The_Vaults_Last_Note_2',393.33,416.9,96,-7,3,3,'Filtered harmonic tail: suspend the pulse for the dreamer'),
 ('Long_Years_Dawn',422,430.7,104,-6,1.4,2,'A quiet completion, extinguished with the candle'),
 ('Clockwork_Vault',435,449.4,80,-1,.7,.8,'The maze is the workshop expanded to impossible scale'),
 ('Odaiko_take_2',449.75,475.25,148,1,.025,1.4,'The court is the physical peak, ending before the star'),
 ('Long_Years_Dawn',481.83,524.25,54.33,0,2.3,5,'Reward the failed page; source crest arrives with the wall at 503.5'),
 ('Workshop_take_1',534.42,541.75,8,-2,.025,1,'The opening curiosity returns: error means another beginning'),
]

def run(args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stderr

def ff(args):
    return run(['ffmpeg','-hide_banner','-nostdin','-y','-threads','1','-filter_threads','1']+args)

def measure(path):
    log = ff(['-i',str(path),'-af','loudnorm=I=-14:TP=-1.4:LRA=20:print_format=json','-f','null','-'])
    return json.loads(log[log.rfind('{'):log.rfind('}')+1])

def db(x):
    return 20*np.log10(max(float(x),1e-12))

def frame(t):
    return round(t*24)*2000

def fade(t, start, end, fi, fo):
    a=np.clip((t-start)/fi,0,1)
    b=np.clip((end-t)/fo,0,1)
    return (np.sin(a*np.pi/2)**2 * np.sin(b*np.pi/2)**2).astype('float32')

def source_entry(name, pos):
    # Short-time energy rise, searched near intended source beat. No BPM assumption.
    if pos == 0:
        return 0.0
    with sf.SoundFile(ROOT/'kit/music'/f'{name}.wav') as f:
        lo=max(0,pos-.24); f.seek(round(lo*SR)); x=f.read(round(.5*SR),dtype='float32')
    e=np.mean(x[:len(x)//240*240].reshape(-1,240,2)**2,axis=(1,2))
    k=int(np.argmax(np.diff(e)))+1
    return lo+k*.005

def k_weight(x):
    x=signal.lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],
                     [1,-1.69065929318241,.73248077421585],x,axis=0)
    return signal.lfilter([1,-2,1],[1,-1.99004745483398,.99007225036621],x,axis=0)

def local_lufs(x):
    y=k_weight(x)
    energy=np.sum(y*y,axis=1)
    starts=range(0,len(x)-19200+1,4800)
    v=np.array([np.mean(energy[i:i+19200]) for i in starts])
    if not len(v): return -120.
    l=-.691+10*np.log10(v+1e-30)
    gate=v[l>-70]
    if not len(gate): return -120.
    relative=-.691+10*np.log10(gate.mean())-10
    gate=v[(l>-70)&(l>relative)]
    return float(-.691+10*np.log10(gate.mean()))

# Round 2: all sound effects below are procedural, with no effects-file input.
import re
import hashlib
from scipy.ndimage import maximum_filter1d, uniform_filter1d
REVISION = 1  # Final revision adjusts the three documented review targets.
QA=Path('checks2')
# Room: decay, first reflection, high-frequency damping, ambience RMS dBFS.
ROOMS={
 'night':(.32,.012,1800,-39), 'morning':(.25,.009,2600,-39),
 'dojo':(.95,.027,3200,-38), 'bench':(.19,.006,3800,-39),
 'chess':(1.8,.055,2200,-39), 'space':(.05,.008,1000,-41),
 'letter':(.45,.019,1600,-40), 'vault':(3.2,.085,2400,-37),
 'titan':(2.3,.063,1300,-37), 'abyss':(2.7,.11,1900,-40),
 'gpu':(.65,.013,5000,-36), 'court':(1.3,.036,3300,-37),
 'sunrise':(.28,.011,2700,-39)}
SCENES=[(0,'night'),(6.5,'morning'),(22.42,'dojo'),(64.875,'bench'),
 (101.17,'night'),(105.33,'chess'),(144.42,'space'),(150,'bench'),
 (176.5,'night'),(207.5,'bench'),(271,'letter'),(288.67,'vault'),
 (328.75,'bench'),(362.17,'titan'),(368.83,'bench'),(393.33,'abyss'),
 (413.5,'bench'),(422,'abyss'),(430.7,'night'),(435,'gpu'),(449.75,'court'),
 (475.38,'morning'),(487.5,'sunrise'),(517,'morning')]
BIG=[(4.58,'opening','wood',.65),(64.88,'desk','robot',.52),
 (135.33,'blade','blade',.58),(217.04,'report','paper',.57),
 (284.75,'key','iron',.55),(303.42,'vault door','iron',.61),
 (365.67,'furnace','fire',.7),(457.75,'gavel','rubber',.7),
 (463.58,'smash','stone',.8),(540.42,'last title','wood',.72)]
LOG=[]
IR={}

def rms(x): return float(np.sqrt(np.mean(x*x,dtype=np.float64)))
def rng_for(t, salt=0): return np.random.default_rng(round(t*48000)+1027+salt)
def filt(x,lo,hi):
    return signal.sosfilt(signal.butter(2,[lo,hi],btype='bandpass',fs=SR,output='sos'),x,axis=0).astype('float32')
def edge(x,attack=.002,release=.02):
    n=min(round(attack*SR),len(x)//2); m=min(round(release*SR),len(x)//2)
    if n: x[:n]*=np.sin(np.linspace(0,np.pi/2,n,dtype='float32'))**2
    if m: x[-m:]*=np.sin(np.linspace(np.pi/2,0,m,dtype='float32'))**2
    return x

def root(t):
    c=next((c for c in CUES if c[1]<=t<c[2]),None)
    return 146.832 if c and any(s in c[0] for s in ('Workshop','Odaiko','Sneaky')) else 184.997

def material(kind,dur,t):
    r=rng_for(t); n=round(dur*SR); q=np.arange(n,dtype='float32')/SR
    noise=r.standard_normal(n,dtype=np.float32)
    x=np.zeros(n,dtype='float32'); f=root(t)
    if kind in ('paper','pen','cloth','breath','fire','whoosh','sticker'):
        limits={'paper':(900,10500),'pen':(1600,7500),'cloth':(280,2800),
                'breath':(180,1800),'fire':(45,1400),'whoosh':(100,6200),'sticker':(650,8500)}
        x=filt(noise,*limits[kind])
        if kind in ('paper','pen','sticker'):
            grains=np.zeros(n,dtype='float32')
            for p in r.integers(0,max(1,n-1400),max(4,int(dur*65))):
                size=min(n-p,int(r.integers(80,1400)))
                grains[p:p+size]+=r.uniform(.2,1)*np.hanning(size).astype('float32')
            x*=grains
        elif kind=='fire': x*=.6+.3*np.sin(2*np.pi*11.3*q+.5*np.sin(2*np.pi*.71*q))
        else: x*=np.maximum(0,np.sin(np.pi*np.linspace(0,1,n,dtype='float32')))**1.5
    elif kind=='voice':
        # One recognisable motor timbre, continuously bent by emotion, never a note sequence.
        curve=f*3*(1+.14*np.sin(np.pi*q/dur)+.035*np.sin(2*np.pi*7*q))
        phase=2*np.pi*np.cumsum(curve)/SR
        x=(np.sin(phase+.6*np.sin(phase*.503))+.28*np.sin(phase*2.011)+.13*np.sin(phase*3.007))
        x=x.astype('float32')*(.65+.35*np.sin(2*np.pi*23*q))
        x+=.4*filt(noise,450,3000)
        x*=np.maximum(0,np.sin(np.pi*np.linspace(0,1,n,dtype='float32')))**1.4
    else:
        settings={'wood':(1.4,[1,2.37,4.16],.09), 'robot':(4,[1,2.71,4.09,6.13],.065),
          'iron':(.9,[1,1.503,2.019,2.76,4.11],.65),'stone':(.8,[1,1.73,2.81],.08),
          'rubber':(.65,[1,2.04,3.18],.055),'blade':(6,[1,1.501,2.03,3.17],.22),
          'keycap':(5,[1,2.12,3.7],.018)}
        factor,partials,decay=settings[kind]
        for j,p in enumerate(partials):
            freq=f*factor*p*r.uniform(.991,1.009)
            x+=np.sin(2*np.pi*freq*q+r.uniform(-.1,.1))*np.exp(-q/(decay/(1+j*.3)))/(j+1)
        x+=.7*filt(noise,200,7000)*np.exp(-q/.008)
        if kind in ('wood','stone','rubber'): x=filt(x,35,2800)
    x=edge(x.astype('float32'),.001,.025)
    return x/max(np.max(abs(x)),1e-8)

def room_at(t): return next(name for start,name in reversed(SCENES) if start<=max(0,t))

def room_ir(name):
    if name in IR: return IR[name]
    decay,early,damp,_=ROOMS[name]; r=rng_for(decay,round(damp))
    n=round((decay+early)*SR); t=np.arange(n,dtype='float32')/SR
    impulse=np.zeros((n,2),dtype='float32')
    for ch in range(2):
        for ratio,amp in [(1,.5),(1.61,.32),(2.39,.22),(3.73,.12)]:
            i=round((early*ratio+ch*.0017)*SR)
            if i<n: impulse[i,ch]=amp
        noise=r.standard_normal(n,dtype=np.float32)
        tail=filt(noise,90,damp)*np.exp(-6.9*t/decay)
        tail[:round(early*SR)]=0
        tail*=.22/max(np.linalg.norm(tail),1e-8)
        impulse[:,ch]+=tail
    IR[name]=impulse
    return impulse

def add(stem,t,kind,amp=.1,dur=.25,pan=0,move=0,far=0,label=None):
    x=material(kind,dur,t)
    if move:
        # Moving source loses pitch as it approaches/passes; interpolation preserves duration.
        u=np.linspace(0,1,len(x)); idx=(u+.055*np.sin(np.pi*u))* (len(x)-1)
        x=np.interp(idx,np.arange(len(x)),x).astype('float32')
        x*= (.45+.55*np.sin(np.pi*u)).astype('float32')
    if far: x=filt(x,280,3500)
    angle=(np.clip(pan+move*np.linspace(-1,1,len(x)),-.9,.9)+1)*np.pi/4
    dry=np.column_stack([x*np.cos(angle),x*np.sin(angle)]).astype('float32')
    ir=room_ir(room_at(t)); wet=np.column_stack([signal.fftconvolve(x,ir[:,ch]) for ch in range(2)]).astype('float32')
    wet*= .14+far*.5
    wet[:len(dry)]+=dry*(1-far*.5)
    wet*=amp
    s=round(t*SR); a=max(0,s); b=min(N,s+len(wet))
    if b>a: stem[a:b]+=wet[a-s:b-s]
    LOG.append(dict(time=t,kind=kind,amp=amp,duration=dur,pan=pan,move=move,far=far,room=room_at(t),label=label or kind))

def ambience(stem):
    for i,(a,name) in enumerate(SCENES):
        b=SCENES[i+1][0] if i+1<len(SCENES) else DURATION
        n=round((b-a+.12)*SR); t=np.arange(n,dtype='float32')/SR
        r=rng_for(a,99); mono=r.standard_normal(n,dtype='float32')
        # Evolving pressure, ventilation and gusts, not unmodulated white noise.
        low=filt(mono,70,520); high=filt(mono,650,3000)
        motion=.65+.2*np.sin(2*np.pi*.071*t+i)+.14*np.sin(2*np.pi*.173*t+2*i)
        x=low*motion+high*(.1+.12*np.sin(2*np.pi*.113*t)**2)
        if name in ('night','bench','gpu','letter'):
            phase=2*np.pi*(93*t+.8*np.sin(2*np.pi*.09*t))
            x+=.08*(np.sin(phase)+.23*np.sin(phase*2.013))*(.7+.3*np.sin(2*np.pi*17*t)**2)
        if name=='night':
            # Individual rain grains on the window.
            for p in r.integers(0,n-400,int((b-a)*16)):
                x[p:p+400]+=.06*r.standard_normal(400)*np.exp(-np.arange(400)/75)
        x*=10**(ROOMS[name][3]/20)/max(rms(x),1e-8)
        # Correlated centre retains the air in mono; quiet independent side detail.
        side=filt(r.standard_normal(n,dtype='float32'),250,2200)
        side*=rms(x)*.18/max(rms(side),1e-8)
        y=np.column_stack([x+side,x-side]).astype('float32')
        env=np.minimum(np.clip(t/.12,0,1),np.clip((b-a+.12-t)/.12,0,1))
        y*=env[:,None]; s=round(a*SR); stem[s:min(N,s+n)]+=y[:min(n,N-s)]

def design(stem):
    ambience(stem)
    # Selected visible action families, not every annotation and not every cut.
    ranges=[(8,9.6,'paper',.10,.18),(17.67,19.1,'keycap',.045,.12),
      (24,45.5,'wood',.065,.48),(48,59,'cloth',.075,.7),
      (69,75,'robot',.07,.4),(80.6,83.2,'keycap',.05,.16),
      (92.7,97,'robot',.055,.24),(102.4,104.8,'robot',.07,.22),
      (106,142.5,'wood',.09,.65),(154.6,162,'wood',.07,.5),
      (176.5,179,'keycap',.045,.3),(191.9,193.2,'robot',.07,.18),
      (207.5,216,'paper',.08,.6),(222.4,225,'pen',.10,.22),
      (233,243,'robot',.07,.32),(245.2,252.4,'paper',.10,.3),
      (254.3,260,'keycap',.07,.35),(274,277,'robot',.075,.35),
      (291.4,303,'paper',.10,.7),(308,314,'robot',.08,.6),
      (332.4,334,'paper',.08,.4),(342,355,'paper',.07,.55),
      (376.4,379,'keycap',.06,.32),(382.2,386.8,'paper',.08,.4),
      (401.2,402.4,'pen',.11,.24),(409.6,412,'paper',.08,.38),
      (415,419.8,'wood',.10,.4),(425.5,427.9,'pen',.075,.25),
      (438.5,442.7,'robot',.09,.4),(458.7,462.3,'cloth',.12,.35),
      (492,494.5,'keycap',.07,.2),(513.5,515,'paper',.10,.4),
      (537.9,539.7,'keycap',.09,.18)]
    text=Path('kit/actions.md').read_text(); raw=text.split('## actions\n')[1].split('## picture')[0]
    actions=[(float(t),int(size),side,body) for t,size,side,body in re.findall(r'(\d+\.\d+)\((\d)([+-]?)([a-z])\)',raw)]
    for a,b,kind,amp,spacing in ranges:
        last=-100
        for t,size,side,body in actions:
            if a<=t<b and t-last>=spacing and not any(abs(t-h[0])<.65 for h in BIG):
                p={'-':-.55,'+':.55,'':0}[side]
                add(stem,t,kind,amp*(.7+size*.09),.16 if kind in ('robot','keycap','wood') else .3,p,far=.25 if kind=='robot' and a==92.7 else 0)
                last=t
    # Close-up narrative gestures and camera movements, hand spotted from all 46 sheets.
    gestures=[(2.12,'voice',.09,.45,0),(5.25,'whoosh',.16,.4,0),(5.91,'paper',.15,1,-.5),
      (7.68,'cloth',.12,.3,0),(10.58,'voice',.065,.36,.3),(31.39,'voice',.075,.42,-.2),
      (49.89,'wood',.16,.2,-.3),(50.39,'wood',.13,.2,-.3),(55.89,'whoosh',.15,.7,.2),
      (63.84,'voice',.11,.35,.2),(65.92,'voice',.06,.6,.2),(68,'robot',.12,.3,0),
      (98.17,'fire',.17,1.5,0),(101.17,'voice',.05,1.3,0),(117.67,'voice',.095,.6,-.3),
      (125.67,'stone',.22,.7,0),(132.59,'paper',.13,.8,.5),(142.5,'cloth',.08,.5,.3),
      (147.75,'wood',.2,.24,0),(164,'voice',.1,.55,.2),(180,'voice',.065,.5,.3),
      (187.46,'voice',.08,.8,.3),(196.5,'breath',.045,.8,0),(203.96,'cloth',.09,.65,-.3),
      (227.16,'rubber',.19,.2,.4),(229.16,'rubber',.18,.2,.4),(230.62,'rubber',.23,.2,.4),
      (232,'whoosh',.16,.35,-.4),(263.67,'robot',.18,.4,0),(267,'cloth',.10,.6,.3),
      (272.3,'paper',.12,.9,-.2),(278,'paper',.1,.7,0),(287.38,'whoosh',.23,1.3,0),
      (296.4,'robot',.12,.3,.2),(317.42,'cloth',.10,.6,0),(318.33,'iron',.12,.6,.2),
      (327.62,'iron',.10,.4,0),(355.42,'cloth',.12,.3,-.1),(367.17,'iron',.12,.65,.4),
      (368.4,'robot',.13,.25,.4),(369.4,'iron',.14,.35,0),(372.25,'iron',.27,1,0),
      (380.58,'voice',.11,.65,.3),(387.79,'rubber',.22,.3,.35),(388.4,'voice',.055,.95,.35),
      (396.42,'paper',.08,1.2,-.5),(399.17,'paper',.08,.45,.5),(412.04,'voice',.07,.4,0),
      (419,'paper',.15,1,.3),(429.88,'breath',.11,.5,-.3),(435,'whoosh',.21,2,0),
      (448.33,'whoosh',.13,1,0),(473.58,'cloth',.14,1,0),(479.17,'sticker',.07,.65,0),
      (481.83,'sticker',.11,.5,0),(483.5,'cloth',.10,.5,0),(487.5,'cloth',.08,.9,-.3),
      (489.5,'whoosh',.15,1.8,0),(498.5,'voice',.17,1,0),(500,'wood',.13,.25,-.3),
      (501,'wood',.13,.25,.3),(503.5,'breath',.10,1.3,0),(521.5,'breath',.08,.9,0),
      (524.54,'keycap',.30,.16,0),(531.5,'robot',.08,.16,0),(534.42,'voice',.11,.65,.3),
      (535.2,'breath',.10,.5,-.2),(535.9,'voice',.09,.5,.2),(537.92,'keycap',.12,.12,-.1),
      (540.17,'rubber',.2,.22,.3),(540.75,'sticker',.12,.2,.2),(541.83,'keycap',.09,.065,0)]
    for t,k,a,d,p in gestures:
        if REVISION and t==524.54: t=frame(t)/SR
        add(stem,t,k,a,d,p,move=.7 if k=='whoosh' else 0)
    # Ten large moments: differentiated exciters, bodies, subs, debris and room response.
    for t,label,kind,amp in BIG:
        t=frame(t)/SR
        add(stem,t-.34,'whoosh',amp*.18,.27,move=.35,label=label+' intake')
        add(stem,t,kind,amp*(1.05 if REVISION and label in ('gavel','smash') else .6),.65 if kind!='fire' else 2.4,label=label+' contact')
        add(stem,t+.012,'wood' if kind in ('paper','robot','rubber') else 'stone',amp*.32,.38,label=label+' body')
        # Short damped pressure pulse, with noisy excitation and harmonic saturation.
        q=np.arange(round(.65*SR),dtype='float32')/SR; r=rng_for(t,777)
        f=root(t)/4 if kind not in ('robot','paper') else root(t)/2
        sub=np.tanh(1.4*np.sin(2*np.pi*f*q)*np.exp(-q/.12)+.08*r.standard_normal(len(q))*np.exp(-q/.025))
        sub=edge(sub.astype('float32'))*amp*.19
        s=frame(t)+480; stem[s:s+len(sub)]+=sub[:,None]
        for j in range(4):
            add(stem,t+.09+j*.081,'paper' if kind=='paper' else ('robot' if kind in ('iron','robot') else 'stone'),amp*.065/(1+j*.3),.13,(-1)**j*.65,label=label+' debris')
    return len(actions)

def music_render(music):
    for name,start,end,pos,gain,fi,fo,why in CUES:
        actual=source_entry(name,pos) if fi<.1 else pos
        with sf.SoundFile(f'kit/music/{name}.wav') as f:
            f.seek(round(actual*SR)); x=f.read(round((end-start)*SR),dtype='float32')
        if start==393.33:
            from scipy.ndimage import median_filter
            for ch in range(2):
                _,_,z=signal.stft(x[:,ch],SR,nperseg=2048,noverlap=1536)
                h=median_filter(abs(z),size=(1,31)); p=median_filter(abs(z),size=(31,1))
                _,y=signal.istft(z*h*h/(h*h+p*p+1e-12),SR,nperseg=2048,noverlap=1536)
                x[:,ch]=y[:len(x)]
        t=np.arange(len(x))/SR+start
        x*=fade(t,start,end,fi,fo)[:,None]*10**(gain/20)
        s=round(start*SR); music[s:s+len(x)]+=x
    # Deliberate brief held breaths at major actions, not continuous sidechain pumping.
    for t,_,_,_ in BIG:
        s=frame(t); a=s-round(.09*SR); b=s
        music[a:b]*=np.linspace(1,.25,b-a,dtype='float32')[:,None]
        music[b:b+round(.15*SR)]*=np.linspace(.25,1,round(.15*SR),dtype='float32')[:,None]

def mastering(music,effects,gain):
    attenuation=0; total=0
    with sf.SoundFile('mix.wav','w',samplerate=SR,channels=2,subtype='PCM_16') as out, \
         sf.SoundFile('effects.wav','w',samplerate=SR,channels=2,subtype='PCM_16') as fxout, \
         sf.SoundFile('music.wav','w',samplerate=SR,channels=2,subtype='PCM_16') as mout:
        for a in range(0,N,SR*5):
            b=min(N,a+SR*5); lo=max(0,a-2048); hi=min(N,b+2048)
            m=np.array(music[lo:hi])*gain; e=np.array(effects[lo:hi])*gain
            x=m+e; peaks=np.max(abs(x),axis=1)
            hold=maximum_filter1d(peaks,size=1441,mode='nearest')
            env=uniform_filter1d(np.minimum(1,.76/np.maximum(hold,1e-8)),size=481,mode='nearest')
            t=np.arange(lo,hi)/SR
            env*=np.clip(t/.02,0,1)*np.clip((541.90-t)/.025,0,1)
            sl=slice(a-lo,b-lo); env=env[sl,None]
            m=m[sl]*env; e=e[sl]*env
            assert max(np.max(abs(m)),np.max(abs(e)))<.999
            out.write(m+e); mout.write(m); fxout.write(e)
            attenuation+=np.sum(env[:,0]<.99); total+=len(env)
    return float(attenuation/total)

def audit():
    rows=[]; quiet=[]; mono=[]; maxstep=0; recombine=0
    with sf.SoundFile('mix.wav') as f, sf.SoundFile('effects.wav') as e, sf.SoundFile('music.wav') as m:
        for start in range(0,543,10):
            x=f.read(10*SR,dtype='float32'); fx=e.read(len(x),dtype='float32'); mu=m.read(len(x),dtype='float32')
            if not len(x): break
            loss=db(rms(x.mean(axis=1))/max(rms(x),1e-10)); mono.append(loss)
            rows.append([start,local_lufs(x),local_lufs(fx),local_lufs(mu),loss,db(np.max(abs(x)))])
            recombine=max(recombine,float(np.max(abs(x-fx-mu))))
            maxstep=max(maxstep,float(np.max(abs(np.diff(x,axis=0)))))
            for j in range(0,len(x)-SR+1,SR): quiet.append([start+j/SR,db(rms(x[j:j+SR]))])
    longest=0; count=0
    for t,level in quiet:
        count=count+1 if level < -45 else 0; longest=max(longest,count)
    hitrows=[]
    with sf.SoundFile('effects.wav') as f:
        for t,label,kind,amp in BIG+[(524.54,'enter','keycap',.3)]:
            exact=frame(t); f.seek(exact-2400); x=f.read(12000,dtype='float32').sum(axis=1)
            ref=material(kind,.65 if kind!='fire' else 2.4,exact/SR)[:4800]
            if label=='enter': ref=material('keycap',.16,exact/SR if REVISION else 524.54)[:4800]
            corr=signal.correlate(x,ref,mode='valid',method='fft')
            lag=int(np.argmax(corr))-2400
            hitrows.append([label,exact/SR,lag,lag/SR*1000])
    with open(QA/'balance_10s.csv','w') as f:
        w=csv.writer(f); w.writerow(['start_s','mix_LUFS','effects_LUFS','music_LUFS','mono_loss_dB','peak_dBFS']); w.writerows(rows)
    with open(QA/'quiet_1s.csv','w') as f:
        w=csv.writer(f); w.writerow(['start_s','stereo_RMS_dBFS']); w.writerows(quiet)
    (QA/'hits.json').write_text(json.dumps(hitrows,indent=2))
    # Review every cue boundary, room transition, HIT and both bookends.
    ts=sorted(set([0,DURATION-5]+[c[k] for c in CUES for k in (1,2)]+[s for s,n in SCENES]+[t for t,*_ in BIG]+[524.54]))
    windows=[]
    with sf.SoundFile('mix.wav') as f,sf.SoundFile(QA/'review.wav','w',samplerate=SR,channels=2,subtype='PCM_16') as out:
        cursor=0
        for t in ts:
            a=max(0,t-1); b=min(DURATION,t+2)
            if t in (0,DURATION-5): a=t; b=t+5
            f.seek(round(a*SR)); x=f.read(round((b-a)*SR),dtype='float32')
            j=round((t-a)*SR)
            step=float(np.max(abs(x[j]-x[j-1]))) if 0<j<len(x) else 0
            windows.append([t,cursor,local_lufs(x),db(np.max(abs(x))),step])
            out.write(x); out.write(np.zeros((SR//4,2),dtype='float32')); cursor+=len(x)/SR+.25
    (QA/'review_index.json').write_text(json.dumps(windows,indent=2))
    assert max(abs(h[2]) for h in hitrows)<100
    return dict(balance=rows,hits=hitrows,longest_below_minus45_s=longest,mono_worst_db=min(mono),
                max_sample_step=maxstep,stem_sum_max_error=recombine,review_windows=windows)

def main():
    began=time.monotonic(); QA.mkdir(exist_ok=True)
    oldhash=hashlib.sha256(Path('mix_round1.wav').read_bytes()).hexdigest()
    music=np.memmap(QA/'music.f32',dtype='float32',mode='w+',shape=(N,2)); music[:]=0
    effects=np.memmap(QA/'effects.f32',dtype='float32',mode='w+',shape=(N,2)); effects[:]=0
    music_render(music); actions=design(effects)
    if REVISION:
        # Three post-review improvements; compared in checks2/revisions.json.
        music[round(449.75*SR):round(468.17*SR)]*=10**(-3/20)
        a=round(468.17*SR); b=round(468.67*SR)
        music[a:b]*=np.linspace(10**(-3/20),1,b-a,dtype='float32')[:,None]
        add(effects,463.595,'stone',.28,.85,label='revision: court floor body')
        add(effects,481.83,'sticker',.18,.7,label='revision: close adhesive fibres')
        add(effects,524.5416666667,'keycap',.14,.16,label='revision: enter housing contact')
        add(effects,524.568,'wood',.14,.15,label='revision: enter desk coupling')
    # Remove room buildup from the few deliberate pre-impact breaths.
    for t,*_ in BIG:
        s=frame(t); a=s-round(.06*SR)
        effects[a:s]*=np.linspace(1,.06,s-a,dtype='float32')[:,None]
    with sf.SoundFile(QA/'premaster.wav','w',samplerate=SR,channels=2,subtype='FLOAT') as f:
        for a in range(0,N,SR*5): f.write(music[a:a+SR*5]+effects[a:a+SR*5])
    initial=measure(QA/'premaster.wav'); gain=10**((-14-float(initial['input_i']))/20)
    for attempt in range(3):
        limited=mastering(music,effects,gain); final=measure('mix.wav')
        err=-14-float(final['input_i'])
        if abs(err)<.12: break
        gain*=10**(err/20)
    for p in ('mix.wav','music.wav','effects.wav'):
        i=sf.info(p); assert (i.frames,i.samplerate,i.channels,i.subtype)==(N,SR,2,'PCM_16')
    assert abs(float(final['input_i'])+14)<=.5 and float(final['input_tp'])<=-1.2,final
    result=audit(); result.update(final=final,gain_db=db(gain),limited_fraction=limited,actions_available=actions,
        events_rendered=len(LOG),revision=REVISION,build_seconds=time.monotonic()-began,
        peak_memory_mib=(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss+resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)/1024,
        old_sha256=oldhash)
    assert result['peak_memory_mib']<1900
    assert result['longest_below_minus45_s']<=2
    assert result['stem_sum_max_error']<=2/32768
    assert result['mono_worst_db']>-6
    (QA/'measurements.json').write_text(json.dumps(result,indent=2))
    (QA/'events.json').write_text(json.dumps(LOG,indent=2))
    focus=[]
    for t,name in [(4.58,'opening'),(287.38,'pullback'),(457.75,'gavel'),(463.58,'smash'),(481.83,'sticker'),(524.54,'Enter'),(540.42,'title')]:
        row=dict(time=t,name=name)
        for stem in ('effects','music','mix'):
            with sf.SoundFile(stem+'.wav') as f:
                f.seek(round(t*SR)); x=f.read(SR//2,dtype='float32')
            row[stem+'_rms']=db(rms(x)); row[stem+'_peak']=db(np.max(abs(x)))
        focus.append(row)
    before=json.loads((QA/'focus_before.json').read_text()) if (QA/'focus_before.json').exists() else []
    (QA/'revisions.json').write_text(json.dumps(dict(before=before,after=focus),indent=2))
    notes(result)
    del music,effects
    for p in ('music.f32','effects.f32','premaster.wav'): (QA/p).unlink()
    print(json.dumps({k:v for k,v in result.items() if k not in ('balance','hits','review_windows')},indent=2),flush=True)


def notes(r):
    lines=['# A gold star for the wrong answer — Round 2','',
      'The workshop theme still makes curiosity the beginning and the ending. Paper carries the year: read, crushed, rejected, then honoured with a star. ROKU speaks through a small motor with a breath of fan noise. The large spaces answer the small character with reflections rather than constant noise. The final Enter is a physical decision, followed by a living, uneasy quiet.', '',
      '## Music edit','', '| Piece | Picture seconds | Source seconds | Gain before master | Purpose |','|---|---:|---:|---:|---|']
    for name,a,b,s,g,fi,fo,why in CUES:
        src=source_entry(name,s) if fi<.1 else s
        lines.append(f'| {name} | {a:.3f}–{b:.3f} | {src:.3f}–{src+b-a:.3f} | {g:+} dB | {why} |')
    lines+=['','## Sound design','',
      'All 46 three-frame-per-second sheets were visually reviewed. Only the supplied music WAVs are read as audio input. The old effects track and both supplied video soundtracks are absent from this build. effects.wav contains entirely new procedural sound, including the places, Foley, character and designed impacts. mix_round1.wav is preserved byte-for-byte.', '',
      '### Places and perspective','',
      '| Place | Tail length | First reflection | Damping cutoff | Bed RMS before master |','|---|---:|---:|---:|---:|']
    for name,(decay,early,damp,level) in ROOMS.items(): lines.append(f'| {name} | {decay} s | {early*1000:.0f} ms | {damp} Hz | {level} dBFS |')
    lines+=['',
      'Room responses combine irregular early reflections and exponentially decaying filtered diffusion, convolved separately into stereo. Night has individual rain grains and a slowly wandering fan; morning is brighter, the dojo wooden and reflective, the bench short and dry. Chess, vault and titan progressively enlarge the response. Empty space keeps only a narrow, close pressure texture; the abyss has distant returns. The GPU has fast near reflections and bright ventilation, while the court has a harder, shorter response than the vault. Location changes crossfade over 120 ms; same-location shot cuts retain air continuity. Moving whooshes pan and bend downward through resampling; far objects lose bass and treble and gain room. Central correlated ambience and dry attacks survive mono.', '',
      '### The ten largest moments','',
      '| Moment | Layers and intention |','|---|---|']
    descriptions=['Intake, wooden title crack, stone body, low pressure, scattered chips, bedroom answer.',
      'Air drop, tiny irregular robot shell modes, wood desk coupling, restrained low body, loose parts, short bench response.',
      'Suction, bright blade modes, stone strike body, pressure, fast chips and long chess-hall return.',
      'Air slap, granular page fibres, wooden desktop body, soft low thud, four page/debris flutters and close room.',
      'Intake, irregular iron modes, solid body, low pressure, small metallic bounces and tiled-room reflections.',
      'Drawn air, iron latch, stone weight, low pressure, staggered metal fragments and 3.2-second cathedral response.',
      'Suction, modulated combustion, stone housing, saturated low pressure, ash-like impacts and giant-hall response.',
      'Held breath, rubber slipper contact, desk body, low thud, scattered floor ticks and court reflections.',
      'Suction, stone-floor transient, dense body, saturated pressure pulse, four debris offsets and court answer.',
      'Opening-family wooden title crack, fuller body, low pressure, short scattered chips and morning-room answer; cut to black.']
    for (t,label,kind,amp),description in zip(BIG,descriptions): lines.append(f'| {t:.3f} s — {label} | {description} |')
    lines+=['',
      '### ROKU and close detail','',
      'ROKU uses one motor identity: a continuously bent, frequency-modulated fundamental, irregular upper partials, fan noise and a small mechanical tremor. Short rising gestures express curiosity and pride; slower gestures accompany sleep, fear, affection for the banana and the final laugh. There are no words or bare sine beeps. Steps vary through deterministic random excitation, modal detuning, level, position and room; paper uses irregular overlapping fibre grains, pen a narrower friction band, cloth low soft friction, and keycaps a short plastic/metal housing snap. Long resonances start from D or F-sharp according to the music family, with deliberately irregular material partials; these are object sounds, not added music.', '',
      f"Selected {r['events_rendered']} sound events from {r['actions_available']} action annotations plus hand-spotted story gestures. Dense annotation clusters are thinned by material and scene; most graphics and text cuts receive no transient. Ten explicit pre-impact breaths briefly reduce the score; there is no per-effect sidechain ducking.", '',
      '## Measurements and checks','',
      f"All three new WAVs: 26,020,000 samples/channel, 542.083333333 seconds, 48 kHz stereo PCM16. Final mix: **{r['final']['input_i']} LUFS**, **{r['final']['input_tp']} dBTP**, LRA {r['final']['input_lra']} LU. Measurement uses FFmpeg loudnorm input statistics; its hypothetical output statistics are not applied.",
      f"Static master gain {r['gain_db']:.3f} dB. One smoothed stereo-linked lookahead envelope is applied equally to both stems; their PCM sum differs from mix.wav by at most {r['stem_sum_max_error']:.8f} ({r['stem_sum_max_error']*32768:.1f} PCM units). Stems retain their mix balance, not independent −14 LUFS normalization. Limiter-active fraction: {r['limited_fraction']*100:.2f}%.",
      f"Longest consecutive one-second mix RMS windows below −45 dBFS: {r['longest_below_minus45_s']} seconds. Worst ten-second equal-gain mono fold-down loss: {r['mono_worst_db']:.2f} dB. Maximum sample-to-sample change: {r['max_sample_step']:.5f}; see review_index.json for individual boundaries (transients can also produce large legitimate derivatives).",
      f"Build plus checks: {r['build_seconds']:.1f} s; conservative parent-plus-largest-child peak RSS {r['peak_memory_mib']:.1f} MiB. One numerical worker thread and sequential audio processes; five-second mastering blocks and disk-backed float32 stems.",
      'All HITs, music boundaries, location transitions, the first and last five seconds and both titles are indexed in checks2/review.wav and review_index.json. quiet_1s.csv checks the quiet floor; balance_10s.csv reports mix/effects/music LUFS, mono and peaks for every ten-second interval. effects.wav makes the full sound design directly reviewable.', '',
      '| HIT/bookend | Frame time | Correlation lag in final effects PCM |','|---|---:|---:|']
    for label,t,lag,ms in r['hits']: lines.append(f'| {label} | {t:.6f} | {lag} samples / {ms:.3f} ms |')
    lines+=['', 'Reference correlation locates the synthesized contact layer in the final effects stem; rounded brief timestamps are mapped to 24 fps frames. Layer peaks and room responses intentionally follow the contact. Enter was originally 80 samples early because of the rounded brief timestamp; the final revision moves its contact to the exact frame and adds desk coupling.', '',
      '## Final three revisions','',
      'The first Round 2 render is measured before the final revision. The court impacts were about 9–10 dB below the music over their first half-second: their contact layers are now stronger, the smash gains a longer floor body, and the court music is 3 dB lower through the action passage. The sticker gains close adhesive fibres (its original half-second RMS was −36.99 dBFS). Enter moves onto its exact frame and gains housing contact and desk coupling (original half-second RMS −33.54 dBFS). These three changes are enabled in the final build. Before/after evidence is saved in checks2/revisions.json.', '',
      '## Uncertainty','',
      'No audible monitoring is available to this agent. All 46 picture sheets were inspected, and the final audio was checked by waveform, levels, correlation and mono analysis; these do not certify subjective cinematic realism or substitute for headphone playback. The room models are designed impressions rather than measured locations. Three frames per second cannot resolve every fine gesture; the supplied action timings and authoritative HIT frames are used where available. Quiet-floor compliance is measured in one-second RMS windows; physical phone audibility depends on playback level. Key estimates are pitch-family guides rather than chord-by-chord transcription.', '',
      'Rebuild with `python3 build.py`. No network or external audio is used. Round 1 SHA256: `'+r['old_sha256']+'`.', '',
      '## Effects versus music, every ten seconds','',
      '| Start s | Mix LUFS | Effects LUFS | Music LUFS | Mono loss dB |','|---|---:|---:|---:|---:|']
    for t,x,e,m,mono,peak in r['balance']: lines.append(f'| {t} | {x:.2f} | {e:.2f} | {m:.2f} | {mono:.2f} |')
    Path('notes.md').write_text('\n'.join(lines)+'\n')

if __name__=='__main__': main()
