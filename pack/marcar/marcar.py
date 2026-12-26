"""Reel «marcar 2027»: la camara entra por la tinta de cada numero y sale en el telefono siguiente; el disco gira sobre los numeros fijos."""
import cv2,numpy as np,json,sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
S=os.environ['DATOS']+'/'; W,H,FPS=1080,1920,30; AX=np.array([540.,930.]); T=15.3
cv2.setNumThreads(1); geo=json.load(open(S+'m/geo.json'))
hexc=lambda h:np.array([int(h[i:i+2],16) for i in(5,3,1)],'f4')
def ss(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def her(x,a,b,m0,m1): x=np.clip(x,0,1); return a*(2*x**3-3*x*x+1)+m0*(x**3-2*x*x+x)+b*(3*x*x-2*x**3)+m1*(x**3-x*x)
def af(s,ang,c,to):      # punto c de la escena -> pantalla 'to'
    a=np.radians(ang); M=s*np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); return np.c_[M,to-M@c]
def mul(A,B): return np.c_[A[:,:2]@B[:,:2],A[:,:2]@B[:,2]+A[:,2]]
def esc(A): return np.sqrt(abs(np.linalg.det(A[:,:2])))
def pir(im):
    L=[im]
    while min(L[-1].shape[:2])>24: L.append(cv2.pyrDown(L[-1]))
    return L
