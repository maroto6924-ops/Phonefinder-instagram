"""Portadas de los reels del 18 al 24 de enero: GUION=guion-….py python portadas3.py A|B|C  (deja DATOS/portada-X.jpg)"""
import sys,os
q=sys.argv[1]; sys.argv=['x','nada']; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'noche.py')).read().split("if __name__=='__main__':")[0])
t,TXT=dict(A=(.75,[(0,99,['Uno de estos tres','miente.'],116,350,'b')]),B=(3.2,[(0,99,['Cuando apagas','la luz, hablan.'],132,360,'b')]),C=(3.9,[(0,99,['Acaba','de llegar.'],160,350,'b')]))[q]
cv2.imwrite(S+f'portada-{q}.jpg',frame(round(t*FPS)),[1,95])
