"""Sonido propio de los reels de la semana: python son3.py A|B|C  (deja sA.wav, sB.wav o sC.wav en DATOS)"""
import numpy as np,wave,os,sys
VOZ=os.environ['DATOS']+'/'; G=sys.argv[1]; D=dict(A=20.8,B=21.8,C=16.6)[G]
R=48000; N=int(D*R); r=np.random.default_rng(11); t=np.arange(N)/R; T=lambda d:np.arange(int(d*R))/R
def bp(x,a,b): F=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/R); return np.fft.irfft(F/(1+(a/np.maximum(q,1))**4)/(1+(q/b)**4),len(x))
def pon(m,x,s,g=1.): i=int(s*R); n=min(len(x),N-i); m[i:i+n]+=x[:max(n,0)]*g
def curva(P): return np.interp(t,[p[0] for p in P],[p[1] for p in P])
def sala(x,d,g,k): h=np.random.default_rng(k).normal(size=int(d*R))*np.exp(-T(d)*6.9/d); h=bp(h,200,4200); h/=np.sqrt((h**2).sum()); L=N+len(h); return x+g*np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(h,L),L)[:N]
def camp(f): u=T(1.3); return sum(a*np.sin(2*np.pi*f*q*u*(1+.0004*k)+k)*np.exp(-u*d) for k,(q,a,d) in enumerate([(1,.55,3.2),(1.007,.4,3.6),(2.71,.6,5.5),(2.735,.3,6),(5.15,.35,10),(8.3,.16,18)]))
golpe=bp(r.normal(size=int(.02*R))*np.exp(-T(.02)*350),1500,9000)*1.6
def suena(tr,a_,b_,f=23.):
    m=np.zeros(N)
    for a,b in tr:
        k=a; i=0
        while k<b: pon(m,b_ if i%2 else a_,k,.16*r.uniform(.8,1.15)); pon(m,golpe,k,.3); k+=1/f*r.uniform(.96,1.04); i+=1
    return m
def aire(s,d,g,a=700,b=3600): n=int(d*R); x=bp(r.normal(size=n),a,b); e=np.sin(np.pi*np.linspace(0,1,n)**.8)**1.6; pon(m,x/np.abs(x).max()*e,s,g)
def bum(s,g,f=52): u=T(1.3); pon(m,(np.sin(2*np.pi*(f*u-9*u*u))+.4*np.sin(2*np.pi*f*1.5*u))*np.exp(-u*3.2)*np.minimum(u*250,1),s,g); q=T(.05); pon(m,bp(r.normal(size=len(q)),150,2500)*np.exp(-q*90),s,g*.8)
def clic(s,g): u=T(.09); pon(m,bp(r.normal(size=len(u)),600,5200)*np.exp(-u*75)+.5*np.sin(2*np.pi*310*u)*np.exp(-u*60),s,g)
def zap(a,b,g): n=int((b-a)*R); u=np.arange(n)/R; pon(m,np.sign(np.sin(2*np.pi*100*u))*.12+bp(r.normal(size=n),2500,9000)*.09,a,g)
def paso(s,g): u=T(.22); pon(m,np.sin(2*np.pi*(70*u-60*u*u))*np.exp(-u*22)*.5+bp(r.normal(size=len(u)),200,1800)*np.exp(-u*40)*.35,s,g)
def nota(s,mi,g,d=1.6,am=.996):      # cuerda pulsada (Karplus-Strong)
    f=440*2**((mi-69)/12); p=int(R/f); x=bp(r.normal(size=max(p,64)),60,3200)[:p]; L=int(d*R); y=np.zeros(L); y[:p]=x/np.abs(x).max()
    for i in range(p,L,p): q=y[i-p:i]; w=am*.5*(q+np.roll(q,1)); y[i:i+p]=w[:min(p,L-i)]
    pon(mu,y*np.minimum(1,(d-T(d)[:L])*20),s,g)
def voz(f,s,g=1.,a=150,b=9000,sat=1.25,k=1.):
    w=wave.open(VOZ+f+'.wav'); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.; fr=w.getframerate()*k; x=np.interp(np.arange(int(len(x)*R/fr))/R,np.arange(len(x))/fr,x); act=np.where(np.abs(x)>.04*np.abs(x).max())[0]; x=x[max(act[0]-400,0):act[-1]+1500]; x=bp(x,a,b); x=np.tanh(x/np.abs(x).max()*sat); x/=np.sqrt((x**2)[np.abs(x)>.05].mean())/.30; pon(vz,x,s,g); print(f,s,round(s+len(x)/R,2))