def warp(P,A,cub=False):
    s=esc(A); l=int(np.clip(np.floor(np.log2(1/max(s,1e-6))+.35),0,len(P)-1)); k=2**l
    B=mul(A,np.array([[k,0,(k-1)/2],[0,k,(k-1)/2]],float)) if l else A
    return cv2.warpAffine(P[l],B,(W,H),flags=cv2.INTER_CUBIC if cub and s>1.2 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
def over(dst,rgba):      # premultiplicado
    a=rgba[...,3:].astype('f4')/255; return dst*(1-a)+rgba[...,:3]
def premul(rgb,a): a=a.astype('f4'); return np.dstack([rgb.astype('f4')*(a[...,None]/255),a]).clip(0,255).astype('u1')
yy,xx=np.mgrid[0:H,0:W].astype('f4'); RAD=np.hypot((xx-540)/900,(yy-880)/1250); LUZ=np.clip(1-RAD,0,1)[...,None]**1.1
def fondo(c1,c2): return hexc(c1)*LUZ+hexc(c2)*(1-LUZ)
class Tinta:             # campo de distancias del numero: borde nitido a cualquier aumento
    def __init__(s,k,inv=None):
        g=geo[k]; up=np.load(S+f'm/{k}-up.npy'); n=up.shape[0]; Y,X=np.mgrid[0:n,0:n]; m=n/2
        den=np.hypot(X-m,Y-m)<g['rp']*8*.93
        q=cv2.morphologyEx(cv2.resize(up,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*(n//42)+1,)*2)); q=cv2.resize(cv2.GaussianBlur(q,(0,0),4),(n,n)); rel=up/q; lo=np.percentile(rel[den],1.5); ink=((rel<lo+(1-lo)*.5)&den).astype('u1')
        nn,et,st,ce=cv2.connectedComponentsWithStats(ink); d=[min(np.hypot(ce[i][0]-m,ce[i][1]-m)/m,9)*1.0-st[i][4]/ (n*n)*30 for i in range(1,nn)]; ink=(et==1+int(np.argmin(d))).astype('u1')
        sd=cv2.distanceTransform(ink,cv2.DIST_L2,5)-cv2.distanceTransform(1-ink,cv2.DIST_L2,5); s.sd=cv2.GaussianBlur(sd,(0,0),2.5)/8
        y,x=np.unravel_index(np.argmax(s.sd),sd.shape); s.r=float(s.sd.max()); s.L=np.array([[1/8,0,g['x0']+.0625-.5],[0,1/8,g['y0']+.0625-.5]]); s.q=s.L[:,:2]@[x,y]+s.L[:,2]
    def alfa(s,A):
        B=mul(A,s.L); k=esc(A); v=cv2.warpAffine(s.sd,B,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=-99); return np.clip(v*k+.5,0,1)[...,None]
STOP=dict(RUJF=[(114,143),(160,102),(190,115),(206,187),(196,200),(165,158)],l5YH=[(66,190),(112,122),(132,126),(203,245),(192,258),(156,220),(68,196)],EL2O=[(34,250),(34,213),(88,142),(110,150),(166,215),(162,240),(97,238),(46,252)],xpjh=[])
DEN=dict(RUJF=.10,l5YH=.24,EL2O=.10,xpjh=.12)   # margen dentro del agujero que se descarta
CON=dict(RUJF=(357,350,1.205),l5YH=(350,346,1.235),EL2O=(351,352,1.23),xpjh=(341,345,1.235))   # contorno real del disco (centro en vista de 700, radio)
CENT=dict(RUJF=(-5,-3),l5YH=(12,13),EL2O=None,xpjh=(10,2))
class Tel:
    U=460;n=1200
    def __init__(s,k,c1,c2,caja,py=0,luz=1.,sat=1.):
        g=geo[k]; s.k=k; im=cv2.imread(S+f'm/{k}.png').astype('f4'); al=cv2.imread(S+f'm/{k}-a.png',0)
        im=im+.55*(im-cv2.GaussianBlur(im,(0,0),1.6)); im=((im/255).clip(0,1)**(1/luz)*255); gr=im.mean(2,keepdims=True); im=(gr+(im-gr)*sat).clip(0,255)
        sol=(al>247).astype('u1'); _,lab=cv2.distanceTransformWithLabels(1-sol,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
        tab=np.zeros((lab.max()+1,3),'f4'); tab[lab[sol>0]]=im[sol>0]; kk=np.clip((255-al.astype('f4'))/255*1.4,0,1)[...,None]; im=im*(1-kk)+tab[lab]*kk
        s.im=im; s.P=pir(premul(im,al)); ys,xs=np.where(al>128); s.p=np.array([(xs.min()+xs.max())/2,(ys.min()+ys.max())/2+py]); s.F=min(caja[0]/np.ptp(xs),caja[1]/np.ptp(ys)); s.bb=(xs.min(),ys.min(),xs.max(),ys.max())
        sh=np.zeros((al.shape[0]//4+200,al.shape[1]//4+200),'u1'); q=cv2.resize(al,(al.shape[1]//4,al.shape[0]//4),interpolation=cv2.INTER_AREA); sh[100:100+q.shape[0],100:100+q.shape[1]]=q
        s.som=pir((cv2.GaussianBlur(sh,(0,0),16))); s.somA=np.array([[4,0,-400+26],[0,4,-400+80]],float); s.bg=fondo(c1,c2); s.dk=.42
        M=np.array(g['M']); s.c=np.array(g['c']); U,n=s.U,s.n; s.B=np.c_[M/U,s.c-M/U@[n/2,n/2]]; s.D=s.c; s.sD=870/(2*1.22*np.sqrt(abs(np.linalg.det(M)))); s.t=Tinta(k); s.disco(g)
    def disco(s,g):
        U,n=s.U,s.n; HR=np.array(g['H'])@np.array([[1/U,0,-n/2/U],[0,1/U,-n/2/U],[0,0,1]]); R=cv2.warpPerspective(s.im,HR,(n,n),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP).clip(0,255); g=dict(g,a=g['a2'],rh=g['rh2'])
        s.z=2.4; m=int(np.linalg.norm(np.array(g['M'])[:,0])*1.45*s.z); s.pn=2*m; s.PB=np.array([[1/s.z,0,s.c[0]-m/s.z],[0,1/s.z,s.c[1]-m/s.z]]); s.HP=np.linalg.inv(np.vstack([s.PB,[0,0,1]]))@HR
        def nue(P):   # del encaje antiguo (vista de 322 de centro) al nuevo
            q=(np.array(P,float).reshape(-1,2)/.92-350)/230; q=q@np.array(g['M']).T+s.c; q=np.c_[q,np.ones(len(q))]@np.linalg.inv(HR).T; return q[:,:2]/q[:,2:]
        s.aP=lambda im:pir(cv2.warpPerspective(im,s.HP,(s.pn,s.pn),flags=cv2.INTER_LINEAR)); Y,X=np.mgrid[0:n,0:n].astype('f4'); r=np.hypot(X-n/2,Y-n/2)/U
        a=np.array(g['a']); st=np.zeros((n,n),'u1')
        if STOP[s.k]: cv2.fillPoly(st,[nue(STOP[s.k]).astype(np.int32)],255)
        hol=np.zeros((n,n),'f4'); den=np.zeros((n,n),'f4')
        for q in a:
            d=np.hypot(X-n/2-U*np.cos(q),Y-n/2-U*np.sin(q))-g['rh']*U*1.02; hol=np.maximum(hol,np.clip(.5-d/3,0,1)); den=np.maximum(den,np.clip((-d-g['rh']*U*DEN[s.k])/10,0,1))
        # placa fija: numeros en su sitio y papel entre ellos
        lum=R.mean(2); w=(den>.95)*np.clip((lum-np.percentile(lum[den>0],35))/40,0,1); med=np.median(R[w>.9],0); bl=lambda z,q:cv2.GaussianBlur(z,(0,0),q)
        pap=(bl(R*w[...,None],24)+.004*med)/(bl(w,24)[...,None]+.004); dd=bl(den,3)[...,None]; s.placa=R*dd+pap*(1-dd)
        tx=R.copy(); fil=((st>0)|0).astype('u1'); fil=cv2.dilate(fil,np.ones((13,13),'u1'))
        if fil.any(): sm=cv2.inpaint(cv2.resize(tx.astype('u1'),(600,600)),cv2.resize(fil,(600,600),interpolation=cv2.INTER_NEAREST),9,cv2.INPAINT_TELEA); tx=np.where(fil[...,None]>0,cv2.resize(sm,(n,n)).astype('f4'),tx)
        hm=np.zeros((n,n),'u1')
        for q in a: cv2.circle(hm,(int(n/2+U*np.cos(q)),int(n/2+U*np.sin(q))),int(g['rh']*U*1.18),255,-1)
        hm=np.maximum(hm,fil*255); lim=cv2.resize(cv2.inpaint(cv2.resize(tx.clip(0,255).astype('u1'),(600,600)),cv2.resize(hm,(600,600),interpolation=cv2.INTER_NEAREST),7,cv2.INPAINT_TELEA),(n,n)).astype('f4')
        kk=np.minimum(1,1.13/np.maximum(r,.01)); lim=cv2.remap(lim,((X-n/2)*kk+n/2).astype('f4'),((Y-n/2)*kk+n/2).astype('f4'),cv2.INTER_LINEAR); ex=ss((r-1.10)/.05)[...,None]; tx=tx*(1-ex)+lim*ex
        an=((r>.77)&(r<1.18)&(hol<.01)).astype('f4')+1e-4; s.L=bl(tx*an[...,None],70)/bl(an,70)[...,None]+6
        s.det=np.dstack([tx/s.L,hol]); s.R=R
        ce=CENT[s.k]; s.cen=None
        cx,cy,rr=CON[s.k]; disc=np.clip((rr-np.hypot(X-n/2-(cx-350)*2,Y-n/2-(cy-350)*2)/U)*U/4,0,1)
        if ce is None: disc=disc*np.clip((r-.765)*U/4,0,1)
        else: s.cen=tuple(float(v) for v in nue([(322+ce[0],322+ce[1])])[0]); s.mc=np.clip((.75-r)*U/16,0,1)[...,None]
        s.disc=(disc*(1-cv2.GaussianBlur(st,(0,0),2)/255.)); s.a=a; stp={'RUJF':(150,150),'l5YH':(135,190),'EL2O':(105,200),'xpjh':(105,170)}[s.k]
        q=nue([stp])[0]-n/2; s.tope=np.arctan2(q[1],q[0])%(2*np.pi); s.giro=float(np.degrees((s.tope-a[g['i']])%(2*np.pi)))-10
    def dial(s,th):
        n=s.n; Mr=cv2.getRotationMatrix2D((n/2,n/2),-th,1); d=cv2.warpAffine(s.det,Mr,(n,n),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); rue=d[...,:3]*s.L
        if s.cen: rue=rue*(1-s.mc)+cv2.warpAffine(s.R,cv2.getRotationMatrix2D(s.cen,-th,1),(n,n),flags=cv2.INTER_LINEAR)*s.mc; 
        h=d[...,3:]; 
        if s.cen: h=h*(1-s.mc)
        sm=cv2.GaussianBlur(1-h,(0,0),9)[...,None] if h.ndim==3 else 0; sm=np.roll(sm,(8,5),(0,1)); pl=s.placa*(1-.38*np.clip(sm,0,1))
        return s.aP(premul((rue*(1-h)+pl*h).clip(0,255),s.disc*255))
    def pinta(s,A,t,dl=None):
        B=s.bg; k=cv2.warpAffine(s.som[0],mul(A,s.somA),(W,H),flags=cv2.INTER_LINEAR)[...,None].astype('f4')/255 if esc(A)>.12 else 0
        o=B*(1-s.dk*k); o=s.extra(o,A,t); o=over(o,warp(s.P,A,True))
        if dl is not None: o=over(o,warp(dl,mul(A,s.PB)))
        return o
    def extra(s,o,A,t): return o
def fuente(px,w=500):
    f=ImageFont.truetype(S+'m/bodoni.ttf',px)
    try: f.set_variation_by_axes([{'opsz':28,'wght':w}[q['name'].decode().lower().replace('optical size','opsz').replace('weight','wght')] if False else (w if q['maximum']>=700 else min(28,q['maximum'])) for q in f.get_variation_axes()])
    except Exception as e: pass
    return f
def texto(lin,px,col,w=500,al='center',ip=1.08):  # capa a 2x, premultiplicada; coordenadas de pantalla
    f=fuente(px*2,w); hh=int(px*2*ip*len(lin)+px); im=Image.new('L',(W*2,hh),0); d=ImageDraw.Draw(im)
    for i,l in enumerate(lin): d.text((W,int(px*.35+i*px*2*ip)),l,font=f,fill=255,anchor='ma')
    a=np.asarray(im); return pir(premul(np.ones(a.shape+(3,),'f4')*hexc(col),a)),hh/2
class Fin:
    def __init__(s):
        s.bg=fondo('#4a1420','#1f070c'); s.F=1.; s.p=AX.copy(); s.D=AX.copy(); s.sD=1.; s.it=[]; X=[186,422,658,894]; r=106; s.y=800
        for x,k,g in zip(X,['RUJF','l5YH','EL2O','xpjh'],[1.05,1.9,1.05,1.12]):
            t=Tinta(k); e=geo[k]; c=np.array([e['x0']+e['m'],e['y0']+e['m']],float); im=cv2.imread(S+f'm/{k}.png').astype('f4')*g; z=2*r/e['rp']/1.0; n=2*r*2+80
            A=np.array([[z,0,n/2-z*c[0]],[0,z,n/2-z*c[1]]]); sp=cv2.warpAffine(im,A,(n,n),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255); sp=cv2.GaussianBlur(sp,(0,0),2.2)
            v=cv2.warpAffine(t.sd,mul(A,t.L),(n,n),flags=cv2.INTER_LINEAR,borderValue=-99)*z; ia=np.clip(v+.5,0,1)[...,None]; tin=np.median(sp[ia[...,0]>.99],0); sp=sp*(1-ia)+tin*ia
            Y,Xx=np.mgrid[0:n,0:n]; d=np.hypot(Xx-n/2,Y-n/2); a=np.clip(r*2-d,0,1)*255
            s.it.append(dict(x=x,P=pir(premul(sp,a)),n=n,t=t,z=z/2,c=c))
        n=2*r*2+80; Y,Xx=np.mgrid[0:n,0:n]; d=np.hypot(Xx-n/2,Y-n/2); s.aro=pir(premul(np.ones((n,n,3),'f4')*hexc('#c9a27a'),np.clip(3.2-abs(d-r*2+4),0,1)*230)); s.n=n
        s.tx,_=texto(['¿En cuál lo','has pillado?'],124,'#f4ebe0'); s.t0=None
        i=s.it[1]; s.t=type('q',(),{})(); E=np.array([[i['z'],0,i['x']-i['z']*i['c'][0]],[0,i['z'],s.y-i['z']*i['c'][1]]]); s.t.q=E[:,:2]@i['t'].q+E[:,2]; s.t.r=i['t'].r*i['z']; s.t.alfa=lambda A:i['t'].alfa(mul(A,E))
    def pinta(s,A,t,dl=None):
        o=s.bg.copy()
        for j,i in enumerate(s.it):
            u=t-POP[j]; o=over(o,warp(s.aro,mul(A,np.array([[.5,0,i['x']-s.n/4],[0,.5,s.y-s.n/4]]))))
            if u<=0: continue
            k=.5*(1+.55*np.exp(-u*9)*np.cos(u*26)-np.exp(-u*30)*1.0); k=max(k,.02); f=min(1,u*18); q=warp(i['P'],mul(A,np.array([[k,0,i['x']-k*i['n']/2],[0,k,s.y-k*i['n']/2]])),False); o=over(o,(q*f) if f<1 else q)
        u=t-TXT
        if u>0:
            f=ss(u/.35); q=warp(s.tx,mul(A,np.array([[.5,0,0],[0,.5,1010+40*(1-f)]]))); o=over(o,q*f)
        return o
CREMA='#f1e7da'
E1=Tel('RUJF','#f7f0e6','#dccbb6',(800,980),py=-90/.8,luz=1.12,sat=1.08); E2=Tel('l5YH','#c4202f','#6d0b18',(920,1150),luz=1.3,sat=1.1); E3=Tel('EL2O','#dba23c','#a8691a',(880,1180),luz=1.1); E4=Tel('xpjh','#1f5654','#0b2a2b',(760,1330),luz=1.15); E5=None
POP=[11.15,11.4,11.65,11.95]; TXT=12.4; E5=Fin(); ESC=[E1,E2,E3,E4,E5]
# llegada, acercar(a,b), girar(a,b), volver hasta, zambullida
TI=[dict(A=0,p=(1.2,1.78),g=(1.2,1.7),v=2.02,z=2.12),dict(A=3.0,p=(3.3,3.95),g=(3.45,4.1),v=5.05,z=5.08),dict(A=6.0,p=(6.3,6.88),g=(6.42,6.88),v=7.18,z=7.28),dict(A=8.2,p=(8.5,9.1),g=(8.62,9.15),v=9.88,z=9.92),dict(A=10.85,p=(13.2,14.2),g=None,v=0,z=14.35)]
FINZ=[3.0,6.0,8.2,10.85,T]
TX1,_=texto(['¿Qué número','estamos marcando?'],98,'#2b1512')
def ex1(o,A,t):
    L=mul(np.linalg.inv(np.vstack([af(E1.F,0,E1.p,AX),[0,0,1]]))[:2],np.array([[.5,0,0],[0,.5,262]])); return over(o,warp(TX1,mul(A,L)))
E1.extra=ex1
G0,TA,R0=.30,.14,-16.
def cam(k,t):
    e,c=ESC[k],TI[k]; lF,lD=np.log2(e.F),np.log2(e.sD); u=t-c['A']; x=ss((t-c['p'][0])/(c['p'][1]-c['p'][0])); B=G0*np.exp(-u/TA); r=R0*np.exp(-u/TA)
    if k==4: lD=lF+.05
    l=lF-B+.05*min(u,.9)+(lD-lF-.045)*x; ctr=e.p+(e.D-e.p)*x*(1 if k<4 else 0)
    if t>c['z']:
        d=FINZ[k]-c['z']; y=(t-c['z'])/d; Z=np.log2(1150/e.t.r); l0=lD; l=her(y,l0,Z,.05*d,G0/TA*d); r=her(y,0,75.,0,-R0/TA*d); off=(e.t.q-(e.D if k<4 else e.p))*2**l0; ctr=e.t.q-off/2**l*(1-ss(y*1.5))
    return af(2**l,r,ctr,AX),l
def ang(k,t):
    if k==4: return 0
    c=TI[k]; g=ESC[k].giro
    if t<=c['g'][0] or t>=c['v']+.12: return 0
    if t<c['g'][1]: x=(t-c['g'][0])/(c['g'][1]-c['g'][0]); return g*(ss(x)*.6+x*.4)
    if t<c['v']: return g*(1-min(1,(t-c['g'][1]-.03)/(c['v']-c['g'][1]-.03)) if t>c['g'][1]+.03 else 1)
    u=t-c['v']; return 2.2*np.sin(u*80)*np.exp(-u*30)
_c={}
def dl(k,t):
    a=round(ang(k,t),1)
    if abs(a)<.05: return None
    if (k,a) not in _c:
        if len(_c)>6: _c.clear()
        _c[(k,a)]=ESC[k].dial(a)
    return _c[(k,a)]
def sub(t):
    k=max(i for i in range(5) if t>=TI[i]['A']); A,l=cam(k,t); e=ESC[k]; s=2**l; o=e.pinta(A,t,dl(k,t))
    if t>TI[k]['z']:
        m=ss((l-np.log2(e.sD)-.25)/1.6)
        if m>0:
            al=e.t.alfa(A); n=(k+1)%5; tn=FINZ[k] if n else 0; N=ESC[n]; sF=N.F*2**-G0; Z=1150/e.t.r
            # la escena siguiente vive dentro del trazo
            lz=A; rA=np.degrees(np.arctan2(A[1,0],A[0,0])); P=af(sF/Z,R0-75.,N.p,e.t.q); q=N.pinta(mul(A,P),0 if n==0 else tn,None); 
            tin=hexc('#120a08'); q=q*m+tin*(1-m); o=o*(1-al)+q*al
    return o
VIG=(1-.16*np.clip(RAD-.55,0,1)**1.5)[...,None]
def frame(i,nmax=20):
    t=i/FPS; k=max(j for j in range(5) if t>=TI[j]['A']); v=abs(cam(k,min(t+.5/FPS,FINZ[k]-1e-4))[1]-cam(k,t)[1])*2; a=abs(ang(k,t+.5/FPS)-ang(k,t))*2
    n=int(np.clip(max(2 if v>.002 else 1,np.ceil(v*48),np.ceil(a/2.2)),1,nmax)); f=np.zeros((H,W,3),'f4')
    for j in range(n): f+=sub(min(t+(j+.5)/n*.55/FPS,T-1e-4) if n>1 else t)
    f=f/n*VIG; f+=np.random.default_rng(i%7).normal(0,1.6,(H,W,1)).astype('f4'); return f.clip(0,255).astype('u1')
if __name__=='__main__':
    m=sys.argv[1]
    if m=='tinta':
        L=[]
        for k in geo:
            t=Tinta(k); up=np.load(S+f'm/{k}-up.npy'); v=cv2.cvtColor(up.clip(0,255).astype('u1'),cv2.COLOR_GRAY2BGR); v[abs(t.sd)<.12]=(0,0,255); L.append(cv2.resize(v,(500,500),interpolation=cv2.INTER_AREA))
        im=cv2.imread(S+'m/EL2O.png').astype('f4'); a=cv2.imread(S+'m/EL2O-a.png',0)[...,None]/255.; L.append(cv2.resize((im*a+np.array([0,200,0])*(1-a)).astype('u1'),(375,500),interpolation=cv2.INTER_AREA)); cv2.imwrite(sys.argv[2],np.hstack(L))
    elif m=='ver':
        L=[]
        for t in map(float,sys.argv[3:]): L.append(cv2.resize(frame(round(t*FPS)),(360,640),interpolation=cv2.INTER_AREA)); cv2.putText(L[-1],f'{t:.2f}',(8,630),0,.6,(0,255,255),2)
        c=8; L+= [L[0]*0]*(-len(L)%c); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)]))
    elif m=='foto': cv2.imwrite(sys.argv[2],frame(round(float(sys.argv[3])*FPS)))
    else:
        a,b,sal=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','10','-pix_fmt','yuv420p',sal],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
