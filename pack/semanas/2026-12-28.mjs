// Semana del lunes 28 de diciembre de 2026 al domingo 3 de enero de 2027
const T=(txt,x,y,tam,o={})=>({t:'titulo',txt,x,y,tam,...o}), X=(txt,x,y,tam=40,o={})=>({t:'texto',txt,x,y,tam,...o}), N=(txt,y,tam,o={})=>({t:'num',txt,x:540,y,tam,...o});
const A=(foto,x,base,alto,o={})=>({t:'tel',foto,x,base,alto,...o}), F=(foto,zoom,fx,fy,o={})=>({t:'foto',foto,zoom,fx,fy,...o});
const ESQ={sx:20,sw:60};              // pieza vista en esquina: apoyo mas estrecho
const PIE={pie:.1,sx:22,sw:58};
const web=(y,o={})=>X('phonefinder.es',72,y,44,{ent:'fundido',...o});
// quita la mano que sujetaba el Ericofon en EL2O/4
const BASE='polygon(48.9% 0.0%,33.3% 1.7%,26.7% 3.8%,21.9% 6.7%,18.6% 9.6%,14.8% 14.0%,11.4% 18.8%,8.7% 24.0%,6.4% 30.8%,5.0% 39.1%,4.3% 46.3%,4.8% 53.7%,6.1% 62.1%,7.9% 70.4%,10.1% 77.8%,12.3% 83.5%,14.8% 88.3%,18.6% 92.5%,23.6% 96.0%,30.2% 98.2%,40.0% 99.6%,50.0% 100.0%,100% 100%,100% 0%)';
const VELO='linear-gradient(180deg,rgba(23,11,11,0) 45%,rgba(23,11,11,.82) 100%)';

/* ---------- LUNES 28: reel «Uno de estos dos miente» ---------- */
const duelo={archivo:'1-lunes-28-dic/reel',tipo:'reel',portada:2,escenas:[
 {dur:2.6,fondo:'vino',suelo:1400,son:[{s:'golpe',t:0},{s:'clic',t:.35},{s:'clic',t:.5}],capas:[
  T('Uno de\nestos dos\nmiente.',72,260,196),A('7kKU/1',300,1500,520,{en:.1,ent:'izq'}),A('R5Ru/1',790,1500,440,{en:.2,ent:'der'}),
  T('A',300,1530,110,{al:'center',en:.35}),T('B',790,1530,110,{al:'center',en:.45})]},
 {dur:1.3,fondo:'cafe',son:[{s:'golpe',t:0},{s:'rueda',t:.15,d:.8}],capas:[F('7kKU/1',2.3,.5,.76,{velo:VELO}),T('A',72,1330,300,{color:'crema'})]},
 {dur:1.3,fondo:'cafe',son:[{s:'golpe',t:0},{s:'rueda',t:.15,d:.8}],capas:[F('R5Ru/1',2.3,.5,.7,{velo:VELO}),T('B',72,1330,300,{color:'crema'})]},
 {dur:1.0,fondo:'cafe',son:[{s:'golpe',t:0}],capas:[F('7kKU/1',2.4,.22,.24,{velo:VELO}),T('A',72,1330,300,{color:'crema',ent:'nada'})]},
 {dur:1.0,fondo:'cafe',son:[{s:'golpe',t:0}],capas:[F('R5Ru/1',2.4,.22,.3,{velo:VELO}),T('B',72,1330,300,{color:'crema',ent:'nada'})]},
 {dur:1.7,fondo:'crema',plano:true,son:[{s:'clic',t:0},{s:'clic',t:.5},{s:'clic',t:1},{s:'sube',t:.7,d:1}],capas:[T('¿A o B?',540,760,290,{al:'center',color:'vino'})]},
 {dur:2.9,fondo:'cafe',suelo:1400,son:[{s:'golpe',t:0},{s:'timbre',t:.05,d:.7}],capas:[T('Miente el B.',72,290,186),A('R5Ru/1',540,1450,800),X('Telcer, Italia. Entre 1960 y 1975.\nImita un teléfono de 1900.',72,1480,50,{en:.5})]},
 {dur:2.9,fondo:'topo',suelo:1400,son:[{s:'golpe',t:0},{s:'rueda',t:.2,d:.9}],capas:[T('El A es\nde verdad.',72,260,186),A('7kKU/3',540,1450,760),X('Ericsson, Suecia. Entre 1920 y 1931.\nChapa esmaltada y latón.',72,1480,50,{en:.4})]},
 {dur:2.2,fondo:'vino',plano:true,son:[{s:'golpe',t:0},{s:'clic',t:.4}],capas:[T('¿Te ha\nengañado?',72,640,190),X('Dilo en comentarios.',72,1100,56,{en:.35}),web(1500,{en:.5})]}]};

