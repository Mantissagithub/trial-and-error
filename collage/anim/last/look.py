import sys; sys.path.insert(0,'s2'); import read as r, cv2, numpy as np
L=[q.split(":") for q in sys.argv[2:]]; G=[cv2.resize((r.frame(k,int(i))*255).astype(np.uint8),(1280,720),interpolation=3) for k,i in L]
if len(G)%2: G.append(np.zeros_like(G[0]))
cv2.imwrite('/tmp/film/'+sys.argv[1],np.vstack([np.hstack(G[i:i+2]) for i in range(0,len(G),2)]))
