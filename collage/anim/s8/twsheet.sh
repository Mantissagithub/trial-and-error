cd "$(dirname "$0")/acts"; ls *.png | grep -v '_id\|_ink' | xargs ../../ink -t; python3 - <<'P'
import cv2,glob,numpy as np
im=[]
for p in sorted(glob.glob('*_ink.png')):
    a=cv2.imread(p,-1).astype(float); a=a[...,:3]*a[...,3:]/255+110*(1-a[...,3:]/255); a=cv2.resize(a[230:830,560:1500],(640,408),interpolation=3); cv2.putText(a,p[:-8],(6,22),0,.7,(255,255,255),2); im.append(a)
im+=[im[0]*0]*(-len(im)%4); cv2.imwrite('/tmp/film/tw.jpg',np.vstack([np.hstack(im[i:i+4]) for i in range(0,len(im),4)]).astype(np.uint8))
P
