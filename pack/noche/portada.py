import sys,os; __file__=os.path.abspath(__file__); src=open(os.path.join(os.path.dirname(__file__),'noche.py')).read(); sys.argv=['x','y']; exec(src[:src.index("if __name__")])
TXT[:]=[]; susto=lambda t:0; e=dict(ESC[1]); e.update(a=0,b=5,cam=[(0,1.12,603,1010)],haz=[(0,625,900)],luz=[(0,.10,-.20,.0)],T=[(0,0,0,0)],abre=1.25,I=.75); e.pop('ent'); e.pop('sal'); ESC[:]=[e]; o=frame(0).astype('f4')
f=ImageFont.truetype(S+'sans.ttf',250); im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); ej=lambda f:f.set_variation_by_axes([100 if a['maximum']<=100 else 600 for a in f.get_variation_axes()])
ej(f); d.text((W/2,1455),'3:07',font=f,fill=255,anchor='mm'); g=ImageFont.truetype(S+'sans.ttf',66); ej(g); d.text((W/2,1615),'Suena un teléfono.',font=g,fill=255,anchor='mm'); A=(np.asarray(im,'f4')/255)[...,None]; so=cv2.GaussianBlur(A[...,0],(0,0),40)[...,None]
o=o*(1-.62*np.clip(so*1.8,0,1)); cv2.imwrite(S+'reel-portada.jpg',(o*(1-A)+246*A).clip(0,255).astype('u1'),[cv2.IMWRITE_JPEG_QUALITY,93])
