"""Reel «3:07»: fotos reales de la coleccion iluminadas con una linterna (profundidad estimada, sombras, brillo) y camara en mano."""
import cv2,numpy as np,sys,os,subprocess,copy
from PIL import Image,ImageDraw,ImageFont
S=os.environ['DATOS']+'/'; W,H,FPS=1080,1920,30; cv2.setNumThreads(1)
ss=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1))
def inter(ks,t):        # ks: [(t, v...)] suavizado
    T=[k[0] for k in ks]; V=np.array([k[1:] for k in ks],float)
    if t<=T[0]: return V[0]
    for i in range(len(T)-1):
        if t<T[i+1]: return V[i]+(V[i+1]-V[i])*ss((t-T[i])/(T[i+1]-T[i]))
    return V[-1]
def ru(t,k,f):          # ruido suave de mano
    r=np.random.default_rng(k); p=r.uniform(0,6.28,5); return sum(np.sin(2*np.pi*f*q*t+p[i])/(1+i*.7) for i,q in enumerate((.37,.81,1.43,2.3,3.9)))/2.2
def relleno(v,m,it=60): # relleno armonico de v donde m=0
    v=v.astype('f4'); w=m.astype('f4'); pir=[(v*(w if v.ndim==2 else w[...,None]),w)]
    while min(pir[-1][1].shape)>4: a,b=pir[-1]; pir.append((cv2.pyrDown(a),cv2.pyrDown(b)))
    a,b=pir[-1]; e=lambda z:z if v.ndim==2 else z[...,None]; cur=a/e(np.maximum(b,1e-6))
    for a,b in pir[-2::-1]:
        cur=cv2.resize(cur,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_LINEAR); k=np.clip(b*1.0,0,1); cur=np.where(e(b)>1e-3,a/e(np.maximum(b,1e-3))*e(k)+cur*e(1-k),cur)
    return cur
