// Atajos para escribir los guiones de semanas/
export const T=(txt,x,y,tam,o={})=>({t:'titulo',txt,x,y,tam,...o}), X=(txt,x,y,tam=40,o={})=>({t:'texto',txt,x,y,tam,...o}), N=(txt,y,tam,o={})=>({t:'num',txt,x:540,y,tam,...o});
export const A=(foto,x,base,alto,o={})=>({t:'tel',foto,x,base,alto,...o}), F=(foto,zoom,fx,fy,o={})=>({t:'foto',foto,zoom,fx,fy,...o});
export const ESQ={sx:20,sw:60}, PIE={pie:.1,sx:22,sw:58};      // pieza vista en esquina / con un cordon que cuelga
export const web=(y,o={})=>X('phonefinder.es',72,y,44,{ent:'fundido',...o});
export const ABAJO='linear-gradient(180deg,rgba(23,11,11,0) 45%,rgba(23,11,11,.88) 78%)', ARRIBA='linear-gradient(180deg,rgba(23,11,11,.88) 12%,rgba(23,11,11,0) 48%)';
export const H=(archivo,l)=>({archivo,tipo:'historia',laminas:[l]});
export const g=(...s)=>[{s:'golpe',t:0},...s], clic=t=>({s:'clic',t}), rueda=(t=.15,d=.9)=>({s:'rueda',t,d}), timbre=(t=.05,d=.7)=>({s:'timbre',t,d});