m=np.zeros(N); mu=np.zeros(N); vz=np.zeros(N); an=np.zeros(N)
am=bp(r.normal(size=N),60,420); am=am/np.abs(am).max()
if G=='A':
    m+=am*.014+.006*np.sin(2*np.pi*50*t)+.003*np.sin(2*np.pi*150*t)
    e=curva([(0,.6),(2.8,.8),(10.6,1),(12.7,2),(12.8,0),(13.2,0),(13.3,1.2),(16,.8),(20,.9),(20.8,0)]); m+=e*.05*(np.sin(2*np.pi*43.65*t)+.7*np.sin(2*np.pi*65.4*t+np.sin(t*1.3))+.3*np.sin(2*np.pi*69.3*t)*(t>10.6))
    clic(.0,.6); bum(.02,.5)
    k=.6
    while k<12.6:       # chirrido de la lampara que se balancea
        n=int(.38*R); u=np.arange(n)/R; f=520+90*np.sin(u*8)+r.uniform(-25,25); x=np.sin(2*np.pi*np.cumsum(f+30*np.sin(2*np.pi*19*u))/R)*(np.sin(2*np.pi*27*u)>-.1); pon(m,bp(x,400,2600)*np.sin(np.pi*u/.38)**2,k,.05 if k<10.6 else .085); k+=1.31 if k<10.6 else .68
    for s_ in (2.72,5.62,8.22,10.5): aire(s_,.4,.24)
    for s_ in (2.8,5.7,8.3): bum(s_,.55)
    k=10.7
    while k<12.7: bum(k,.38,60); k+=max(.5-.1*(k-10.7),.26)
    zap(12.75,12.80,1.3); clic(12.86,.6); bum(13.25,1.15,46); zap(13.25,13.33,1.); clic(13.25,1.); aire(13.0,.26,.3)
    aire(15.7,.5,.2); zap(15.98,16.03,.8); clic(16.08,.4); bum(16.9,.45); aire(19.8,.35,.22); clic(20.05,.7); bum(20.1,.7)
    voz('s1b',3.1,.95); voz('s2',6.05,1.); voz('s3',8.65,.95)
if G=='B':
    m+=am*.012*curva([(0,1),(2,1),(2.1,.5),(18.4,.5),(18.8,1),(22,1)])
    gr=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*31*t)>.2)*(np.sin(2*np.pi*.85*t+.6)>.35); m+=bp(gr,3500,5200)*.013*((t>2.1)&(t<18.4))      # grillo
    clic(2.03,.9); clic(18.45,.9); zap(18.72,18.77,.6); bum(18.83,.25)
    for s_ in (4.88,7.38,8.88,9.85,11.18,13.9,16.4): aire(s_,.3,.17)
    for s_ in (17.1,17.55,18.0,18.35): paso(s_,.38+.12*(s_-17.1))
    C1,C2=camp(1180),camp(1420); an+=suena([(15.35,16.3)],C1,C2,22.)*np.where(t>16.3,np.exp(-(t-16.3)*16),1)
    pz=lambda s,n,g=.30:nota(s,n,g,.5,.975)       # pizzicato de comedia
    for s_,n_ in [(.15,57),(.55,60),(.95,64),(1.35,60),(2.35,52),(2.75,53),(3.15,52),(12.55,45),(12.95,48),(13.35,47),(13.7,45)]: pz(s_,n_)
    for s_,n_ in [(19.35,57),(19.7,60),(20.05,64),(20.4,69),(20.75,64),(21.1,69)]: pz(s_,n_,.34)
    pon(an,camp(1180),21.1,.16)
    voz('l1b',3.85,.9); voz('l2',5.27,1.); voz('l3',7.78,.95); voz('l4',9.3,1.); voz('l5b',10.12,.95); voz('l6',11.5,1.); voz('l7b',14.2,.9); voz('l8',16.68,1.05)
if G=='C':
    m+=am*.012; aire(.05,2.3,.10,300,1800); clic(2.5,.35); aire(2.3,.4,.18); aire(4.85,.35,.15); aire(6.85,.35,.15); aire(12.0,.4,.16)
    for b,ac in [(2.5,(45,52,57,60,64)),(4.6,(41,53,57,60,65)),(12.2,(45,52,57,60,64)),(14.3,(43,50,55,59,62)),(15.7,(45,57,60,64,69))]:
        for i,n_ in enumerate(ac): nota(b+i*.21,n_,.30-.02*i,2.4)
    for i,n_ in enumerate((64,62,60)): nota(3.65+i*.32,n_,.2,1.5)
    for i,n_ in enumerate((60,62,64,67)): nota(13.3+i*.24,n_,.2,1.5)
    nota(6.2,65,.2)
    for i in range(3): nota(.5+i*.62,(57,64,60)[i],.18,1.8)
    A,B=camp(890),camp(1080); an+=suena([(7.0,7.95),(8.45,9.24)],A,B)*np.where(t>9.25,np.exp(-(t-9.25)*18),1)
    clic(9.24,.9); clic(9.33,.45); aire(9.3,.6,.13); aire(10.35,.35,.15)
    li=bp(r.normal(size=N),400,3200); m+=li/li.std()*.007*((t>10.5)&(t<12.2)); voz('p1',10.8,1.1,300,3400,2.2)
e=np.minimum(1,(D-t)*60); du=1-.62*np.clip(bp(np.abs(vz),0.1,6)*6,0,1)
st=np.stack([(sala(m,.7,.22,20+k)+sala(mu,1.2,.35,40+k)+sala(an*.85,1.1,.4,50+k))*du+sala(vz*.95,.30,.08,30+k) for k in (0,1)],1)*e[:,None]; st=np.nan_to_num(st)
q=np.sqrt((vz**2)[np.abs(vz)>.03].mean()); st=np.tanh(st*(.30/q)*1.15)*.85
with wave.open(VOZ+f's{G}.wav','wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((st*32767).astype('<i2').tobytes())
print(G,[round(20*np.log10(np.sqrt((st[i:i+R]**2).mean())+1e-9)) for i in range(0,N-R//2,R)],np.abs(st).max())
