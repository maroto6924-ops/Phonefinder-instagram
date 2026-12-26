import cv2,numpy as np,os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'noche.py')).read(); os.chdir(os.environ['DATOS']); exec("import cv2,numpy as np\ndef relleno"+src.split("def relleno")[1].split("ZN,ZF=")[0])
def carga(b): return cv2.imread(b+'.png').astype('f4')/255,np.load(b+'-d.npy').astype('f4'),cv2.imread(b+'-m.png',0).astype('f4')/255
lin=lambda x:np.maximum(x,0)**2.2; gam=lambda x:np.clip(x,0,1)**(1/2.2)
# ---- mesa larga: cada telefono conserva su trozo de mesa y su sombra
HOR=980; ALT=1800; SOL=170
#        foto  escala horizonte  x0   x1
PAN=[('S8681',1.,915,100,1130),('R5Ru1',.99,588,0,1161),('Mn471',1.,969,20,1120),('nxxI1',1.,975,90,1230),('aBiA1',1.,983,60,1290)]
def fondo(im,m,q=4):   # telefono borrado con lo que hay detras
    h,w=m.shape; r=lambda z:cv2.resize(z,(w//q,h//q),interpolation=cv2.INTER_AREA); mk=cv2.dilate((r(m)>.02).astype('u1'),np.ones((5,5),'u1')); f=cv2.inpaint((r(im)*255).astype('u1'),mk*255,5,cv2.INPAINT_TELEA)
    k=cv2.GaussianBlur(cv2.dilate((m>.02).astype('u1'),np.ones((15,15),'u1')).astype('f4'),(0,0),4)[...,None]; return im*(1-k)+cv2.resize(f,(w,h)).astype('f4')/255*k
pieza=[]
for b,e,hr,x0,x1 in PAN:
    im,d,m=carga(b); h,w=m.shape; bg=fondo(im,m); hh=int(hr)
    Lb=lin(bg); par=np.median(Lb[60:max(hh-120,100)].reshape(-1,3),0); mes=np.median(Lb[hh+120:].reshape(-1,3),0); y=np.arange(h)[:,None,None]; k=1/(1+np.exp(-(y-hh)/14.)); G=np.array([.50,.52,.54])/par*(1-k)+np.array([.055,.085,.145])/mes*k; G2=(.5/par.mean())**.5
    im2,bg2=lin(im)*G2,Lb*G; M=np.array([[e,0,0],[0,e,HOR-hr*e]],'f4'); W1=int((x1-x0)*e); M[0,2]=-x0*e; wa=lambda z,bm=cv2.BORDER_REFLECT_101:cv2.warpAffine(z.astype('f4'),M,(W1,ALT),flags=cv2.INTER_LINEAR,borderMode=bm)
    dd=wa(d,cv2.BORDER_REPLICATE); mm=wa(m,cv2.BORDER_CONSTANT); fr=np.median(dd[1420:1440,5:60]); me=np.median(dd[HOR+15:HOR+30,5:60]); pieza.append(dict(im=wa(im2),bg=wa(bg2),d=dd,m=mm,W=W1,fr=fr,me=me)); print(b,W1,'mesa lejos/cerca',round(float(me),2),round(float(fr),2))
WT=sum(p['W'] for p in pieza)-SOL*(len(pieza)-1); im=np.zeros((ALT,WT,3),'f4'); pes=np.zeros((ALT,WT,1),'f4'); D=np.zeros((ALT,WT),'f4'); x=0; cen=[]
for p in pieza:
    r=np.clip(np.minimum(np.arange(p['W']),np.arange(p['W'])[::-1])/SOL,.001,1); r=(r*r*(3-2*r))[None,:]; k=np.broadcast_to(r,(ALT,p['W'])); p['dn']=(p['d']-p['me'])/(p['fr']-p['me'])*.41+.02
    im[:,x:x+p['W']]+=p['bg']*k[...,None]; pes[:,x:x+p['W']]+=k[...,None]; D[:,x:x+p['W']]+=np.where(p['m']>.02,cv2.GaussianBlur(p['dn'],(0,0),.1),p['dn'])*k; p['x']=x; x+=p['W']-SOL
im/=pes; D/=pes[...,0]; Mk=np.zeros((ALT,WT),'f4')
for p in pieza:
    a=slice(p['x'],p['x']+p['W']); m=p['m']; im[:,a]=im[:,a]*(1-m[...,None])+p['im']*m[...,None]; D[:,a]=np.where(m>.5,p['dn'],D[:,a]); Mk[:,a]=np.maximum(Mk[:,a],m); xs=np.where(m[1300:].max(0)>.5)[0]; cen.append(int(p['x']+xs.mean()))
print('ancho',WT,'centros',cen,'prof',D.min(),D.max()); D=np.clip(D,-.05,1.25)
cv2.imwrite('pan.png',(gam(im)*255).astype('u1')); np.save('pan-d.npy',D.astype('f4')); cv2.imwrite('pan-m.png',(Mk*255).astype('u1'))
# ---- caja abierta en el sitio de la cerrada
im,d,m=carga('2lAl3'); bg=fondo(im,m); a,da,ma=carga('2lAl1'); ma=cv2.GaussianBlur(cv2.erode(ma,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))),(0,0),1.5); fr=np.zeros(ma.shape,'f4'); cv2.fillPoly(fr,[(np.array([(4,353),(180,357),(374,364),(330,409),(196,409),(56,405)])*3.6).astype(np.int32)],1.); fr=cv2.GaussianBlur(fr,(0,0),3)[...,None]; La=lin(a); g=np.array([.12,.14,.30]); print('frente',g); a=gam(La*(1-fr)+La*g*1.15*fr); PT=430; h,w=m.shape
ex,ey=.89,1.02; M=np.array([[ex,0,925-695*ex],[0,ey,1070+PT-1465*ey]],'f4'); wa=lambda z,b=cv2.BORDER_REPLICATE:cv2.warpAffine(z,M,(w,h+PT),flags=cv2.INTER_AREA,borderMode=b)
A,DA,MA=wa(a),wa(da),wa(ma,cv2.BORDER_CONSTANT); top=np.repeat(cv2.GaussianBlur(bg[:40],(0,0),12)[:1],PT,0); B=np.vstack([top,bg]); DB=np.vstack([np.repeat(d[:1],PT,0),d])
dbg=cv2.resize(relleno(cv2.resize(d,(w//4,h//4)),(cv2.dilate(cv2.resize(m,(w//4,h//4)),np.ones((7,7)))<.02).astype('f4')),(w,h)); DB=np.vstack([np.repeat(dbg[:1],PT,0),dbg])
f=lambda D,M_,y0,y1:float(np.median(D[y0:y1,600:1250][M_[y0:y1,600:1250]>.5])); fr0,la0=f(d,m,760,1000),f(d,m,365,400); fr1,la1=f(DA,MA,1380,1460),f(DA,MA,560,700); print('prof frente/fondo cerrada',fr0,la0,'abierta',fr1,la1)
DA=(DA-la1)/(fr1-la1)*(fr0-la0*.9)+la0*.9; ga=lin(im)[m>.5].mean()/lin(A)[MA>.5].mean(); print('ganancia',ga)
FR=wa(fr[...,0],cv2.BORDER_CONSTANT); yy=np.arange(h+PT)[:,None]; y0=float(np.where(FR>.5)[0].min()); DA=DA*(1-FR)+FR*(fr0+.10-.05*np.clip((yy-y0)/170,0,1)); k=MA[...,None]; so=cv2.GaussianBlur(np.roll(MA,14,0),(0,0),16)[...,None]*(1-k); O=B*(1-k)*(1-.45*so)+gam(lin(A)*1.0)*k; DO=np.where(MA>.5,DA,DB)
cv2.imwrite('abre.png',(np.clip(O,0,1)*255).astype('u1')); np.save('abre-d.npy',DO.astype('f4')); cv2.imwrite('abre-m.png',(MA*255).astype('u1'))
