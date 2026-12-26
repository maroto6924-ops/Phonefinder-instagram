import sys,os; sys.argv=['x','nada','0','0','x']
src=open('marcar.py').read(); exec(src[:src.index("if __name__")])
# portada: el disco rojo a medio girar, con la pregunta encima
A=af(E2.sD*.9,0,E2.D,np.array([540.,1130.])); o=E2.pinta(A,0,None); o=o*(1-(np.clip((700-yy)/420,0,1)**1.0*.72)[...,None])
tx,_=texto(['¿Qué número','estamos marcando?'],98,'#f7efe5'); o=over(o,warp(tx,np.array([[.5,0,0],[0,.5,300.]])))
cv2.imwrite(S+'w/reel-portada.jpg',(o*VIG).clip(0,255).astype('u1'),[cv2.IMWRITE_JPEG_QUALITY,93])