from disco import Disco
ZN,ZF=.42,1.15; iz=lambda d:d*(1/ZN-1/ZF)+1/ZF
class Foto:
    def __init__(s,b,brillo=.35,gan=1.,sat=1.,pad=(0,0),fondo=1.,foco=None,plano=False,er=11):
        im=cv2.imread(S+b+'.png').astype('f4')/255; d=np.load(S+b+'-d.npy'); m=cv2.imread(S+b+'-m.png',0).astype('f4')/255; h,w=m.shape
        if pad!=(0,0):   # mas pared arriba y mas mesa abajo, en penumbra
            a,b=pad; im=np.vstack([np.repeat(cv2.GaussianBlur(im[:40],(0,0),12)[:1],a,0),im,im[::-1][1:b+1]]); m=np.vstack([np.zeros((a,w),'f4'),m,np.zeros((b,w),'f4')]); gr=(d[-1]-d[-120])/119; d=np.vstack([np.repeat(d[:1],a,0),d,d[-1]+gr*np.arange(1,b+1)[:,None]]).astype('f4'); h+=a+b
        s.w,s.h=w,h; s.f=foco or (w*1.05 if w<h else w*.85); s.br=brillo
        lin=np.where(im<=.04045,im/12.92,((im+.055)/1.055)**2.4).astype('f4'); lum=lin.mean(2); 
        ba=cv2.resize(relleno(cv2.resize(lum,(w//8,h//8),interpolation=cv2.INTER_AREA),(cv2.resize(m,(w//8,h//8),interpolation=cv2.INTER_AREA)<.05)),(w,h)); ba=cv2.GaussianBlur(ba,(0,0),60)
        if not plano: lin=lin/np.maximum(ba,.05)[...,None]**.55*.45**.55
        g=lin.mean(2,keepdims=True); s.lin=(g+(lin-g)*sat)*gan
        fg=(m>.9).astype('u1'); fg=cv2.erode(fg,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(er,er))); bg=(cv2.dilate((m>.03).astype('u1'),np.ones((19,19),'u1'))==0).astype('u1')
        _,lab=cv2.distanceTransformWithLabels(1-fg,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); i=np.zeros(lab.max()+1,int); fi=np.flatnonzero(fg); i[lab.ravel()[fi]]=fi; near=i[lab]
        fu=cv2.GaussianBlur(d.ravel()[near],(0,0),er*.6); kf=cv2.GaussianBlur(fg.astype('f4'),(0,0),er*.3); s.dF=(cv2.bilateralFilter(d.ravel()[near].astype('f4'),9,.04,4)*kf+fu*(1-kf)).astype('f4')
        _,l2=cv2.distanceTransformWithLabels(1-(m>.97).astype('u1'),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); f2=np.flatnonzero(m>.97); i2=np.zeros(l2.max()+1,int); i2[l2.ravel()[f2]]=f2; s.cF=np.where(m[...,None]>.97,s.lin,cv2.GaussianBlur(s.lin.reshape(-1,3)[i2[l2]].astype('f4'),(0,0),1.5)).astype('f4')
        q=4; sm=lambda z:cv2.resize(z,(w//q,h//q),interpolation=cv2.INTER_AREA); s.dB=cv2.resize(relleno(sm(d),sm(bg.astype('f4'))>.99),(w,h)); s.dB=np.where(bg>0,d,s.dB).astype('f4'); s.dB=cv2.GaussianBlur(s.dB,(0,0),3)
        tel=cv2.inpaint((np.clip(sm(s.lin),0,1)**.45*255).astype('u1'),(sm(bg.astype('f4'))<.99).astype('u1')*255,5,cv2.INPAINT_TELEA); tel=cv2.resize((tel/255.).astype('f4')**(1/.45),(w,h)); kb=cv2.GaussianBlur(bg.astype('f4'),(0,0),3)[...,None]; s.cB=(s.lin*kb+tel*(1-kb))*fondo*(np.array([.72,.9,1.05],'f4') if fondo<1 else 1)
        s.m=m; s.esc=2; w2,h2=w//2,h//2; r=lambda z:cv2.resize(z,(w2,h2),interpolation=cv2.INTER_AREA); s.m2=r(m); s.zF=1/iz(r(s.dF)); s.zB=1/iz(r(s.dB)); s.z=np.where(s.m2>.5,s.zF,s.zB).astype('f4'); s.w2,s.h2,s.f2=w2,h2,s.f/2
        s.v,s.u=np.mgrid[0:h2,0:w2].astype('f4'); s.PF,s.NF=s.geo(s.zF,3.); s.PB,s.NB=s.geo(s.zB,9.)
        s.vib=np.zeros((h,w),'f4'); s.giro=None; s.anch=1500; s.col=(.90,1.0,1.03); s.acol=(1.5,1.0,.62); s.gobo=None; s.cz=None
    def ventana(s,x0,x1):   # trozo de la mesa larga visto por la camara (se desplaza con ella)
        x0=int(np.clip(x0,0,s.w-(x1-x0)))//2*2; x1=x0+s.anch; v=copy.copy(s); a=slice(x0,x1); b=slice(x0//2,x1//2)
        for k in ('dF','dB','cF','cB','m','vib'): setattr(v,k,getattr(s,k)[:,a])
        for k in ('m2','zF','zB','z'): setattr(v,k,np.ascontiguousarray(getattr(s,k)[:,b]))
        v.w=x1-x0; v.w2=v.w//2; v.v,v.u=np.mgrid[0:v.h2,0:v.w2].astype('f4'); v.PF,v.NF=v.geo(v.zF,3.); v.PB,v.NB=v.geo(v.zB,9.); v.x0=x0; return v
    def geo(s,z,sg):
        z=z.astype('f4'); P=np.dstack([(s.u-s.w2/2)*z/s.f2,(s.v-s.h2/2)*z/s.f2,z]); zz=cv2.GaussianBlur(z,(0,0),sg); Q=np.dstack([(s.u-s.w2/2)*zz/s.f2,(s.v-s.h2/2)*zz/s.f2,zz])
        dx=cv2.Sobel(Q,cv2.CV_32F,1,0); dy=cv2.Sobel(Q,cv2.CV_32F,0,1); n=np.cross(dy,dx); n/=np.linalg.norm(n,axis=2,keepdims=True)+1e-9; n*=np.where((n*P).sum(2,keepdims=True)>0,-1,1); return P,n.astype('f4')
    def punto(s,u,v): 
        x,y=int(np.clip(u/2,0,s.w2-1)),int(np.clip(v/2,0,s.h2-1)); z=float(s.z[y,x]); return np.array([(u/2-s.w2/2)*z/s.f2,(v/2-s.h2/2)*z/s.f2,z])
    def luz(s,L,ob,I,abre=1.):
        L=np.array(L,'f4'); eje=(ob-L)/np.linalg.norm(ob-L); out=[]
        for P,N,fon in ((s.PF,s.NF,0),(s.PB,s.NB,1)):
            V=L-P; r=np.sqrt((V*V).sum(2)); V=V/r[...,None]; co=-(V*eje).sum(2); an=np.degrees(np.arccos(np.clip(co,-1,1)))/abre
            sp=np.exp(-(an/9.5)**2)*.62+np.exp(-(an/19)**4)*.36+np.exp(-(an/36)**2)*.05; sp*=1+.06*np.cos(an*1.1)*np.exp(-(an/14)**2)
            if s.gobo: sp=sp*s.gobo(-V)
            di=np.clip((N*V).sum(2),0,1); oc=np.zeros(r.shape,'f4'); n=26
            for k in range(1,n+1):
                t=(k/n)**1.5*.78; Q=P+(L-P)*t; z=np.maximum(Q[...,2],.05); x=Q[...,0]*s.f2/z+s.w2/2; y=Q[...,1]*s.f2/z+s.h2/2; b=cv2.remap(s.z,x.astype('f4'),y.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=9.)
                g=z-b; oc=np.maximum(oc,np.clip((g-.012-.02*t)/.012,0,1)*np.clip((.30-g)/.05,0,1))
            di[:4]=di[4]; di[-4:]=di[-5]; di=di if fon else .30+.70*di; oc=cv2.GaussianBlur(oc,(0,0),2.2 if fon else 1.4); E=I*sp*(di**.85)*(.7/r)**2*(1-oc*(.97 if fon else .62))
            if fon: spe=0*E
            else:
                Vc=-P/np.linalg.norm(P,axis=2,keepdims=True); Hh=V+Vc; Hh/=np.linalg.norm(Hh,axis=2,keepdims=True)+1e-9; nh=np.clip((N*Hh).sum(2),0,1); spe=(nh**70*1.2+nh**14*.12)*s.br*I*sp*(.7/r)**2*(1-oc)
            out+= [cv2.resize(E,(s.w,s.h)),cv2.resize(spe.astype('f4'),(s.w,s.h))]
        return out
    def capas(s,L,ob,I,abre,amb):
        s_cF=s.cF if s.giro is None else s.giro
        ef,sf,eb,_=s.luz(L,ob,I,abre); T=np.array(s.col,'f4'); A=np.array(s.acol,'f4')*amb
        return s_cF*(ef[...,None]*T+A)+sf[...,None]*T, s.cB*(eb[...,None]*T+A)
    def vista(s,cF,cB,zoom,cx,cy,T,rol,vb=0,bo=(0,0)):
        a=np.radians(rol); X=(XX-W/2)/zoom; Y=(YY-H/2)/zoom; x0=X*np.cos(a)+Y*np.sin(a)+cx; y0=-X*np.sin(a)+Y*np.cos(a)+cy; ref=iz(.55); o=[]
        if s.anch!=1500: q=60.; x0=q+np.abs(x0-q); x0=(s.w-q)-np.abs((s.w-q)-x0)      # en los barridos no se ve el final de la mesa
        for d in (s.dB,s.dF):
            x,y=x0.astype('f4'),y0.astype('f4')
            for _ in range(3):
                q=iz(cv2.remap(d,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)); dd=q-ref; x=(x0+s.f*T[0]*dd-(x0-s.w/2)*T[2]*dd).astype('f4'); y=(y0+s.f*T[1]*dd-(y0-s.h/2)*T[2]*dd).astype('f4')
            o.append((x,y))
        if vb: q=cv2.remap(s.vib,*o[0],cv2.INTER_LINEAR); o[0]=(o[0][0]+vb*q*2.6,o[0][1]+vb*q*1.3)
        B=cv2.remap(cB,*o[0],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); x,y=o[1]
        if vb: q=cv2.remap(s.vib,x,y,cv2.INTER_LINEAR); x=x+vb*(1.0+q*3.2); y=y+vb*.35*(1+q*2)
        if bo[0] or bo[1]: k=ss((x-s.rx[0])/40)*ss((s.rx[1]-x)/40); y=y+bo[0]*k; x=x+bo[1]*(s.pie-y)*k
        x=x.astype('f4');y=y.astype('f4'); m=cv2.remap(s.m,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[...,None]; F=cv2.remap(cF,x,y,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return B*(1-m)+np.maximum(F,0)*m
_rp=np.random.default_rng(3); PV=np.c_[_rp.uniform(-.16,.16,230),_rp.uniform(-.26,.26,230),_rp.uniform(.13,.62,230)]; PQ=_rp.uniform(0,6.28,(230,4)); PT_=_rp.lognormal(0,.6,230)
def polvo(o,t,L,ob,I,abre,dx,dy):
    L=np.array(L); eje=(ob-L)/np.linalg.norm(ob-L); P=PV+np.c_[.010*np.sin(.5*t+PQ[:,0])+.006*np.sin(1.3*t+PQ[:,1]),.012*np.sin(.4*t+PQ[:,2])-.004*t%.02,.01*np.sin(.3*t+PQ[:,3])]
    V=P-L; r=np.linalg.norm(V,axis=1); an=np.degrees(np.arccos(np.clip((V@eje)/r,-1,1)))/abre; e=(np.exp(-(an/9.5)**2)*.62+np.exp(-(an/19)**4)*.36)*I*np.minimum((.4/r)**2,4)*PT_; x=W/2+P[:,0]/P[:,2]*1500+dx; y=H/2+P[:,1]/P[:,2]*1500+dy; R=np.clip(1.1+abs(1/P[:,2]-1/.55)*2.3,1.2,13)
    for k in np.flatnonzero(e>.004):
        q=int(R[k]*2+3); xi,yi=int(x[k]),int(y[k])
        if q<xi<W-q and q<yi<H-q: g=np.hypot(*(np.mgrid[-q:q+1,-q:q+1]-np.array([y[k]-yi,x[k]-xi])[:,None,None])); o[yi-q:yi+q+1,xi-q:xi+q+1]+=(np.clip(R[k]+.7-g,0,1)*e[k]*.085/(1+.22*R[k]**2))[...,None]*np.array([.9,1,1.03],'f4')
    return o
YY,XX=np.mgrid[0:H,0:W].astype('f4'); VIG=(1-.45*np.clip(np.hypot((XX-540)/980,(YY-960)/1500),0,1)**2.2)[...,None]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),os.environ.get('GUION','guion.py'))).read())
def texto(ls,px=66,y0=1240,fu='sans'):
    f=ImageFont.truetype(S+('sans.ttf' if fu=='sans' else 'bodoni.ttf'),px)
    try:
        if fu!='sans': f.set_variation_by_axes([13 if b'ptical' in a['name'] else 520 for a in f.get_variation_axes()])
        else: f.set_variation_by_axes([100 if a['maximum']<=100 else 600 for a in f.get_variation_axes()])
    except Exception: pass
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im)
    for i,l in enumerate(ls): d.text((W/2,y0+i*px*(1.22 if fu=='sans' else 1.04)),l,font=f,fill=255,anchor='mm')
    a=np.asarray(im,'f4')/255; return a[...,None],cv2.GaussianBlur(a,(0,0),9)[...,None]
_f={};_t={}
def foto(k):
    if k not in _f: _f[k]=Foto(k,**FOTOS[k][0]); 
    if FOTOS[k][1] is not None:
        for (x,y,r) in FOTOS[k][1]: _f[k].vib=np.maximum(_f[k].vib,np.exp(-(np.hypot(*(np.mgrid[0:_f[k].h,0:_f[k].w][::-1]-np.array([x,y])[:,None,None]))/r)**4).astype('f4'))
    return _f[k]
def frame(i):
    t=i/FPS; e=next((e for e in ESC if e['a']<=t<e['b']),ESC[-1]); s=foto(e['f']); u=t-e['a']+e.get('u0',0); D=e['b']-e['a']+e.get('u0',0)
    if 'mesa' in e: s.anch=e.get('anch',1500); mx=float(inter(e['mesa'],u)[0]); s=s.ventana(mx-s.anch/2,mx+s.anch/2)
    ob=inter(e['haz'],u); ob=ob+np.array([ru(t,31,1.1)*16,ru(t,32,1.1)*14]); Lp=np.array(e['luzf'](u) if 'luzf' in e else inter(e['luz'],u))+np.array([ru(t,41,.9)*.012,ru(t,42,.9)*.01,0]); I=e.get('I',1.)*(e['If'](u) if 'If' in e else 1.)*luzI(t); Lp=Lp+susto(t)*np.array([.05,.03,0]); ob=ob+susto(t)*np.array([90,-70]); I*=1+.012*ru(t,43,3)
    s.col=e['colf'](u) if 'colf' in e else e.get('col',(.90,1.,1.03)); s.acol=e.get('acol',(1.5,1.,.62)); s.gobo=(lambda d:e['gobo'](d,u)) if 'gobo' in e else None
    if 'disco' in e:
        if not hasattr(s,'D'): s.D=Disco(s.cF)
        g0,g1=e['disco'](u),e['disco'](u+.5/FPS); s.giro=s.D(s.cF,g0,g1-g0) if g0>.05 else None
    pu=s.punto(*ob); cF,cB=s.capas(Lp,pu,I,e.get('abre',1.),.0045*(e['ambf'](u) if 'ambf' in e else e.get('amb',1.)))
    wi=0; bo=e['bote'](u) if 'bote' in e else (0,0); s.pie=e.get('pie',s.h); x0_=getattr(s,'x0',0) if 'mesa' in e else 0; s.rx=[q-x0_ for q in e.get('rx',(-9e9,9e9))]
    def cam(tt):
        u=tt-e['a']+e.get('u0',0); z,cx,cy=inter(e['cam'],u); T=np.array(inter(e['T'],u))+np.array([ru(tt,1,.8)*.0065,ru(tt,2,.8)*.006,ru(tt,3,.5)*.004]); dx=dy=0.
        if 'ent' in e and u<.2: q=(1-u/.2)**2.2; dx+=e['ent'][0]*q; dy+=e['ent'][1]*q
        if 'sal' in e and D-u<.16: q=(1-(D-u)/.16)**2.2; dx+=e['sal'][0]*q; dy+=e['sal'][1]*q
        dx+=susto(tt)*-46; dy+=susto(tt)*34
        if 'mesa' in e: M=lambda q:float(inter(e['mesa'],q)[0]); cx+=M(u)-s.anch/2-s.x0; T[0]+=(M(min(u+.12,D))-M(max(u-.12,0)))*0+(M(u)-e['mesa'][0][1])/s.f*0
        return z*(1+.004*ru(tt,4,.6)),cx+ru(tt,5,1.2)*9+dx,cy+ru(tt,6,1.2)*8+dy,T,ru(tt,7,.7)*.8
    c0,c1=cam(t),cam(min(t+.5/FPS,e['b']-1e-4)); v=np.hypot(c1[1]-c0[1],c1[2]-c0[2])*c0[0]; vb=e.get('vib',lambda u:0)(u); n=int(np.clip(np.ceil(v/10),2 if (vb or v>1.5) else 1,26)); o=0
    for j in range(n):
        q=cam(min(t+.5*j/n/FPS,e['b']-1e-4)); o=o+s.vista(cF,cB,*q,vb=vb*(1 if (j+i)%2 else -1),bo=bo)
    o=polvo(o/n,t,Lp,pu,I,e.get('abre',1.),-c0[1]*.0+ru(t,5,1.2)*-14,ru(t,6,1.2)*-12)
    if v<60: pass
    o=o*VIG*e.get('exp',2.6); o=np.maximum(o,0)
    b=cv2.resize(np.clip(o-.55,0,4),(W//8,H//8),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(b,(0,0),5)*.10+cv2.GaussianBlur(b,(0,0),16)*.10; o=o+cv2.resize(b,(W,H))+.0012
    r=np.random.default_rng(i); ln=cv2.GaussianBlur(r.normal(size=(H,W)).astype('f4'),(0,0),.75)*1.9; cn=cv2.resize(cv2.GaussianBlur(r.normal(size=(H//4,W//4,3)).astype('f4'),(0,0),.8),(W,H))*1.6
    o=o+(np.sqrt(np.maximum(o,0)*.0011+.0000055))[...]*(ln[...,None]+.55*cn)*globals().get('GRANO',1.); o=np.maximum(o,0); o=o*(1+o/9)/(1+o); o=np.where(o<=.0031308,o*12.92,1.055*np.power(np.maximum(o,1e-8),1/2.4)-.055)
    o=np.clip((o-.012)*1.02,0,1)*255
    for a,b,ls,*op in TXT:
        if a<=t<b:
            if tuple(ls) not in _t: _t[tuple(ls)]=texto(ls,*op)
            A,sh=_t[tuple(ls)]; k=min(1,(t-a)*FPS/2+.5) if a>0 else 1; o=o*(1-.55*k*np.clip(sh*1.5,0,1)); o=o*(1-A*k)+246*A*k
    return o.clip(0,255).astype('u1')
if __name__=='__main__':
    m=sys.argv[1]
    if m=='ver':
        L=[]
        for t in map(float,sys.argv[3:]): L.append(cv2.resize(frame(round(t*FPS)),(405,720),interpolation=cv2.INTER_AREA)); cv2.putText(L[-1],f'{t:.2f}',(6,712),0,.6,(0,255,255),2)
        cv2.imwrite(sys.argv[2],np.hstack(L))
    elif m=='foto': cv2.imwrite(sys.argv[2],frame(round(float(sys.argv[3])*FPS)))
    else:
        a,b,sal=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p',sal],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
