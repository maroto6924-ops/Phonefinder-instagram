import sys,os; __file__=os.path.abspath(__file__); src=open(os.path.join(os.path.dirname(__file__),'noche.py')).read(); sys.argv=['x','y']; exec(src[:src.index("if __name__")])
TXT[:]=[]; ESC[0]['cam']=[(0,1.0,900,PT+640)]; ESC[0]['haz']=[(0,930,PT+640)]; ESC[0]['luz']=[(0,.22,-.22,.02)]; o=frame(0).astype('f4')
f=ImageFont.truetype(S+'sans.ttf',250); im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); f.set_variation_by_axes([600,100][:len(f.get_variation_axes())]); d.text((W/2,380),'3:07',font=f,fill=255,anchor='mm')
g=ImageFont.truetype(S+'sans.ttf',66); g.set_variation_by_axes([600,100][:len(g.get_variation_axes())]); d.text((W/2,555),'Suena un teléfono.',font=g,fill=255,anchor='mm'); A=(np.asarray(im,'f4')/255)[...,None]
cv2.imwrite(S+'reel-portada.jpg',(o*(1-A)+246*A).clip(0,255).astype('u1'),[cv2.IMWRITE_JPEG_QUALITY,93])