/* ---------- MARTES 29: carrusel «Este teléfono no puede sonar» ---------- */
const candelero={archivo:'2-martes-29-dic/carrusel',tipo:'carrusel',laminas:[
 {fondo:'vino',suelo:1190,capas:[T('Este teléfono\nno puede\nsonar.',72,110,158),A('aBiA/4',780,1370,890,{})]},
 {fondo:'crema',suelo:1120,capas:[A('aBiA/1',790,1330,960),T('Es un\ncandelero.',72,110,150),X('Arriba, el micrófono.\nColgado a un lado,\nel auricular.\n\nDentro no lleva timbre.',72,470,42)]},
 {fondo:'cafe',suelo:1040,capas:[T('Le falta\nesta caja.',72,110,170),A('vOsk/1',560,1180,640),X('Los timbres iban aparte, dentro\nde una caja de madera.',72,1270,42)]},
 {fondo:'topo',suelo:1120,capas:[T('Tampoco\ntiene disco.',72,110,160),A('aBiA/3',620,1200,720),X('Descolgabas y una operadora \nte ponía la llamada.',72,1270,42)]},
 {fondo:'crema',suelo:1090,capas:[T('Después\nllegó el disco.',72,110,150),A('hVxq/1',540,1210,740),X('Y ya podías marcar tú el número.\nEste es de la Unión Telefónica, hacia 1920.',72,1270,42)]},
 {fondo:'vino',plano:true,capas:[T('Guárdalo\npara el\npróximo\nrastro.',72,110,200),X('Un candelero sin su caja de timbres\nestá incompleto y vale menos.\nPregunta siempre por ella.',72,1020,48),web(1330)]}]};

/* ---------- MIÉRCOLES 30: reel de la pieza nueva ---------- */
const nuevo={archivo:'3-miercoles-30-dic/reel',tipo:'reel',portada:4,escenas:[
 {dur:2.8,fondo:'topo',suelo:1400,son:[{s:'golpe',t:0},{s:'sube',t:1.8,d:1}],capas:[T('En Países Bajos,\nlos teléfonos\noficiales eran\nnegros.',72,250,122),A('huEk/1',540,1500,620,{sil:1,deriva:.03})]},
 {dur:2.3,fondo:'vino',suelo:1400,son:[{s:'golpe',t:0},{s:'timbre',t:.05,d:.6}],capas:[T('Este no.',72,300,250),A('huEk/1',540,1500,760,{deriva:.03})]},
 {dur:1.9,fondo:'cafe',suelo:1400,son:[{s:'golpe',t:0},{s:'rueda',t:.2,d:1}],capas:[N('1951',300,460,{color:'topo',ent:'zoom'}),A('huEk/2',540,1470,700,{ent:'der',...ESQ}),X('Ericsson, para la red neerlandesa',540,1550,50,{al:'center',en:.3})]},
 {dur:2.4,fondo:'cafe',son:[{s:'golpe',t:0},{s:'clic',t:.5},{s:'clic',t:.7}],capas:[F('huEk/1',2.1,.52,.52,{velo:'linear-gradient(180deg,rgba(23,11,11,0) 40%,rgba(23,11,11,.93) 66%)',deriva:.05}),T('El blanco era para\ninstalaciones\nprivadas.',72,1210,112,{color:'crema'})]},
 {dur:2.0,fondo:'topo',suelo:1400,son:[{s:'golpe',t:0},{s:'rueda',t:.2,d:.7}],capas:[T('Por eso llama\nla atención.',72,270,156),A('huEk/3',540,1500,770,{ent:'izq',...ESQ})]},
 {dur:2.4,fondo:'vino',plano:true,son:[{s:'golpe',t:0},{s:'timbre',t:.1,d:.35},{s:'timbre',t:.7,d:.35}],capas:[T('Recién\nllegado a la\ncolección.',72,560,180),X('¿Blanco o negro? Dilo en comentarios.',72,1190,52,{en:.35}),web(1500,{en:.5})]}]};

