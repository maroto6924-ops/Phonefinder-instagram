// Semana del lunes 18 al domingo 24 de enero de 2027
// Los 3 reels salen del motor de noche/ (guion-lunes-18-ene.py, guion-miercoles-20-ene.py y guion-viernes-22-ene.py).
// Las fotos luz/... son las de la web con la luz de esos reels: noche/luz.py + noche/guion-fotos-18-ene.py -> <datos>/foto/luz
import {T,X,N,A,F,H,ESQ,web,ABAJO,ARRIBA} from '../ayudas.mjs';
const C='#f5edea',B={color:C},ALTO='linear-gradient(180deg,rgba(23,11,11,.62) 10%,rgba(23,11,11,0) 46%)',BAJO='linear-gradient(180deg,rgba(23,11,11,0) 60%,rgba(23,11,11,.8) 88%)',DOS='linear-gradient(180deg,rgba(23,11,11,.62) 10%,rgba(23,11,11,0) 42%,rgba(23,11,11,0) 66%,rgba(23,11,11,.8) 90%)';
const L=(n,o={})=>F('luz/'+n,1,.5,.5,{velo:ALTO,...o});

const timbre={archivo:'2-martes-19-ene/carrusel',tipo:'carrusel',laminas:[
 {fondo:'cafe',capas:[L('caja-candelero',{zoom:1.04,fy:.485}),T('Este teléfono\nno sonaba.',540,90,160,{...B,al:'center'})]},
 {fondo:'crema',suelo:1150,capas:[T('Le faltaba\nel timbre.',72,110,190),A('lm6a/1',700,1300,840),X('Venía aparte,\nen su propia caja.\n\nEs un Western\nElectric de entre\n1915 y 1926.',72,620,42)]},
 {fondo:'cafe',capas:[L('kjh6',{velo:DOS}),T('Dos campanas\ny un martillo.',72,100,150,B),X('La corriente de la llamada movía un electroimán,\ny el martillo golpeaba las dos.',72,1290,40,B)]},
 {fondo:'cafe',capas:[L('vOsk',{velo:DOS,fy:.485}),T('Se colgaba\ndonde no se oía.',72,90,132,B),X('Almacenes, talleres, despachos y pasillos.',72,1330,40,B)]},
 {fondo:'cafe',capas:[L('51to',{velo:DOS,fy:.475}),T('Luego llegó\nel metal.',72,80,142,B),X('Western Electric, Estados Unidos.\nDe los años 30 a los 50, aproximadamente.',72,1290,40,B)]},
 {fondo:'cafe',capas:[L('rejillas',{fy:.44,velo:ABAJO}),T('Por aquí\nsalía el ring.',72,1060,160,B)]},
 {fondo:'cafe',capas:[L('NWai',{velo:DOS}),T('Hasta Ericsson\nhizo la suya.',72,100,142,B),X('Acero con pintura martelada, gris verdosa.',72,1330,40,B)]},
 {fondo:'vino',plano:true,capas:[T('Un candelero\nsin su caja\nestá incompleto.',72,110,138),X('Guárdalo para cuando veas uno a la venta.\nPregunta siempre por la caja.',72,640,46),web(1330)]}]};

const dialog={archivo:'6-sabado-23-ene/carrusel',tipo:'carrusel',laminas:[
 {fondo:'cafe',capas:[L('r2I7',{fy:.475}),T('¿Lo tuviste\nen la cocina?',540,84,150,{...B,al:'center'})]},
 {fondo:'crema',suelo:1150,capas:[T('Lo dibujaron\ntres arquitectos.',72,110,132),A('r2I7/1',540,1310,820),X('Ahlgren, Olsson y Silow. Suecia.',540,1350,42,{al:'center'})]},
 {fondo:'vino',plano:true,capas:[X('Se presentó en',540,170,56,{al:'center'}),N('1962',300,430),X('y llegó a las casas suecas en',540,790,56,{al:'center'}),N('1965',920,430)]},
 {fondo:'cafe',capas:[L('r2I7-disco',{fy:.52,velo:'linear-gradient(180deg,rgba(23,11,11,.86) 14%,rgba(23,11,11,0) 44%)'}),T('Adiós,\nbaquelita.',72,90,180,B)]},
 {fondo:'topo',capas:[F('r2I7/4',1.0,.5,.62,{velo:ABAJO}),T('El auricular\npesa 250 gramos.',72,1050,124,B),X('Más o menos, lo que un vaso de agua.',72,1330,42,B)]},
 {fondo:'cafe',capas:[F('r2I7/3',1.28,.47,.58,{velo:'linear-gradient(180deg,rgba(23,11,11,.9) 16%,rgba(23,11,11,0) 44%,rgba(23,11,11,0) 72%,rgba(23,11,11,.88) 92%)'}),T('Por detrás,\nmetal.',72,90,170,B),X('Mira siempre la trasera: ahí van los números.',72,1330,42,B)]},
 {fondo:'crema',suelo:1110,capas:[T('También\nlo hubo de mesa.',72,110,132),A('unqO/2',290,1270,400),A('TmWq/1',775,1270,400),X('El mismo Dialog, en rojo y en negro.',540,1350,42,{al:'center'})]},
 {fondo:'vino',plano:true,capas:[T('¿De qué color\nera el de\ntu casa?',72,110,152),X('Dímelo en comentarios.',72,680,50),web(1330)]}]};

