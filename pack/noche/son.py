import numpy as np,wave,os
VOZ=os.environ['DATOS']+'/'
R=48000; D=30.5; N=int(D*R); r=np.random.default_rng(7); t=np.arange(N)/R; T=lambda d:np.arange(int(d*R))/R
def bp(x,a,b): F=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/R); return np.fft.irfft(F/(1+(a/np.maximum(q,1))**4)/(1+(q/b)**4),len(x))
def pon(m,x,s,g=1.): i=int(s*R); n=min(len(x),N-i); m[i:i+n]+=x[:n]*g
def camp(f): u=T(1.3); return sum(a*np.sin(2*np.pi*f*q*u*(1+.0004*k)+k)*np.exp(-u*d) for k,(q,a,d) in enumerate([(1,.55,3.2),(1.007,.4,3.6),(2.71,.6,5.5),(2.735,.3,6),(5.15,.35,10),(8.3,.16,18)]))
A,B=camp(1010),camp(1215); golpe=bp(r.normal(size=int(.02*R))*np.exp(-T(.02)*350),1500,9000)*1.6

def suena(tr,a_,b_,f=23.):
    m=np.zeros(N)
    for a,b in tr:
        k=a; i=0
        while k<b: pon(m,b_ if i%2 else a_,k,.16*r.uniform(.8,1.15)); pon(m,golpe,k,.3); k+=1/f*r.uniform(.96,1.04); i+=1
    return m
def curva(P): return np.interp(t,[p[0] for p in P],[p[1] for p in P])
def sala(x,d,g,k): h=np.random.default_rng(k).normal(size=int(d*R))*np.exp(-T(d)*6.9/d); h=bp(h,200,4200); h/=np.sqrt((h**2).sum()); L=N+len(h); return x+g*np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(h,L),L)[:N]
FIN=12.25
t1=suena([(0,1.25),(2.0,3.25),(4.0,5.25),(5.95,7.1),(7.9,9.6),(10.1,FIN)],A,B)*np.where(t>FIN,np.exp(-(t-FIN)*9),1)
cl,cm,cc=curva([(0,2.3),(4,1.9),(5.2,1.1),(7.9,.5),(8.3,.2),(31,.2)]),curva([(0,.12),(4,.22),(5.2,.45),(6.5,.55),(7.9,.8),(8.4,.4),(31,.4)]),curva([(0,.02),(7.9,.06),(8.3,1.1),(9.6,1.45),(10.4,1.7),(31,1.7)])
C1,C2=camp(760),camp(905); t2=suena([(19.05,21.98)],C1,C2,19.)*np.where(t>21.98,np.exp(-(t-21.98)*22),1); t2=np.tanh(t2*1.5)*1.0      # la caja: mas ronca
t3=suena([(29.75,30.5)],A,B)*np.minimum(1,np.maximum(0,(t-29.75)*3))
ring=[sala(bp(t1,350,900)*cl+bp(t1,250,2200)*cm+bp(t3,350,1100)*2.1,1.5,.8,k)+sala(t1*cc+t2*1.25,.8,.28,k+9) for k in (1,2)]
m=np.zeros(N); am=bp(r.normal(size=N),60,420); am=am/np.abs(am).max()*.016+.004*np.sin(2*np.pi*50*t)+.002*np.sin(2*np.pi*150*t); m+=am*curva([(0,1),(24,1),(24.2,.35),(28.4,.35),(28.5,.7),(31,.8)])
def paso(s,g): u=T(.22); pon(m,np.sin(2*np.pi*(70*u-60*u*u))*np.exp(-u*22)*.5+bp(r.normal(size=len(u)),200,1800)*np.exp(-u*40)*.35,s,g)
for s_,g in [(.95,.3),(1.5,.3),(2.1,.33),(2.65,.33),(3.2,.33),(3.75,.33),(4.4,.35),(5.05,.5),(5.5,.4),(6.55,.5),(8.1,.55),(8.6,.4),(13.75,.55),(14.1,.35),(19.1,.6),(19.45,.45)]: paso(s_,g)
def ropa(s,d,g): n=int(d*R); x=bp(r.normal(size=n),500,3800); pon(m,x/np.abs(x).max()*np.sin(np.pi*np.linspace(0,1,n))**2,s,g)
for s_ in (4.88,6.38,7.95,13.5,18.95): ropa(s_,.34,.22)
def aire(s,d,g,a,b): n=int(d*R); x=bp(r.normal(size=n),a,b); e=np.sin(np.pi*np.linspace(0,1,n)**.8)**1.6; pon(m,x/np.abs(x).max()*e,s,g)
for s_,d,g in [(10.7,.8,.09),(12.45,.42,.24),(13.0,.6,.15),(16.9,.5,.12),(22.12,.45,.30),(22.75,.8,.2),(23.6,.5,.12)]: aire(s_,d,g,700,3600)
u=T(.09); clac=bp(r.normal(size=len(u)),600,5200)*np.exp(-u*75)+.5*np.sin(2*np.pi*310*u)*np.exp(-u*60)
for s_,g in [(FIN-.01,.7),(FIN+.10,.4),(21.72,.8),(22.02,.95),(28.36,.95),(28.45,.5)]: pon(m,clac,s_,g)          # cuelga / enganches de la caja / cuelga
n=int(.34*R); u=np.arange(n)/R; ch=np.sin(2*np.pi*np.cumsum(330+190*np.sin(u*9)+60*np.sin(2*np.pi*23*u))/R); pon(m,bp(np.sign(ch)*(np.sin(2*np.pi*31*u)>-.2),500,3200)*np.sin(np.pi*u/.34),21.72,.16)      # bisagra
u=T(.35); pon(m,np.sin(2*np.pi*(95*u-70*u*u))*np.exp(-u*14),22.03,.6)
# disco: tiron con muelle y vuelta con diez golpes por segundo
def tic(g): u=T(.03); return (bp(r.normal(size=len(u)),1400,7000)*np.exp(-u*260)+.35*np.sin(2*np.pi*1900*u)*np.exp(-u*200))*g
for a,b,c,cif in [(.55,.88,1.38,3),(1.62,2.17,3.42,10),(3.66,4.10,5.02,7)]:
    a,b,c=[13.7+x for x in (a,b,c)]; n=int((b-a)*R); u=np.arange(n)/R; pon(m,bp(r.normal(size=n),900,4200)*np.sin(np.pi*u/(b-a))**.6*(.6+.4*np.sign(np.sin(2*np.pi*46*u))),a,.10)
    pon(m,clac,b-.01,.55); n=int((c-b)*R); u=np.arange(n)/R; pon(m,bp(r.normal(size=n),700,3000)*.5+.25*np.sin(2*np.pi*210*u)+.12*np.sin(2*np.pi*423*u),b,.10)
    for q in range(cif): pon(m,tic(1.),b+.06+(c-b-.12)*(q+.5)/cif,.75)
    pon(m,clac,c-.01,.6)
