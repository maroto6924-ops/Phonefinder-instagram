"""Plato: mesa y pared reales (sacadas de las fotos, sin telefono) donde se colocan varios telefonos juntos."""
import cv2,numpy as np,sys,os
A_=os.path.dirname(os.path.abspath(__file__))+'/'; os.chdir(os.environ['DATOS']); src=open(A_+'noche.py').read(); exec("import cv2,numpy as np\ndef relleno"+src.split("def relleno")[1].split("from disco")[0])
m_=open(A_+'mesa.py').read(); exec(m_[m_.index("def carga"):m_.index("# ---- mesa larga")]); exec(m_[m_.index("def fondo"):m_.index("pieza=[]")])
HOR,ALT,UP,DN,SOL=980,1800,520,320,200
def suelo(ps):      # ps: (foto, escala, horizonte, x0, x1, volteada)
    P=[]
    for b,e,hr,x0,x1,fl in ps:
        im,d,m=carga(b); h,w=m.shape; Lb=lin(fondo(im,m)); hh=int(hr); par=np.median(Lb[60:hh-120].reshape(-1,3),0); mes=np.median(Lb[hh+120:].reshape(-1,3),0); y=np.arange(h)[:,None,None]; k=1/(1+np.exp(-(y-hh)/14.)); Lb=Lb*(np.array([.50,.52,.54])/par*(1-k)+np.array([.055,.085,.145])/mes*k)
        M=np.array([[e,0,-x0*e],[0,e,HOR-hr*e]],'f4'); W1=int((x1-x0)*e); q=cv2.warpAffine(Lb.astype('f4'),M,(W1,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101); v=cv2.warpAffine((cv2.dilate((m>.02).astype('u1'),np.ones((61,61),'u1'))==0).astype('f4'),M,(W1,ALT),borderMode=cv2.BORDER_REFLECT_101); q=np.dstack([q,v]); P.append(q[:,::-1] if fl else q)
    WT=sum(p.shape[1] for p in P)-SOL*(len(P)-1); I=np.zeros((ALT,WT,4),'f4'); K=np.zeros((ALT,WT,1),'f4'); x=0
    for p in P: w=p.shape[1]; r=np.clip(np.minimum(np.arange(w),np.arange(w)[::-1])/SOL,.001,1); r=(r*r*(3-2*r))[None,:,None]; I[:,x:x+w]+=p*r; K[:,x:x+w]+=r; x+=w-SOL
    I/=K; I=np.vstack([I,I[::-1][1:DN+1]]); V=(I[...,3]>.98).astype('f4'); I=I[...,:3]; V=cv2.erode(V,np.ones((25,25),'u1'))
    for of in (620,-620,840,-840,1150,-1150,430,-430,1500,-1500):      # lo borrado se tapa con madera de la misma fila
        J=np.roll(I,of,1); VJ=np.roll(V,of,1); u=(V<.5)&(VJ>.5); k=cv2.GaussianBlur(u.astype('f4'),(0,0),9)*VJ; k=np.where(u,np.maximum(k,.0)*1.0+ (1-cv2.GaussianBlur((V>.5).astype('f4'),(0,0),9))*0,0); k=np.clip(k*2,0,1); I=I*(1-k[...,None])+J*k[...,None]; V=np.maximum(V,(k>.9).astype('f4'))
    pa,me=I[:HOR-12],I[HOR+12:]; z=lambda a,s1:cv2.GaussianBlur(cv2.resize(a,(a.shape[1]//8,a.shape[0]//8),interpolation=cv2.INTER_AREA),(0,0),s1/8)
    G=lambda a,s1:cv2.resize(z(a,s1),(a.shape[1],a.shape[0]))
    tono=np.array([.050,.080,.140])
    def tira(foto,y0,y1,hh,s1=110):      # madera limpia de una foto, repetida a lo ancho en espejo
        a=lin(carga(foto)[0][y0:y1,12:-12]); a=a/np.maximum(G(a,s1),.004)**.9*tono**.9; n=int(np.ceil(I.shape[1]/(a.shape[1]-120)))+1; o=np.zeros((a.shape[0],n*(a.shape[1]-120)+120,3),'f4'); kk=o[...,:1]*0; w=a.shape[1]; r=np.clip(np.minimum(np.arange(w),np.arange(w)[::-1])/120.,.001,1)[None,:,None]
        for j in range(n): q=a[:,::-1] if j%2 else a; x=j*(w-120); o[:,x:x+w]+=q*r; kk[:,x:x+w]+=r
        o/=kk; de=int(hh); return o[:,de:de+I.shape[1]]
    lejos=me/np.maximum(G(me,60),.004)**.9*tono**.9; me2=lejos.copy(); hM=me.shape[0]
    def pone(t,y,f=90): 
        t=t[:hM-y]; k=np.clip(np.arange(t.shape[0])/f,0,1)[:,None,None]; me2[y:y+t.shape[0]]=me2[y:y+t.shape[0]]*(1-k)+t*k
    t0=tira('nAs01',1290,1790,640); pone(cv2.resize(t0,(t0.shape[1],270),interpolation=cv2.INTER_AREA),0,1); pone(tira('nAs01',1290,1790,0),190); pone(tira('DmMo1',1420,1795,900),960); pone(tira('DmMo1',1420,1795,300),690)
    rg=np.random.default_rng(5); pa2=np.array([.49,.50,.52])*(1+.02*cv2.resize(cv2.GaussianBlur(rg.normal(size=(pa.shape[0]//4,pa.shape[1]//4)).astype('f4'),(0,0),2)*7,(pa.shape[1],pa.shape[0]))[...,None])*(1+.02*rg.normal(size=pa.shape[:2])[...,None])
    k=np.clip((np.arange(I.shape[0])-(HOR-5))/10.,0,1)[:,None,None]; A1=I*0; A1[:HOR-12]=pa2; A1[HOR-12:HOR+14]=pa2[-26:]; B1=I*0; B1[HOR+12:]=me2; B1[:HOR+12]=me2[:1]; I=A1*(1-k)+B1*k
    top=I[:UP][::-1]; I=np.vstack([top,I]); y=np.arange(I.shape[0])-UP; D=np.where(y<HOR,.02,.02+(y-HOR)*.41/450.); D=np.repeat(cv2.GaussianBlur(D.astype('f4')[:,None],(1,0),3),WT,1); return I.astype('f4'),D.astype('f4')
def hacer(nom,ps,tel,ancho=None):     # tel: (foto, escala, x centro, y base, gan, opciones)
    I,D=suelo(ps)
    if ancho: I,D=I[:,:ancho].copy(),D[:,:ancho].copy()
    H_,W_=D.shape; Mk=np.zeros((H_,W_),'f4')
    for b,e,xc,yb,ga,o in tel:
        im,d,m=carga(b); h,w=m.shape
        if 'clip' in o: c=np.zeros(m.shape,'f4'); cv2.fillPoly(c,[np.array(o['clip'],np.int32)],1.); m=m*cv2.GaussianBlur(c,(0,0),1.5)
        if o.get('er'): m=cv2.GaussianBlur(cv2.erode(m,np.ones((o['er'],)*2,'u1')),(0,0),1.2)
        if o.get('tapa'): m=np.maximum(m,cv2.morphologyEx((m>.5).astype('u1'),cv2.MORPH_CLOSE,np.ones((o['tapa'],)*2,'u1')).astype('f4'))
        ys,xs=np.where(m>.5); x0=o.get('xb',(xs.min()+xs.max())/2); y1=o.get('yb',ys.max()); M=np.array([[e,0,xc-x0*e],[0,e,yb+UP-y1*e]],'f4'); wa=lambda z:cv2.warpAffine(z.astype('f4'),M,(W_,H_),flags=cv2.INTER_AREA if e<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
        d=np.where(m>.5,d,relleno(d,cv2.erode((m>.9).astype('u1'),np.ones((9,9),'u1')).astype('f4'))); A=np.clip(wa(m),0,1); dd=wa(d); L=np.maximum(wa(lin(im)),0)*ga
        db=np.median(d[max(int(y1)-40,0):int(y1)][m[max(int(y1)-40,0):int(y1)]>.5]); D1=D[min(yb+UP,H_-1),0]+.02+(dd-db)*o.get('rel',.55)
        so=np.clip(cv2.GaussianBlur(np.roll(A,10,0),(0,0),22)*1.0,0,1); fr=np.clip((np.arange(H_)-(yb+UP-130))/90.,0,1)[:,None]; I*=(1-.62*so*fr)[...,None]
        I=I*(1-A[...,None])+L*A[...,None]; D=np.where(A>.5,np.clip(D1,D,1.2),D); Mk=np.maximum(Mk,A); print(nom,b,'x',int(xc-(x0-xs.min())*e),int(xc+(xs.max()-x0)*e),'y',int(yb+UP-(y1-ys.min())*e),yb+UP,'prof',round(float(D1[A>.5].min()),2),round(float(D1[A>.5].max()),2))
    cv2.imwrite(nom+'.png',(gam(I)*255).astype('u1')); np.save(nom+'-d.npy',D.astype('f4')); cv2.imwrite(nom+'-m.png',(Mk*255).astype('u1')); return I,D
BASE=[('nxxI1',1.,975,0,1350,0),('R5Ru1',.99,588,0,1161,0),('nxxI1',1.,975,0,1350,1),('R5Ru1',.99,588,0,1161,1)]
if __name__=='__main__':
    if 'A' in sys.argv: hacer('setA',BASE,[('hVxq1',1.,640,1640,1.,{}),('2lAl3',.98,1780,1560,.9,{}),('7kVS2',.84,2990,1530,1.,{})],3560)
    if 'B' in sys.argv: hacer('setB',BASE,[('r2I71',1.12,784,1400,1.,{'yb':1165,'xb':700}),('kjh61',.95,1730,1430,1.,{}),('lm6a1',1.,2440,1640,1.,{}),('unqO2',1.18,3400,1530,1.,{'clip':[(0,470),(330,470),(420,300),(1350,300),(1350,1800),(0,1800)]})],4100)
    r=lambda z:cv2.resize(z,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA)
    for n in sys.argv[1:]: cv2.imwrite(f'ver-set{n}.png',np.vstack([r(cv2.imread(f'set{n}.png')),r(cv2.applyColorMap((np.clip(np.load(f'set{n}-d.npy')/1.2,0,1)*255).astype('u1'),2))]))
