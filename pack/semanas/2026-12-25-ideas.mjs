// Tres piezas sueltas a partir de la vigilancia de museos del 18 al 25 de diciembre de 2026
import {T,X,A,F,web,g,clic,rueda,timbre} from '../ayudas.mjs';
const C='#f5edea', PIE={pie:.1,sx:22,sw:58}, NADA={ent:'nada',deriva:0};
const HILO='polygon(0% 14%,26% 14%,26% 0%,100% 0%,100% 100%,0% 100%)';   // quita un hilo blanco suelto detras del Dialog rojo

/* ---------- 1. MUSEO DE NOCHE: cinco telefonos tocan «Jingle Bells» (1857, dominio publico), una nota cada uno ---------- */
const Q=.3, NOTA={C:1046.5,D:1174.66,E:1318.51,F:1396.91,G:1567.98};
const MEL=[['E',0],['E',1],['E',2],['E',4],['E',5],['E',6],['E',8],['G',9],['C',10],['D',11.5],['E',12],['F',16],['F',17],['F',18],['F',19.5],['F',20],['E',21],['E',22],['E',23],['E',23.5],['G',24],['G',25],['F',26],['D',27],['C',28]];
const BAJO=[130.81,130.81,130.81,130.81,87.31,130.81,98,130.81];
const LARGA=new Set([2,6,12,28]), CORTA=new Set([11.5,19.5,23,23.5]);
const musica=(a,b)=>[...MEL.filter(([,t])=>t>=a&&t<b).map(([n,t])=>({s:'nota',t:(t-a)*Q,f:NOTA[n],d:LARGA.has(t)?.32:CORTA.has(t)?.05:.14})),
 ...Array.from({length:Math.min(b,29)-a},(_,i)=>({s:'cascabel',t:i*Q})),...Array.from({length:Math.min(b,29)-a},(_,i)=>i+a).filter(t=>t%2===0).map(t=>({s:'bajo',t:(t-a)*Q,f:BAJO[t>>2]*(t%4?.75:1)}))];
const toca=(n,a,b)=>MEL.filter(([m,t])=>(!n||m===n)&&t>=a&&t<b).map(([,t])=>(t-a)*Q);
const tablas=[{t:'bloque',x:0,y:1090,w:1080,h:16,color:'#4a261c'},{t:'bloque',x:0,y:1106,w:1080,h:10,color:'#1c0c09'},{t:'bloque',x:0,y:1590,w:1080,h:16,color:'#4a261c'},{t:'bloque',x:0,y:1606,w:1080,h:10,color:'#1c0c09'}];
// quien toca cada nota: C el 50AL con su caja de timbres, D el de pared, E el rojo, F el de manivela, G el blanco
const sala=q=>[...tablas,A('RUJF/1',545,1070,350,{...NADA,sombra:0,...q('D')}),A('huEk/1',190,1096,250,{...NADA,...q('G')}),A('unqO/2',885,1096,235,{...NADA,clip:HILO,...q('E')}),A('iBNg/1',290,1596,430,{...NADA,...q('C')}),A('cPLg/1',770,1626,450,{...NADA,...PIE,pie:.07,...q('F')})];
const luces=o=>({t:'luces',y:632,cae:48,n:10,...o}), nieve=(t0=0,o={})=>({t:'nieve',n:60,t0,...o});
const uno=(a,b,fondo,foto,n,alto,o={},extra=[])=>({dur:(b-a)*Q,fondo,suelo:1400,son:musica(a,b),capas:[luces({y:240,cae:80,toca:toca(null,a,b)}),A(foto,540,1500,alto,{...NADA,deriva:.03,toca:toca(n,a,b),sil:.35,...o}),nieve(a*Q),...extra]});
const museo={archivo:'1-museo-de-noche/reel',tipo:'reel',escenas:[
 {dur:1.0,fondo:'cafe',suelo:2100,son:g(),capas:[T('Apagamos\nla luz…',72,260,176,{ent:'nada'}),...sala(()=>({}))]},
 {dur:1.2,fondo:'negro',suelo:2100,son:[{s:'clic',t:0,g:1.6}],capas:[T('Apagamos\nla luz…',72,260,176,{ent:'nada'}),...sala(()=>({sil:.86}))]},
 {dur:1.6,fondo:'negro',suelo:2100,son:[timbre(.1,.85)],capas:[T('…y uno\nllama.',72,260,176),...sala(n=>n==='F'?{toca:[.1,.25,.4,.55,.7,.85],sil:.86}:{sil:.86})]},
 {dur:16*Q,fondo:'negro',suelo:2100,son:musica(0,16),capas:[luces({toca:toca(null,0,16)}),...sala(n=>({toca:toca(n,0,16),sil:.8})),nieve(0),T('¿Reconoces\nla canción?',72,260,160)]},
 uno(16,21,'negro','cPLg/3','F',980), uno(21,24,'cafe','unqO/2','E',720,{clip:HILO,sx:36,sw:60}), uno(24,26,'vino','huEk/1','G',760), uno(26,27,'negro','cPLg/1','F',980,PIE), uno(27,28,'cafe','RUJF/1','D',900,{sombra:0}),
 {dur:3.0,fondo:'vino',suelo:2100,son:[...musica(28,32),{s:'nota',t:.0,f:NOTA.C/2,d:.3,g:.7},timbre(1.3,.7)],capas:[luces({enc:0}),...sala(()=>({})),nieve(28*Q),T('Felices\nfiestas.',72,250,170)]}]};
