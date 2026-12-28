#!/bin/sh
# finish + encode + contact strip. blender frames must already be in frames/roku
set -e; cd "$(dirname "$0")"
g++ -O3 -march=native -fopenmp finish.cpp -o finish $(pkg-config --cflags --libs opencv4)
python3 make_shot.py; nice ./finish shot.txt
nice ffmpeg -y -loglevel error -framerate 24 -i frames/out/%03d.png -threads 2 -c:v libx264 -crf 14 -pix_fmt yuv420p landing_test_v2.mp4
python3 - <<'P'
from PIL import Image,ImageDraw
fs=[0,3,5,7,9,11,12,13,16,19,22,26,30,36,37,40]; s=Image.new('RGB',(4*480,4*380))
for i,f in enumerate(fs):
    im=Image.open(f'frames/out/{f:03d}.png').crop((230,130,1430,1080)).resize((480,380)); ImageDraw.Draw(im).text((6,4),str(f),fill='yellow',font_size=24); s.paste(im,(i%4*480,i//4*380))
s.save('frames/strip.png')
P
