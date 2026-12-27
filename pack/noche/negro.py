"""Baquelita negra: baja los grises del telefono sin tocar los numeros blancos. python negro.py nAs01  ->  nAs01c"""
import cv2,numpy as np,os,shutil,sys
os.chdir(os.environ['DATOS'])
for b in sys.argv[1:]:
    i=cv2.imread(b+'.png').astype('f4')/255; m=cv2.GaussianBlur(cv2.imread(b+'-m.png',0).astype('f4')/255,(0,0),2)[...,None]; k=np.clip(i.max(2,keepdims=True),.001,1); j=np.clip(i*k**.9*1.15,0,1)
    cv2.imwrite(b+'c.png',((i*(1-m)+j*m)*255).astype('u1')); [shutil.copy(b+x,b+'c'+x) for x in ('-d.npy','-m.png')]
