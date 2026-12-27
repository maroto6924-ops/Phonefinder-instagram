# fotos fijas con la luz de los reels, sin texto: una por segundo
GRANO=.45; TXT=[]; Q=560; _p=dict(pad=(Q,320),brillo=.35,gan=1.); NEG=dict(pad=(Q,320),brillo=.12,gan=.95)
FOTOS={'setA':(dict(brillo=.45,gan=1.,foco=1417,plano=True,er=15),None),'setB':(dict(brillo=.40,gan=1.,foco=1417,plano=True,er=15),None),
 'vOsk1':(_p,None),'kjh61':(_p,None),'51to1':(_p,None),'51to4':(_p,None),'NWai1':(dict(_p,brillo=.1),None),'r2I71':(_p,None),'r2I72':(_p,None),'r2I74':(dict(brillo=.25,gan=1.),None),'2lAl2r':(dict(brillo=.25,gan=1.1,plano=False),None),'nAs01c':(NEG,None),'nAs02':(dict(NEG,brillo=.22,gan=.85),None)}
CAL=dict(col=(.58,.88,1.13),acol=(1.1,1.,.88),abre=2.6,I=1.25,amb=5); LUN=dict(col=(1.42,1.02,.66),acol=(1.7,1.0,.55),abre=1.7,I=.62,amb=3.2)
def pers(d,u): a=(d[...,1]+d[...,0]*.32)*26+.3; return np.clip(.5+1.6*np.sin(a*2*np.pi/2.2),.06,1).astype('f4')
SOL=dict(col=(.55,.88,1.14),acol=(1.2,1.,.8),abre=2.4,I=1.5,amb=2.2,gobo=pers)
def uno(f,z,cx,cy,luz=(-.30,-.36,.14),haz=None,**k): return dict(dict(f=f,haz=[(0,)+(haz or (cx,cy+120))],luz=[(0,)+luz],cam=[(0,z,cx,cy)],T=[(0,0,0,0)]),**k)
LS=[('caja-candelero',uno('setB',.62,950,1192,mesa=[(0,2150)],anch=1900,**CAL)),('vOsk',uno('vOsk1',.82,680,Q+642,**CAL)),('kjh6',uno('kjh61',.83,672,Q+736,**CAL)),('51to',uno('51to1',.88,675,Q+838,**CAL)),('NWai',uno('NWai1',.82,675,Q+485,**CAL)),
 ('r2I7',uno('r2I71',.86,690,Q+660,**CAL)),('r2I7-disco',uno('r2I71',1.45,700,Q+720,**CAL)),('auricular',uno('r2I74',1.12,680,860,**CAL)),('tapa',uno('2lAl2r',1.62,565,800,(.02,-.16,.08),(560,640),**dict(CAL,I=.85,abre=1.4,amb=1.5))),
 ('lm6a',uno('setB',.80,950,1390,mesa=[(0,2440)],anch=1900,**CAL)),('nAs0',uno('nAs01c',.92,650,Q+660,(-.30,-.40,.02),**SOL)),('escudo',uno('nAs02',1.75,690,Q+640,(-.20,-.34,.10),**dict(CAL,I=1.6))),('rojo',uno('setB',.80,950,1390,mesa=[(0,3400)],anch=1900,**LUN)),('gris',uno('setB',.80,950,1290,mesa=[(0,730)],anch=1900,**LUN)),('rejillas',uno('51to4',1.9,560,Q+1440,**CAL)),('mentiroso',uno('setA',.80,950,1390,(.05,-.42,.24),mesa=[(0,1780)],anch=1900,**dict(CAL,abre=1.7,amb=.8,I=1.6)))]
ESC=[dict(e,a=k,b=k+1) for k,(n,e) in enumerate(LS)]; DUR=len(LS)
def luzI(t): return 1.
def susto(t): return 0.
