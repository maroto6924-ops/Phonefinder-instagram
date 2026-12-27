"""Fotos fijas con la luz de los reels: python luz.py 0 1 2 …  (dejan DATOS/luz/<nombre>.jpg)"""
import sys,os; sys.argv=['x','nada','0','0','/dev/null']+sys.argv[1:]
os.environ.setdefault('GUION','guion-fotos-18-ene.py'); src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'noche.py')).read().split("if __name__=='__main__':")[0]; exec(src)
for a in sys.argv[5:]:
    k=int(a); os.makedirs(S+'luz',exist_ok=True); cv2.imwrite(f'{S}luz/{LS[k][0]}.jpg',frame(int((k+.5)*30)),[1,95]); print(LS[k][0],flush=True)
