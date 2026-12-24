import sys,glob
from PIL import Image,ImageDraw
out,W,C=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);fs=sys.argv[4:]
a=[Image.open(f) for f in fs];H=max(int(i.height*W/i.width) for i in a)
im=Image.new('RGB',((W+8)*C,(H+22)*((len(a)+C-1)//C)),(128,128,128));d=ImageDraw.Draw(im)
for k,(f,i) in enumerate(zip(fs,a)):
    i=i.convert('RGBA').resize((W,int(i.height*W/i.width)),1);im.paste(i,(k%C*(W+8),k//C*(H+22)+18),i);d.text((k%C*(W+8),k//C*(H+22)+3),'/'.join(f.split('/')[-2:]),fill='white')
im.save(out)