const historias=[
 H('1-lunes-18-ene/historia-1',{fondo:'vino',suelo:1180,capas:[T('Uno de estos\ntres miente.',72,270,156),A('hVxq/1',185,1230,540),A('2lAl/3',515,1230,215),A('7kVS/2',885,1230,165),...[['1','«Soy de\nhacia 1920.»',185],['2','«Estuve en\nla guerra.»',515],['3','«No sirvo\npara marcar.»',875]].flatMap(([n,q,x])=>[T(n,x,1280,110,{al:'center'}),X(q,x,1420,42,{al:'center'})])]}),
 H('1-lunes-18-ene/historia-2',{fondo:'cafe',capas:[L('mentiroso'),T('El 2.',540,280,280,{...B,al:'center'}),X('Dijo que estuvo en la guerra.\nSe fabricó entre 1950 y 1970.',540,640,50,{...B,al:'center'})]}),
 H('2-martes-19-ene/historia-1',{fondo:'topo',suelo:1240,capas:[T('¿Qué le falta?',540,270,146,{al:'center'}),A('lm6a/1',540,1540,980)]}),
 H('2-martes-19-ene/historia-2',{fondo:'cafe',capas:[L('kjh6',{velo:DOS}),T('El timbre.',540,280,190,{...B,al:'center'}),X('A este candelero lo avisaba una caja aparte.',540,1590,42,{...B,al:'center'})]}),
 H('3-miercoles-20-ene/historia-1',{fondo:'cafe',capas:[L('escudo',{velo:ARRIBA}),T('¿Qué marca\nes esta?',540,270,170,{...B,al:'center'})]}),
 H('3-miercoles-20-ene/historia-2',{fondo:'cafe',capas:[L('nAs0'),T('Ericsson.',540,280,200,{...B,al:'center'}),X('Suecia, de 1947 a 1962.',540,530,52,{...B,al:'center'})]}),
 H('4-jueves-21-ene/historia-1',{fondo:'cafe',capas:[L('51to',{velo:ALTO}),T('¿Qué hay dentro?',540,270,126,{...B,al:'center'})]}),
 H('4-jueves-21-ene/historia-2',{fondo:'cafe',capas:[L('rejillas',{fy:.5,velo:ABAJO}),T('Un timbre.',540,1200,176,{...B,al:'center'}),X('El sonido salía por estas rejillas.',540,1450,48,{...B,al:'center'})]}),
 H('5-viernes-22-ene/historia-1',{fondo:'cafe',capas:[L('rojo'),T('¿De qué hablan\ncuando no estás?',540,280,122,{...B,al:'center'})]}),
 H('5-viernes-22-ene/historia-2',{fondo:'cafe',capas:[L('gris'),T('De tu móvil.',540,280,170,{...B,al:'center'}),X('No tiene disco. Ni cable. Pobrecito.',540,500,50,{...B,al:'center'})]}),
 H('6-sabado-23-ene/historia-1',{fondo:'crema',suelo:1240,capas:[T('¿Dónde\nse ponía?',72,270,190),A('r2I7/1',560,1590,830)]}),
 H('6-sabado-23-ene/historia-2',{fondo:'cafe',capas:[L('r2I7',{velo:DOS}),T('En la pared.',540,270,166,{...B,al:'center'}),X('Cocina, pasillo u oficina.',540,480,52,{...B,al:'center'})]}),
 H('7-domingo-24-ene/historia-1',{fondo:'topo',suelo:1200,capas:[T('El primer año,\n¿cuántos se\npidieron?',72,270,146),A('unqO/2',290,1330,400),A('TmWq/1',775,1330,400)]}),
 H('7-domingo-24-ene/historia-2',{fondo:'vino',suelo:1300,capas:[N('110.000',330,270),X('pedidos del Ericsson Dialog en Suecia.',540,640,50,{al:'center'}),A('unqO/2',520,1440,620)]})];

