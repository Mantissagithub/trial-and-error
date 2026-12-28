import wave,numpy as np
def lv(p,a,b): w=wave.open(p); w.setpos(int(a*48000)); x=np.frombuffer(w.readframes(int((b-a)*48000)),"<i2").reshape(-1,2)/32768; return round(float(10*np.log10((x**2).mean()+1e-9)),1)
print("silence     astra  best"); [print(f"{n:11}",lv("astra/mix.wav",a,b),lv("best/mix.wav",a,b)) for n,a,b in (("night",0,3.9),("space",143,149.9),("letter",267.6,277.9),("after key",286.8,288.6),("tired eyes",390.5,393.3),("candle out",430.9,434.9),("star",475.5,481.8),("breath",522.5,524.4),("wait",525.2,531.4),("after error",532.3,534.3))]