k=10.9; v=.10
while k<24.0:
    for dk,g in ((0,1),(.17,.65)): u=T(.2); pon(m,np.sin(2*np.pi*(52*u-40*u*u))*np.exp(-u*17)*np.minimum(u*300,1),k+dk,v*g*1.8)
    k+=max(.86-.03*(k-10.9),.5); v=min(v+.02,.30)
u=T(1.7); pon(m,(np.sin(2*np.pi*43*u)+.5*np.sin(2*np.pi*64.7*u)+.25*np.sin(2*np.pi*91*u))*np.exp(-u*1.7)*np.minimum(u*60,1),22.17,.42)
gr=curva([(13.7,0),(18.9,1),(19.1,.4),(21.4,.9),(22.0,0),(31,0)]); m+=gr*.05*(np.sin(2*np.pi*41*t)+.6*np.sin(2*np.pi*61.3*t+np.sin(t*2)))
for a,b in [(21.40,21.45),(21.55,21.67),(23.98,24.04),(24.16,24.2),(26.1,26.16),(28.35,28.41)]: n=int((b-a)*R); u=np.arange(n)/R; pon(m,(np.sign(np.sin(2*np.pi*100*u))*.10+bp(r.normal(size=n),2500,9000)*.08),a,.7)
# al otro lado
vz=np.zeros(N)
for f,s_ in (('v12',24.72),('v21',26.42)):
    w=wave.open(VOZ+f+'.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.; fr=w.getframerate(); x=np.interp(np.arange(int(len(x)*R/fr))/R,np.arange(len(x))/fr,x); x=bp(x,320,3300); x=np.tanh(x/np.abs(x).max()*2.4); pon(vz,x,s_,1.); print(f,round(s_,2),'-',round(s_+len(x)/R,2))
li=bp(r.normal(size=N),400,3200); li=li/li.std()*.012+(r.random(N)<9/R)*r.normal(size=N)*.5; li=bp(li,350,3300)*((t>24.35)&(t<28.38)); vz=vz+li
e=np.minimum(1,(D-t)*200)
st=np.stack([(ring[k]*.62+sala(m,.7,.22,20+k)+sala(vz*.74,.25,.12,30+k))*e for k in (0,1)],1); st*=.9/np.abs(st).max()*1.6; st=np.tanh(st*1.05)*.80
with wave.open(VOZ+'a.wav','wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((st*32767).astype('<i2').tobytes())
for n,a,b in [('mesa',0,4.9),('este es',8.3,12.2),('silencio',12.6,13.4),('disco',14.2,18.7),('caja',19.1,21.9),('abierta',22.3,23.9),('voz',24.7,28.2),('negro',28.6,29.6)]: q=st[int(a*R):int(b*R)]; print(n,'dB',round(20*np.log10(np.sqrt((q**2).mean())),1))
