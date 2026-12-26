import json,subprocess,sys,os
ev=[];a=lambda s,t,**k:ev.append(dict(s=s,t=t,**k))
TI=[(1.2,1.7,2.02,2.12,3.0,2),(3.45,4.1,5.05,5.08,6.0,10),(6.42,6.88,7.18,7.28,8.2,2),(8.62,9.15,9.88,9.92,10.85,7)]
for g0,g1,v,z,f,n in TI:
    k=g0
    while k<g1-.02: a('clic',k,f=1.5,g=.32); k+=.045
    a('clic',g1,f=.6,g=1.3); a('rueda',g1+.03,d=round(v-g1-.03,3),g=1.25)
    a('sube',z,d=f-z-.05,g=1.0); a('golpe',f-.05,g=1.0)
for i,(t,h) in enumerate(zip((11.15,11.4,11.65,11.95),(1046.5,1318.5,1568,2093))): a('nota',t,f=h,d=.1 if i<3 else .55,g=.8); a('bajo',t,f=65.4 if i<3 else 130.8,g=.8)
a('sube',14.35,d=.9,g=1.0)
for t,f in ((.0,65.4),(3.0,65.4),(6.0,77.8),(8.2,58.3),(10.85,65.4)): a('bajo',t,f=f,g=1.3)
subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sonido.py'),json.dumps(ev),'15.3','a.wav'],check=True)
