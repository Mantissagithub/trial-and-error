from PIL import Image,ImageDraw
P=Image.open('co/plates/room5.png').convert('RGBA'); fs=[0,2,4,7,9,10,11]; s=Image.new('RGB',(4*480,2*270))
for i,f in enumerate(fs):
    a=P.copy(); a.alpha_composite(Image.open(f'co/punch/{f:03d}.png').convert('RGBA')); a=a.convert('RGB').resize((480,270)); ImageDraw.Draw(a).text((5,3),str(f),fill='yellow',font_size=24); s.paste(a,(i%4*480,i//4*270))
a=Image.open('../s01_cold_open/final/comp_5c.png').convert('RGB').resize((480,270)); s.paste(a,(3*480,270)); s.save('/tmp/film/punch.png')
