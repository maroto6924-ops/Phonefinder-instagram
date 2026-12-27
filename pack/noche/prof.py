import sys,glob,os,cv2,numpy as np,onnxruntime as ort
S=os.environ['DATOS']+'/'; O=os.environ['ORIGINALES']+'/'; sys.argv=['r','x',os.environ['MODELOS']]; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image; import recorte
L=os.environ['FOTOS'].split() if 'FOTOS' in os.environ else ['2lAl/3','nxxI/1','mJWS/1','lm6a/4','2lAl/4','2lAl/1','S868/1','R5Ru/1','Mn47/1','aBiA/1']; o=ort.SessionOptions(); o.intra_op_num_threads=4
s=ort.InferenceSession(S+'da.onnx',o); i=s.get_inputs()[0]; print(i.name,i.shape,[x.name for x in s.get_outputs()]); T=[]
for f in L:
    k,n=f.split('/'); im=Image.open(glob.glob(O+f'pf-{k}*/{n}.jpg')[0]).convert('RGB'); im=recorte.ampliar(im) if im.width<900 else im; a=np.asarray(im); h,w=a.shape[:2]
    q=518; x=cv2.resize(a,(q,q),interpolation=cv2.INTER_AREA).astype('f4')/255; x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('f4')
    d=s.run(None,{i.name:x})[0].squeeze(); d=(d-d.min())/np.ptp(d); d=cv2.resize(d,(w,h),interpolation=cv2.INTER_CUBIC); m=recorte.mascara(im)
    b=f'{k}{n}'; im.save(S+b+'.png'); np.save(S+b+'-d.npy',d.astype('f4'))
    if b=='2lAl1':   # el recorte automatico se come la tapa: contorno a mano
        p=np.array([(66,133),(80,131),(310,134),(320,138),(344,216),(343,228),(357,234),(364,262),(374,362),(330,409),(196,409),(56,405),(4,352),(5,330),(21,298),(33,236),(45,224),(46,212)],float)*3.6
        m=np.zeros((h,w),'u1'); cv2.fillPoly(m,[p.astype(np.int32)],255); m=cv2.GaussianBlur(m,(0,0),2.2).astype('f4')/255
    cv2.imwrite(S+b+'-m.png',(m*255).astype('u1')); print(b,w,h,flush=True)
    r=lambda z:cv2.resize(z,(int(500*w/h),500)); T.append(np.hstack([r(a[...,::-1]),cv2.applyColorMap((r(d)*255).clip(0,255).astype('u1'),cv2.COLORMAP_INFERNO),cv2.cvtColor((r(m.astype('f4'))*255).clip(0,255).astype('u1'),cv2.COLOR_GRAY2BGR)]))
W=max(t.shape[1] for t in T); T=[cv2.copyMakeBorder(t,0,0,0,W-t.shape[1],cv2.BORDER_CONSTANT) for t in T]; cv2.imwrite(S+'prof.png',np.vstack(T))
