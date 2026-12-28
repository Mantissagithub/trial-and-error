import cv2, numpy as np, os, wave
from multiprocessing import Pool
K="kit/"; os.makedirs(K+"sheets3",exist_ok=True)
def sheet(q):
    c=cv2.VideoCapture(K+"film_silent.mp4"); r=[]
    for i in range(36):
        f0=(q*36+i)*8; c.set(1,f0); ok,f=c.read(); f=cv2.resize(f,(320,160),interpolation=cv2.INTER_AREA) if ok else np.zeros((160,320,3),np.uint8); s=f0/24; cv2.putText(f,f"{int(s//60)}:{s%60:05.2f}",(6,18),0,.5,(80,255,255),1); r.append(f)
    s=q*12; cv2.imwrite(K+f"sheets3/{q:02d}_{s//60}m{s%60:02d}.jpg",np.vstack([np.hstack(r[k:k+6]) for k in range(0,36,6)]),[1,78])
def motion(part):
    a,b=part; c=cv2.VideoCapture(K+"film_silent.mp4"); c.set(1,max(0,a-1)); p=None; o=[]
    for i in range(max(0,a-1),b):
        ok,f=c.read()
        if not ok: break
        g=cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(96,48),interpolation=cv2.INTER_AREA).astype(np.float32)
        if p is not None:
            d=np.abs(g-p); w=d.sum()+1e-3; o.append((i,float(d.mean()),float((d.sum(0)*np.arange(96)).sum()/w/95),float(g.mean())))
        p=g
    return o
if __name__=="__main__":
    with Pool(3) as P: P.map(sheet,range(46)); M=sorted(sum(P.map(motion,[(i*2200,min(13010,(i+1)*2200)) for i in range(6)]),[]))
    M=np.array(M); d=M[:,1]; med=np.array([np.median(d[max(0,i-12):i+13]) for i in range(len(d))]); cut=[int(M[i,0]) for i in range(1,len(d)-1) if d[i]>14 and d[i]>3*med[i]+4 and d[i]>=d[i-1] and d[i]>=d[i+1]]
    w=wave.open(K+"effects_only.wav"); x=np.frombuffer(w.readframes(w.getnframes()),"<i2").reshape(-1,2).astype(np.float32)/32768; m=x.mean(1); h=240; n=len(m)//h; F=np.abs(np.fft.rfft(m[:n*h].reshape(n,h)*np.hanning(h).astype(np.float32),axis=1)); lo,mi,hi=F[:,:2].sum(1),F[:,2:15].sum(1),F[:,15:].sum(1); e=np.log(lo+mi+hi+.05); o=np.maximum(0,e[2:]-e[:-2]); A=[]
    for i in range(3,len(o)-12):
        if o[i]>.75 and o[i]==o[max(0,i-9):i+10].max(): b=slice(i+1,i+13); l,k,j=lo[b].mean(),mi[b].mean(),hi[b].mean(); lv=20*np.log10(np.abs(m[(i+1)*h:(i+13)*h]).max()+1e-5); q=x[(i+1)*h:(i+13)*h]; r=np.sqrt((q**2).mean(0))+1e-6; lv>-34 and A.append(((i+1)*h/48000,lv,"low" if l>k+j else "bright" if j>k else "middle",float((r[1]-r[0])/(r[1]+r[0]))))
    f=open(K+"actions.md","w"); f.write("# when something happens in the picture\n\nTimes in seconds, exact to about 10 ms. Taken from the actions of the animation, so a step, a hit, a page, a click, a landing is on each of them. size 1 (tiny) to 5 (huge), kind of body, side (- left, + right). Look at sheets3/ (three pictures a second) to see WHAT it is.\n\n")
    f.write("## actions\n"+" ".join(f"{t:.2f}({min(5,max(1,int(1+(v+34)/7)))}{'' if abs(p)<.12 else '-' if p<0 else '+'}{k[0]})" for t,v,k,p in A)+"\n\n## picture cuts, in seconds\n"+" ".join(f"{c/24:.2f}" for c in cut)+"\n\n## how much moves, per half second, 0 to 99\n"); mv=[int(min(99,d[i:i+12].mean()*4)) for i in range(0,len(d),12)]; [f.write(f"{i//2//60}:{i//2%60:02d} "+" ".join(map(str,mv[i:i+20]))+"\n") for i in range(0,len(mv),20)]; f.close(); print(len(A),"actions",len(cut),"cuts"); np.save("mine/actions.npy",np.array([(a,b,{"low":0,"middle":1,"bright":2}[c],d_) for a,b,c,d_ in A]))