/* ---------- JUEVES 31: reel «12 teléfonos, 12 campanadas» ---------- */
const LISTA=[['cPLg/1',1892,'crema',970],['nxxI/1',1910,'vino',960],['aBiA/1',1915,'cafe',940],['xpjh/1',1919,'topo',930],['7kKU/3',1920,'vino',900],['C5cc/1',1930,'cafe',800],['DmMo/1',1934,'crema',820],['l5YH/1',1940,'topo',820],['wFRD/1',1947,'crema',760],['huEk/1',1951,'vino',800],['EL2O/3',1954,'cafe',940],['unqO/2',1965,'crema',800]];
const campanadas={archivo:'4-jueves-31-dic/reel',tipo:'reel',portada:12.4,escenas:[
 {dur:2.0,fondo:'negro',oscuro:true,suelo:1500,son:[{s:'golpe',t:0},{s:'golpe',t:.75}],capas:[T('12 teléfonos.',72,290,158),T('12 campanadas.',72,470,136,{en:.75,color:'topo'}),A('cPLg/3',540,1560,860,{ent:'sube',deriva:.03})]},
 ...LISTA.map(([f,a,b,alto],i)=>({dur:1,fondo:b,suelo:1400,son:[{s:'campana',t:0}],capas:[
   {t:'num',txt:String(a),x:540,y:300,tam:430,ent:'zoom',color:({vino:'crema',cafe:'topo',crema:'vino',topo:'vino'})[b]},
   A(f,540,1500,alto,{deriva:.05,...(i===0?PIE:{})}),X(String(i+1),540,1560,64,{al:'center',ent:'nada'})]})),
 {dur:3.0,fondo:'vino',plano:true,son:[{s:'golpe',t:0},{s:'timbre',t:.1,d:.9},{s:'timbre',t:1.5,d:.7}],capas:[X('Feliz',540,560,90,{al:'center'}),{t:'num',de:1965,a:2027,d:1.1,x:540,y:720,tam:430},X('¿Con cuál llamarías esta noche?',540,1230,52,{al:'center',en:.7}),X('phonefinder.es',540,1480,44,{al:'center',en:.9,ent:'fundido'})]}]};

/* ---------- VIERNES 1: foto de Año Nuevo ---------- */
const anio={archivo:'5-viernes-1-ene/foto',tipo:'foto',laminas:[{fondo:'crema',suelo:1150,capas:[N('2027',130,450,{color:'vino'}),A('cPLg/1',560,1300,900,PIE),X('Diseñado en 1892. Listo para otro año.',540,1330,42,{al:'center'})]}]};