const textos={
'1-lunes-18-ene':`REEL · publícalo sobre las 20:30
Portada: reel-portada.jpg
Lleva voces hechas con IA: activa la etiqueta de IA de Instagram al publicarlo.
Contesta a todos durante la primera hora, sin decir la solución.

TEXTO PARA COPIAR
Tres teléfonos antiguos en la sala de interrogatorios. Uno miente.

El 1 dice que es de hacia 1920. El 2, que estuvo en la Segunda Guerra Mundial. El 3, que no sirve para marcar.

Elige antes de que lo diga el vídeo. ¿Acertaste a la primera?

#telefonosantiguos #adivinanza #historia #antiguedades #coleccionismo

HISTORIA 1 · por la mañana
Sube historia-1.jpg tal cual.

HISTORIA 2 · después del reel, sobre las 21:30
Sube historia-2.jpg tal cual.`,
'2-martes-19-ene':`CARRUSEL · publícalo sobre las 20:30
Sube las 8 fotos en orden (carrusel-1 a carrusel-8), en formato vertical completo.

TEXTO PARA COPIAR
Este teléfono antiguo no sonaba. Le faltaba una pieza, y casi nadie la echa de menos al comprarlo.

El timbre iba en una caja aparte, colgada en la pared. Dentro, un electroimán movía un martillo entre dos campanas.

Un candelero sin su caja está incompleto. Guárdalo para el próximo rastro.

#telefonosantiguos #candelero #westernelectric #antiguedades #coleccionismo

HISTORIA 1 · por la mañana
Sube historia-1.jpg tal cual.

HISTORIA 2 · por la tarde
Sube historia-2.jpg tal cual.`,
'3-miercoles-20-ene':`REEL · publícalo sobre las 20:30
Portada: reel-portada.jpg
Lleva una voz hecha con IA («¿Diga?»): activa la etiqueta de IA de Instagram al publicarlo.

TEXTO PARA COPIAR
Acaba de llegar un teléfono antiguo de Suecia, y pide que alguien lo coja.

Es un Ericsson DBH 15 de baquelita negra, de entre 1947 y 1962. Lleva el escudo de la casa en relieve, justo debajo del auricular. Ese año, 1962, se presentó su sustituto, el Dialog.

¿Quién tuvo uno así en casa?

#telefonosantiguos #ericsson #baquelita #suecia #coleccionismo

HISTORIA 1 · por la mañana
Sube historia-1.jpg tal cual.

HISTORIA 2 · por la tarde
Sube historia-2.jpg tal cual.`,
'4-jueves-21-ene':`Hoy solo hay historias.

HISTORIA 1 · por la mañana
Sube historia-1.jpg tal cual.

HISTORIA 2 · por la tarde
Sube historia-2.jpg tal cual.`,
'5-viernes-22-ene':`REEL · publícalo sobre las 20:30
Portada: reel-portada.jpg
Es el reel para compartir de la semana.
Lleva voces hechas con IA: activa la etiqueta de IA de Instagram al publicarlo.

TEXTO PARA COPIAR
Lo que dicen los teléfonos antiguos cuando apagas la luz.

Mañana llega uno nuevo. No tiene disco. Tampoco cable. Pobrecito.

Mándaselo a quien no suelta el suyo.

#telefonosantiguos #humor #nostalgia #antiguedades #coleccionismo

HISTORIA 1 · por la mañana
Sube historia-1.jpg tal cual.

HISTORIA 2 · después del reel, sobre las 21:30
Sube historia-2.jpg tal cual.`,
'6-sabado-23-ene':`CARRUSEL · publícalo sobre las 20:30
Sube las 8 fotos en orden (carrusel-1 a carrusel-8), en formato vertical completo.

TEXTO PARA COPIAR
Un teléfono antiguo para la pared de la cocina, del pasillo o de la oficina.

Es el Ericsson Dialog, sueco. Lo dibujaron tres arquitectos, se presentó en 1962 y se puso a la venta en 1965. Cambió la baquelita por el plástico ABS, y el color más pedido fue el gris, como este.

¿De qué color era el de tu casa?

#telefonosantiguos #ericsson #diseño #nostalgia #coleccionismo

HISTORIA 1 · por la mañana
Sube historia-1.jpg tal cual.

HISTORIA 2 · por la tarde
Sube historia-2.jpg tal cual.`,
'7-domingo-24-ene':`Hoy solo hay historias. Y hoy te llega el pack de la semana siguiente.

HISTORIA 1 · por la mañana
Sube historia-1.jpg tal cual.

HISTORIA 2 · por la tarde
Sube historia-2.jpg tal cual.`};

export default {semana:'2027-01-18',textos,piezas:[timbre,dialog,...historias]};
