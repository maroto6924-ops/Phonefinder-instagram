DUR=21.8; GRANO=.45; AN=1900; M=950
FOTOS={'setB':(dict(brillo=.40,gan=1.,foco=1417,plano=True,er=15),None)}
CAL=(.60,.88,1.12); LUN=(1.42,1.02,.66); BGR_L=(1.7,1.0,.55); BGR_C=(.8,.95,1.05)
def hab(a,b,A=8): return lambda u:(A*abs(np.sin(2*np.pi*4.0*(u-a)))*(a<u<b),.007*np.sin(2*np.pi*2.0*(u-a))*(a<u<b))
W_=dict(f='setB',anch=2200,T=[(0,0,0,0)]); C_=dict(f='setB',anch=AN,col=LUN,acol=BGR_L,abre=1.55,I=.62,amb=3.2)
noche=dict(col=LUN,acol=BGR_L,abre=2.6,I=.34,amb=3.2); dia=dict(col=CAL,acol=BGR_C,abre=3.2,I=1.15,amb=14)
def cu(a,b,x,rx,pie,lx,h,z=.86,cy=1400,**k): return dict(C_,a=a,b=b,mesa=[(0,x),(b-a,x+8)],haz=[(0,M,cy+60)],luz=[(0,lx,-.34,.12),(b-a,lx*.85,-.34,.12)],cam=[(0,z,M,cy),(b-a,z*1.06,M,cy)],T=[(0,-.01,0,0),(b-a,.01,0,.02)],bote=h,rx=rx,pie=pie,**k)
G=lambda a,b,ta,tb,**k:cu(a,b,730,(-99,1340),1920,.30,hab(ta-a,tb-a),.80,1330,**k)      # gris de pared
L=lambda a,b,ta,tb,A=8,**k:cu(a,b,2420,(2105,2750),2160,-.28,hab(ta-a,tb-a,A),.88,1400,**k)   # candelero
R=lambda a,b,ta,tb,**k:cu(a,b,3400,(2755,9999),2050,.30,hab(ta-a,tb-a,10),.80,1450,**k)        # rojo
ESC=[
 dict(W_,**dia,a=0,b=2.05,mesa=[(0,1350),(2.05,1750)],haz=[(0,1100,1500)],luz=[(0,.1,-.55,.10)],cam=[(0,.60,1100,1030),(2.05,.62,1100,1060)]),
 dict(W_,**noche,a=2.05,b=3.6,mesa=[(0,1750),(1.55,2050)],haz=[(0,1100,1500)],luz=[(0,-.30,-.42,.10)],cam=[(0,.62,1100,1060),(1.55,.64,1100,1090)],sal=(800,0)),
 L(3.6,5.0,3.9,4.75,ent=(-800,0),sal=(-1500,0)),G(5.0,7.5,5.25,7.25,ent=(1200,0),sal=(1700,0)),R(7.5,9.0,7.75,8.8,ent=(-1200,0),sal=(-1700,0)),G(9.0,9.95,9.3,9.7,ent=(1200,0),sal=(1500,0)),
 L(9.95,11.3,10.2,11.0,ent=(-1200,0),sal=(-1500,0)),G(11.3,12.5,11.5,12.2,ent=(1200,0)),
 dict(W_,**noche,a=12.5,b=14.0,mesa=[(0,2050),(1.5,2000)],haz=[(0,1100,1500)],luz=[(0,-.30,-.42,.10)],cam=[(0,.60,1100,1030),(1.5,.61,1100,1045)]),
 L(14.0,15.35,14.25,15.1,5),
 cu(15.35,16.5,1730,(1370,2090),1950,-.26,lambda u:(5*abs(np.sin(2*np.pi*11*u))*(u<.95),0),1.0,1370,vib=lambda u:2.2 if u<.95 else 0),
 R(16.5,18.45,16.65,18.2,ent=(-1300,0)),
 dict(W_,**dia,a=18.45,b=21.8,mesa=[(0,1500),(3.35,2450)],haz=[(0,1100,1500)],luz=[(0,.1,-.55,.10)],cam=[(0,.62,1100,1060),(3.35,.60,1100,1030)])]
def luzI(t):
    v=1.
    for a,q in [(18.45,0),(18.72,.6),(18.77,.1),(18.83,1)]:
        if t>=a: v=q
    return v
_am=[(18.45,.12),(18.72,.7),(18.77,.2),(18.83,1)]
ESC[-1]['ambf']=lambda u:14*next((q for a,q in _am[::-1] if u+18.45>=a),.1); ESC[-1].pop('amb')
def susto(t): return 0.
sub=lambda a,b,x:(a,b,[x],70,1640)
TXT=[(0,2.0,['Cuando apagas','la luz…'],124,330,'b'),(2.35,3.5,['…hablan.'],150,380,'b'),sub(3.85,4.95,'—¿Se ha ido ya?'),(5.2,7.45,['—Sí. Mañana llega','uno nuevo.'],70,1590),sub(7.7,8.95,'—¿Y tiene disco?'),sub(9.25,9.9,'—No.'),sub(10.15,11.25,'—¿Y cable?'),sub(11.45,12.45,'—Tampoco.'),sub(14.2,15.3,'—Pobrecito.'),(15.4,16.4,['¡RING!'],190,280,'b'),sub(16.6,18.4,'—¡Calla, que vuelve!'),(19.4,21.8,['Mándaselo a quien','no suelta el suyo.'],108,330,'b')]