/* ---------- SÁBADO 2: carrusel del Ericofon ---------- */
const cobra={archivo:'6-sabado-2-ene/carrusel',tipo:'carrusel',laminas:[
 {fondo:'cafe',suelo:1180,capas:[T('¿Dónde\nestá el\ndisco?',72,110,188),A('EL2O/3',845,1370,960)]},
 {fondo:'vino',plano:true,capas:[A('EL2O/4',540,1370,1060,{sombra:0,clip:BASE}),T('Debajo.',540,40,190,{al:'center'})]},
 {fondo:'topo',suelo:1140,capas:[T('Al posarlo,\ncuelgas.',72,110,160),A('EL2O/5',760,1300,860),X('El botón rojo de la base\ncorta la llamada cuando\nel teléfono toca la mesa.',72,520,42)]},
 {fondo:'vino',suelo:1140,capas:[T('Todo en\nuna pieza.',72,110,160),A('EL2O/3',800,1320,860),X('Auricular, micrófono\ny disco, sin cable\nentre ellos.\n\nSuecia, 1954.',72,520,42)]},
 {fondo:'crema',suelo:1140,capas:[T('Lo llaman\nCobra.',72,110,190),A('EL2O/6',760,1310,900),X('Su nombre es Ericofon.\nSolo hay que verlo\nde perfil para\nentender el apodo.',72,570,42)]},
 {fondo:'cafe',suelo:1110,capas:[T('¿Verde\no gris?',72,110,200),A('EL2O/3',300,1240,650),A('EL2O/5',760,1240,650),X('Dilo en comentarios.',72,1320,44)]}]};

/* ---------- HISTORIAS (hueco libre para el sticker: ver textos) ---------- */
const H=(archivo,l)=>({archivo,tipo:'historia',laminas:[l]});
const historias=[
 H('1-lunes-28-dic/historia-1',{fondo:'vino',suelo:1180,capas:[T('¿Cuál es\nel antiguo?',72,270,190),A('7kKU/1',300,1260,520),A('R5Ru/1',790,1260,440),T('A',300,1270,90,{al:'center'}),T('B',790,1270,90,{al:'center'})]}),
 H('1-lunes-28-dic/historia-2',{fondo:'topo',suelo:1240,capas:[T('Era el A.',72,270,220),A('7kKU/3',540,1330,840),X('Ericsson, entre 1920 y 1931.\nEl B es una imitación, de entre 1960 y 1975.',72,1400,44)]}),
 H('2-martes-29-dic/historia-1',{fondo:'cafe',capas:[F('aBiA/1',2.6,.47,.31,{velo:'linear-gradient(180deg,rgba(23,11,11,.78) 0%,rgba(23,11,11,0) 42%,rgba(23,11,11,.7) 100%)'}),T('¿Qué es\nesto?',72,270,220,{color:'crema'})]}),
 H('2-martes-29-dic/historia-2',{fondo:'vino',suelo:1240,capas:[T('El micrófono.',72,270,164),A('aBiA/1',560,1330,840),X('Le hablabas de frente y sujetabas\nel auricular con la otra mano.',72,1400,44)]}),
 H('3-miercoles-30-dic/historia-1',{fondo:'cafe',suelo:1300,capas:[T('Acaba\nde llegar.',72,270,190),A('huEk/2',540,1450,720,ESQ)]}),
 H('3-miercoles-30-dic/historia-2',{fondo:'topo',suelo:1200,capas:[N('1951',270,460,{color:'vino'}),A('huEk/1',540,1290,700),X('Ericsson para la red neerlandesa.\nBlanco, cuando los oficiales eran negros.',540,1340,44,{al:'center'})]}),
 H('4-jueves-31-dic/historia-1',{fondo:'crema',suelo:1180,capas:[T('¿Con cuál\nfelicitas el año?',72,270,136),A('unqO/2',270,1230,380),A('huEk/1',800,1230,380)]}),
 H('4-jueves-31-dic/historia-2',{fondo:'negro',oscuro:true,suelo:1240,capas:[T('Esta noche,\n12 teléfonos.',72,270,160),A('xpjh/1',540,1420,780)]}),
 H('5-viernes-1-ene/historia-1',{fondo:'vino',suelo:1300,capas:[N('2027',290,440,{color:'crema'}),A('unqO/2',540,1410,740),X('Feliz año',540,1500,64,{al:'center'})]}),
 H('5-viernes-1-ene/historia-2',{fondo:'topo',suelo:1280,capas:[T('¿Cómo era\nel teléfono de\ntus abuelos?',72,270,150),A('wFRD/1',540,1660,560)]}),
 H('6-sabado-2-ene/historia-1',{fondo:'crema',suelo:1300,capas:[T('¿Cómo se\nmarca aquí?',72,270,170),A('EL2O/3',780,1660,960)]}),
 H('6-sabado-2-ene/historia-2',{fondo:'vino',plano:true,capas:[T('Por debajo.',540,270,180,{al:'center'}),A('EL2O/4',540,1600,1060,{sombra:0,clip:BASE})]}),
 H('7-domingo-3-ene/historia-1',{fondo:'cafe',suelo:1200,capas:[T('¿De qué año\nes el diseño?',72,270,156),A('TmWq/1',540,1330,640)]}),
 H('7-domingo-3-ene/historia-2',{fondo:'crema',suelo:1200,capas:[T('Tú eliges el\npróximo reel.',72,270,164),A('cPLg/3',300,1290,640),A('nxxI/1',790,1290,640)]})];