const portada={archivo:'1-museo-de-noche/reel-portada',tipo:'historia',laminas:[{fondo:'cafe',suelo:2100,capas:[luces({enc:0}),...sala(()=>({})),nieve(3),T('¿Reconoces\nla canción?',72,260,160)]}]};

/* ---------- 2. LOS QUE ESTAN LEJOS: carrusel con un solo cable que lo cruza entero ---------- */
const cable=(d,color,o={})=>({t:'cable',d,color,grosor:13,...o});
// «TE QUIERO» en morse, en dos renglones. u = unidad
const morse=(cod,x,y,u)=>{let d=[];cod.split(' ').forEach((l,i)=>{if(i)x+=2*u;[...l].forEach(s=>{const w=s==='-'?3*u:u;d.push(`M${x} ${y}H${x+w}`);x+=w+u})});return d};
const onda=(x0,x1,y)=>{let d=`M-20 ${y} H${x0}`;const n=15,p=(x1-x0)/n;for(let i=0;i<n;i++){const h=[30,70,130,60,190,250,120,300,170,260,110,200,80,120,40][i]*(i%2?1:-1);d+=` C${x0+p*(i+.35)} ${y+h*1.25} ${x0+p*(i+.65)} ${y+h*1.25} ${x0+p*(i+1)} ${y}`}return d+' H1100'};
const lejos={archivo:'2-los-que-estan-lejos/carrusel',tipo:'carrusel',laminas:[
 {fondo:'vino',suelo:1130,capas:[cable('M430 1080 C700 1290 820 1290 900 1180 S1010 1000 1100 1000','crema'),T('Este año,\nalguien\nestá lejos.',72,110,176),A('huEk/1',390,1240,500)]},
 {fondo:'crema',plano:true,capas:[T('Antes, una\ncarta tardaba\ndías.',72,110,156),cable('M-20 1000 H190 V760 H890 V1240 H190 V1000 M190 760 L540 1040 L890 760 M890 820 H1100','vino')]},
 {fondo:'topo',plano:true,capas:[T('Un telegrama,\npocas palabras.',72,110,140),cable('M-20 820 H24','vino'),cable([...morse('- .',84,820,15),...morse('--.- ..- .. . .-. ---',84,1000,15)],'vino',{grosor:28,punta:'butt'}),cable('M1005 1000 H1100','vino')]},
 {fondo:'cafe',plano:true,capas:[T('El teléfono\ntrajo la voz.',72,110,164),cable(onda(90,990,1000),'crema')]},
 {fondo:'crema',suelo:1130,capas:[cable('M-20 1000 C110 1000 60 1290 240 1290 S420 1190 520 1170','vino'),T('Y al otro\nlado, alguien\ncontesta.',72,110,164),A('TmWq/1',600,1240,520,{sx:36,sw:60})]},
 {fondo:'vino',suelo:1150,capas:[T('Llámale\nhoy.',72,110,270),X('Y mándale esto a quien tengas lejos.',72,720,48),cable('M250 1180 C400 1290 680 1290 860 1180','crema'),A('huEk/1',250,1210,290),A('TmWq/1',840,1210,270),web(1330)]}]};

