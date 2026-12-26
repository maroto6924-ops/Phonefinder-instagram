import numpy as np,wave,os
R=48000; D=14.2; N=int(D*R); r=np.random.default_rng(7); t=np.arange(N)/R; T=lambda d:np.arange(int(d*R))/R
def bp(x,a,b): F=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/R); return np.fft.irfft(F/(1+(a/np.maximum(q,1))**4)/(1+(q/b)**4),len(x))
def pon(m,x,s,g=1.): i=int(s*R); n=min(len(x),N-i); m[i:i+n]+=x[:n]*g
def camp(f): u=T(1.3); return sum(a*np.sin(2*np.pi*f*q*u*(1+.0004*k)+k)*np.exp(-u*d) for k,(q,a,d) in enumerate([(1,.55,3.2),(1.007,.4,3.6),(2.71,.6,5.5),(2.735,.3,6),(5.15,.35,10),(8.3,.16,18)]))
A,B=camp(1010),camp(1215); golpe=bp(r.normal(size=int(.02*R))*np.exp(-T(.02)*350),1500,9000)*1.6
timbre=np.zeros(N); ON=[(0,1.15),(1.9,3.1),(3.7,4.9),(5.5,7.3),(7.65,9.75)]
for a,b in ON:
    k=a; i=0
    while k<b: pon(timbre,A if i%2 else B,k,.16*r.uniform(.8,1.15)); pon(timbre,golpe,k,.3); k+=1/23*r.uniform(.96,1.04); i+=1
timbre*=np.where(t>9.76,np.exp(-(t-9.76)*9),1)          # alguien descuelga: se corta
lejos=bp(timbre,350,900); medio=bp(timbre,250,2200)
def curva(P): return np.interp(t,[p[0] for p in P],[p[1] for p in P])
cl,cm,cc=curva([(0,2.3),(2.7,2.3),(3.0,1.1),(5.6,.5),(6,.2),(15,.2)]),curva([(0,.10),(2.7,.14),(3,.42),(4.3,.5),(4.6,.75),(5.7,.8),(6.1,.4),(15,.4)]),curva([(0,0),(5.6,.04),(6.1,1.15),(7.4,1.5),(8.2,1.7),(15,1.7)])
def sala(x,d,g,k): h=np.random.default_rng(k).normal(size=int(d*R))*np.exp(-T(d)*6.9/d); h=bp(h,200,4200); h/=np.sqrt((h**2).sum()); L=N+len(h); return x+g*np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(h,L),L)[:N]
ring=[sala(lejos*cl+medio*cm,1.5,.8,k)+sala(timbre*cc,.8,.28,k+9) for k in (1,2)]
m=np.zeros(N); amb=bp(r.normal(size=N),60,420); m+=amb/np.abs(amb).max()*.016; m+=.004*np.sin(2*np.pi*50*t)+.002*np.sin(2*np.pi*150*t)
def paso(s,g): u=T(.22); pon(m,np.sin(2*np.pi*(70*u-60*u*u))*np.exp(-u*22)*.5+bp(r.normal(size=len(u)),200,1800)*np.exp(-u*40)*.35,s,g)
for s,g in [(1.45,.35),(2.35,.4),(2.8,.5),(3.25,.4),(4.35,.5),(4.8,.4),(5.85,.55),(6.4,.4),(10.65,.6),(11.05,.45)]: paso(s,g)
def ropa(s,d,g): n=int(d*R); x=bp(r.normal(size=n),500,3800); pon(m,x/np.abs(x).max()*np.sin(np.pi*np.linspace(0,1,n))**2,s,g)
for s in (2.62,4.18,5.68,10.48): ropa(s,.34,.22)
def aire(s,d,g,a,b): n=int(d*R); x=bp(r.normal(size=n),a,b); e=np.sin(np.pi*np.linspace(0,1,n)**.8)**1.6; pon(m,x/np.abs(x).max()*e,s,g)
for s,d,g in [(8.3,.8,.09),(9.95,.42,.26),(10.75,.75,.17),(11.55,.45,.24),(12.2,.6,.2)]: aire(s,d,g,700,3600)
u=T(.09); clac=bp(r.normal(size=len(u)),600,5200)*np.exp(-u*75)+.5*np.sin(2*np.pi*310*u)*np.exp(-u*60); pon(m,clac,9.74,.75); pon(m,clac,9.85,.45)      # descuelgan
k=8.5; v=.12
while k<13.9:                                      # corazon
    for dk,g in ((0,1),(.17,.65)): u=T(.2); pon(m,np.sin(2*np.pi*(52*u-40*u*u))*np.exp(-u*17)*np.minimum(u*300,1),k+dk,v*g*1.7)
    k+=.82-.06*(k-8.5)*.9; v=min(v+.035,.32)
u=T(2.3); pon(m,(np.sin(2*np.pi*43*u)+.5*np.sin(2*np.pi*64.7*u)+.25*np.sin(2*np.pi*91*u))*np.exp(-u*1.6)*np.minimum(u*60,1),11.0,.34)     # la caja abierta
z=np.zeros(N); z2=t[(t>=9.9)&(t<11.0)]-9.9; z[(t>=9.9)&(t<11.0)]=np.sin(2*np.pi*38*z2)*(z2/1.1)**3*.14; m+=z
for a,b in [(12.80,12.92),(13.0,13.13),(13.72,13.98)]: n=int((b-a)*R); u=np.arange(n)/R; pon(m,(np.sign(np.sin(2*np.pi*100*u))*.10+bp(r.normal(size=n),2500,9000)*.08)*(r.random(n//600+1).repeat(600)[:n]>.35),a,.8)
u=T(1.03); tono=np.sin(2*np.pi*425*u)*((u%.36)<.2); tono=bp(tono+.02*r.normal(size=len(u)),350,2600); pon(m,tono,12.95,.13)                       # al otro lado, comunica
e=np.where(t>13.98,np.exp(-(t-13.98)*60),1.)
st=np.stack([(ring[k]*.62+sala(m,.7,.22,20+k))*e for k in (0,1)],1); st*=.9/np.abs(st).max()*1.5; st=np.tanh(st*1.05)*.80
with wave.open(os.environ['DATOS']+'/a.wav','wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((st*32767).astype('<i2').tobytes())
for a,b in [(0,1.1),(3,4.9),(6.1,9.7),(9.95,10.5),(11,12.8),(12.95,13.9)]: q=st[int(a*R):int(b*R)]; print(a,b,'dB',round(20*np.log10(np.sqrt((q**2).mean())),1))
