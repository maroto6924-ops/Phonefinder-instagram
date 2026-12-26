import cv2,numpy as np
P=[(812,405),(722,300),(585,235),(428,238),(287,310),(207,425),(193,570),(258,690),(390,780),(545,785)]
Q=np.array(P,float)/2+np.array([360,680])
best=None
for pit in np.arange(26,31,.1):
    a=np.radians(-21-pit*np.arange(10)); M=np.c_[np.ones(10),np.cos(a),np.sin(a)]; X,res,_,_=np.linalg.lstsq(M,Q,rcond=None); e=np.abs(M@X-Q).max()
    if best is None or e<best[0]: best=(e,pit,X)
E0,PIT,X=best; C=X[0]; A=X[1:].T; AI=np.linalg.inv(A)
class Disco:
    def __init__(s,col):      # col: foto linealizada
        s.b=(330,650,900,1200); x0,y0,x1,y1=s.b; c=col[y0:y1,x0:x1].copy(); h,w=c.shape[:2]; yy,xx=np.mgrid[0:h,0:w]; s.G=np.stack([xx+x0-C[0],yy+y0-C[1]],-1)@AI.T; s.r=np.hypot(s.G[...,0],s.G[...,1])
        g8=(np.clip(c,0,1)**.45*255).astype('u1'); L=g8.max(2).astype('f4'); an=np.degrees(np.arctan2(s.G[...,1],s.G[...,0]))
        ag=(-21-an+PIT/2)%360-PIT/2; k=np.round(ag/PIT); dk=np.abs(ag-k*PIT); hoyo=(k>=0)&(k<=9)&(np.abs(s.r-1)<.30)&(np.hypot((s.r-1),np.radians(dk))<.215)
        clo=cv2.morphologyEx(L,cv2.MORPH_CLOSE,np.ones((13,13),'u1')); ink=((clo-L)>26)&hoyo&(s.r<1.16); ink=cv2.dilate(ink.astype('u1'),np.ones((3,3),'u1')); s.ink=ink
        base=cv2.inpaint(g8,ink*255,4,cv2.INPAINT_TELEA); s.T=np.clip(((c.mean(2)+.004)/((base/255.)**(1/.45)).mean(2).clip(.02)),0,1).astype('f4'); s.T=np.where(cv2.GaussianBlur(ink.astype('f4'),(0,0),.8)>.05,s.T,1).astype('f4')
        s.tope=np.zeros((h,w),'u1'); cv2.fillPoly(s.tope,[((np.array([(622,660),(640,662),(690,725),(762,762),(772,812),(700,880),(664,880),(655,795),(625,705)])/2+[360-x0,680-y0])).astype(np.int32)],1)
        a=np.radians(-38); g=s.G@np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]); p=g@A.T+C-[x0,y0]; gir=cv2.remap(base,p[...,0].astype('f4'),p[...,1].astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); kt=cv2.GaussianBlur(cv2.dilate(s.tope,np.ones((9,9),'u1')).astype('f4'),(0,0),2)[...,None]; b2=(base*(1-kt)+gir*kt).astype('u1'); s.W=((b2/255.)**(1/.45)).astype('f4'); s.k=cv2.GaussianBlur((s.r<1.30).astype('f4'),(0,0),1.2)*(1-cv2.GaussianBlur(cv2.dilate(s.tope,np.ones((3,3),'u1')).astype('f4'),(0,0),1.)); s.c=c
        sh=cv2.GaussianBlur(np.roll(s.tope,(5,3),(0,1)).astype('f4'),(0,0),4); s.sh=1-.45*sh; s.sh0=s.sh
    def __call__(s,col,f,df=0):
        x0,y0,x1,y1=s.b; o=0; n=1 if abs(df)<.6 else 7
        for j in range(n):
            a=np.radians(f+df*(j/max(n-1,1)-.5)); g=s.G@np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); p=g@A.T+C-[x0,y0]; o=o+cv2.remap(s.W,p[...,0].astype('f4'),p[...,1].astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        o=np.maximum(o/n,0)*s.T[...,None]*s.sh[...,None]; w=(s.k*min(1,abs(f)/2.))[...,None]; r=col.copy(); r[y0:y1,x0:x1]=col[y0:y1,x0:x1]*(1-w)+o*w; return r