/* ---------- TEXTOS (cada uno acaba en su carpeta como texto.txt) ---------- */
const textos={
'1-lunes-28-dic':`REEL · publícalo sobre las 20:30
Portada: reel-portada.jpg

TEXTO PARA COPIAR
Uno de estos dos teléfonos antiguos es una imitación. ¿Lo habrías visto?

El A es un Ericsson de sobremesa, de chapa esmaltada y latón, fabricado entre 1920 y 1931. El B es un Telcer italiano, hecho entre 1960 y 1975 para parecer un teléfono de 1900.

Hay muchos así en los rastros, y a menudo se venden como si fueran de época. Mándaselo a quien compre antigüedades.

¿Cuál habías elegido, A o B?

#telefonosantiguos #antiguedades #coleccionismo #vintage #ericsson

HISTORIA 1 · por la mañana
Sticker: Encuesta, con «A» y «B». Ponla debajo de las letras.

HISTORIA 2 · después de publicar el reel
Comparte el reel en otra historia justo después de esta.`,
'2-martes-29-dic':`CARRUSEL · publícalo sobre las 20:30
Sube las 6 fotos en orden (carrusel-1 a carrusel-6), en formato vertical completo.

TEXTO PARA COPIAR
Este teléfono no puede sonar, y no está roto.

Es un candelero de Western Electric, de hacia 1915. Dentro no lleva timbre: iba aparte, en una caja de madera. Este tampoco tiene disco, así que al descolgar te atendía una operadora.

Si buscas uno en un rastro o por internet, pregunta por la caja de timbres. Sin ella está incompleto.

Guárdalo para cuando te cruces con uno.

#telefonosantiguos #candelero #antiguedades #coleccionismo #westernelectric

HISTORIA 1 · por la mañana
Sticker: Test. Pregunta «¿Qué es?». Opciones: «Una bocina», «Un micrófono» (correcta), «Una lámpara». Ponlo abajo.

HISTORIA 2 · por la tarde
Comparte el carrusel en otra historia justo después de esta.`,
'3-miercoles-30-dic':`REEL · publícalo sobre las 20:30
Portada: reel-portada.jpg

TEXTO PARA COPIAR
En los Países Bajos, los teléfonos oficiales eran negros. Este es blanco.

Es un Ericsson de tipo 1951, hecho para la red telefónica neerlandesa (PTT). El blanco se reservaba para las instalaciones privadas, y por eso llama la atención entre coleccionistas.

Acaba de llegar a la colección. Lo tienes con todas sus fotos en phonefinder.es, enlace en el perfil.

¿Tú lo querrías blanco o negro?

#telefonosantiguos #ericsson #baquelita #coleccionismo #vintage

HISTORIA 1 · por la mañana
Sticker: Enlace a https://www.phonefinder.es/p/pf-huEkCZeFa9bfhjRrWPQ4 con el texto «Ver la pieza».

HISTORIA 2 · por la tarde
Sticker: Encuesta «¿Blanco o negro?».`,
'4-jueves-31-dic':`REEL · publícalo sobre las 18:00, antes de la cena
Portada: reel-portada.jpg
Es el reel con más opciones de compartirse de la semana. Fíjalo en tu perfil hasta Reyes.

TEXTO PARA COPIAR
12 teléfonos antiguos, 12 campanadas.

De 1892 a 1965, uno por cada uva. Todos son de la colección (algunas fechas son aproximadas).

Mándaselo a la primera persona a la que vayas a llamar esta noche.

¿Con cuál felicitarías el año? Dime el número, del 1 al 12.

#nochevieja #telefonosantiguos #coleccionismo #vintage #nostalgia

HISTORIA 1 · por la mañana
Sticker: Encuesta, con «El rojo» y «El blanco». Ponla debajo de los teléfonos.

HISTORIA 2 · sobre las 17:00
Sticker: Cuenta atrás para las 00:00.
Después comparte el reel.`,
'5-viernes-1-ene':`FOTO · publícala sobre las 12:00

TEXTO PARA COPIAR
Feliz 2027.

El Ericsson AC110 se diseñó en 1892. En Suecia lo llamaban «Taxen», el teckel, y en otros países «Eiffel». Durante años, su silueta fue el logotipo de Ericsson. El disco de este se añadió después, cuando llegó la marcación automática.

¿A quién has llamado primero este año?

#feliz2027 #telefonosantiguos #ericsson #coleccionismo #antiguedades

HISTORIA 1 · por la mañana
Sin sticker. Añade música tranquila desde Instagram.

HISTORIA 2 · por la tarde
Sticker: Preguntas, con «Cuéntamelo». Ponlo entre el título y el teléfono. Comparte las mejores respuestas durante el fin de semana.`,
'6-sabado-2-ene':`CARRUSEL · publícalo sobre las 12:00
Sube las 6 fotos en orden (carrusel-1 a carrusel-6), en formato vertical completo.

TEXTO PARA COPIAR
¿Dónde está el disco de este teléfono? Debajo.

Es el Ericofon, de Ericsson, lanzado en 1954 en Suecia. Reúne auricular, micrófono y disco en una sola pieza. Al posarlo en la mesa, el botón rojo de la base corta la llamada.

Por su forma, todo el mundo lo llama Cobra.

¿Verde o gris?

#ericofon #telefonosantiguos #diseñoindustrial #diseñoescandinavo #vintage

HISTORIA 1 · por la mañana
Sticker: Test. Pregunta «¿Dónde está el disco?». Opciones: «Detrás», «Debajo» (correcta), «No tiene». Ponlo a la izquierda del teléfono.

HISTORIA 2 · por la tarde
Comparte el carrusel en otra historia justo después de esta.`,
'7-domingo-3-ene':`Hoy solo hay historias. Y hoy te llega el pack de la semana siguiente.

HISTORIA 1 · por la mañana
Sticker: Test. Pregunta «¿Cuándo se presentó?». Opciones: «1942», «1962» (correcta), «1982». Ponlo debajo del teléfono.
Dato para responder: es el Ericsson Dialog. Se presentó en 1962 y salió a la venta en Suecia en 1965.

HISTORIA 2 · por la tarde
Sticker: Encuesta, con «El de la izquierda» y «El de la derecha». El que gane protagoniza un reel.
Izquierda: Ericsson AC110, diseño de 1892. Derecha: Thomson-Houston francés, de 1910-1925.`};

export default {semana:'2026-12-28',textos,piezas:[duelo,candelero,nuevo,campanadas,anio,cobra,...historias]};