/* ---------- 3. COMENTA ROJO ---------- */
const rojo={archivo:'3-comenta-rojo/reel',tipo:'reel',portada:6.4,escenas:[
 {dur:2.0,fondo:'crema',suelo:1400,son:g(timbre(.1,.6)),capas:[T('¿Lo tendrías\nen casa?',72,260,180,{ent:'nada'}),A('unqO/2',500,1540,760,{ent:'sube',clip:HILO,sx:36,sw:60})]},
 {dur:1.0,fondo:'cafe',son:g(rueda(.1,.7)),capas:[F('unqO/1',2.7,.3,.6,{deriva:.05})]},
 {dur:1.0,fondo:'cafe',son:g(clic(.2)),capas:[F('unqO/3',1.12,.45,.42,{deriva:.06})]},
 {dur:1.0,fondo:'cafe',son:g(clic(.2)),capas:[F('unqO/4',1.15,.55,.55,{deriva:.06})]},
 {dur:3.0,fondo:'crema',suelo:1400,son:g(clic(.3),clic(.45),clic(.6),clic(.75),timbre(1.2,.7)),capas:[T('Comenta',72,250,150),...[...'ROJO'].map((l,i)=>T(l,[180,437,648,893][i],385,375,{al:'center',color:'rojo',en:.3+i*.15})),A('unqO/2',500,1540,690,{ent:'sube',clip:HILO,sx:36,sw:60})]}]};

const textos={
'1-museo-de-noche':`REEL · mejor mañana, sábado 26, sobre las 20:30
Portada: reel-portada.jpg
Este ya lleva su música dentro: no le pongas canción encima.

TEXTO PARA COPIAR
¿Qué hacen los teléfonos antiguos cuando apagamos la luz? Cantar.

Cada teléfono toca una nota: el candelero con su caja de timbres, el de pared, el Ericsson Dialog rojo, el Ericsson de manivela y el Ericsson blanco de baquelita.

¿Has reconocido la canción? Dila en comentarios y mándaselo a quien la cante fatal.

Los timbres de la melodía están recreados.

#telefonosantiguos #navidad #felicesfiestas #ericsson #vintage`,
'2-los-que-estan-lejos':`CARRUSEL · antes de Reyes. Buen momento: domingo 27, sobre las 12:00
Sube las 6 fotos en orden (carrusel-1 a carrusel-6), en formato vertical completo: el cable pasa de una a otra.

TEXTO PARA COPIAR
Para los que estas fiestas tienen a alguien lejos.

Primero fueron las cartas. Después, los telegramas. Y con el teléfono llegó lo que faltaba: la voz.

El blanco es un Ericsson de baquelita de la red de los Países Bajos, de los años 50 o 60. El negro, un Ericsson Dialog, un diseño sueco de los años 60.

En la tercera foto hay un mensaje en morse. ¿Sabes leerlo? Escríbelo en comentarios.

#telefonosantiguos #navidad #familia #morse #vintage`,
'3-comenta-rojo':`REEL · cuando quieras. Buen momento: domingo 3 de enero, sobre las 20:30 (ese día solo hay historias)
Portada: reel-portada.jpg

CANCIÓN
Al subirlo, toca la nota musical y elige una canción muy conocida; pon el estribillo al principio. Baja el sonido original al 20 %, más o menos.
Ideas: «Total Eclipse of the Heart» (Bonnie Tyler), «Call Me» (Blondie) o «Ring Ring» (ABBA).
Si alguna no te sale, es que Instagram no la ofrece para tu tipo de cuenta.

TEXTO PARA COPIAR
Comenta ROJO si lo tendrías en casa.

Es un teléfono antiguo Ericsson Dialog, un diseño sueco que salió a la venta en 1965. Con su disco, su timbre y ese rojo que no pasa desapercibido.

¿Dónde lo pondrías: en el salón, en la entrada o en la mesilla?

#telefonosantiguos #ericsson #vintage #decoracionvintage #rojo`};

export default {semana:'2026-12-25-ideas',textos,piezas:[museo,portada,lejos,rojo]};
