// Semana del lunes 11 al domingo 17 de enero de 2027
import {T,X,N,A,F,H,ESQ,PIE,web,ABAJO,ARRIBA,g,clic,rueda,timbre} from '../ayudas.mjs';
const C='#f5edea';

const impostor={archivo:'1-lunes-11-ene/reel',tipo:'reel',portada:2.2,escenas:[
 {dur:2.6,fondo:'vino',suelo:1400,son:g(clic(.4),clic(.55)),capas:[T('Este teléfono\nfinge ser\nde 1900.',72,260,164),A('HL9B/1',540,1530,680,{ent:'sube'})]},
 {dur:1.6,fondo:'crema',plano:true,son:[clic(0),clic(.5),clic(1),{s:'sube',t:.6,d:1}],capas:[T('¿Dónde está\nla trampa?',72,740,180,{color:'vino'})]},
 {dur:2.1,fondo:'cafe',son:g(clic(.3)),capas:[F('HL9B/1',1.9,.52,.72,{velo:ABAJO}),X('Pista 1',72,1160,54,{color:C}),T('Es de\nplástico.',72,1230,200,{color:C})]},
 {dur:2.3,fondo:'cafe',son:g(rueda(.2,1)),capas:[F('HL9B/4',1.1,.52,.52,{velo:ARRIBA,deriva:.05}),X('Pista 2',72,270,54,{color:C}),T('El disco\nlleva letras.',72,340,166,{color:C})]},
 {dur:2.0,fondo:'topo',suelo:1400,son:g(clic(.3)),capas:[X('Pista 3',72,270,54),T('No hay marca\na la vista.',72,340,160),A('HL9B/3',540,1540,780,{ent:'der'})]},
 {dur:2.5,fondo:'cafe',suelo:1400,son:g(timbre(.05,.8)),capas:[T('Es de los años\n60 o 70.',72,270,150),A('HL9B/1',540,1460,740),X('Se hacían para decorar.',72,1530,50,{en:.4})]},
 {dur:2.3,fondo:'vino',plano:true,son:g(clic(.4)),capas:[T('Que no\nte lo cuelen\npor antiguo.',72,580,164),X('Guárdalo para el próximo rastro.',72,1130,52,{en:.35}),web(1500,{en:.5})]}]};

const candeleros={archivo:'2-martes-12-ene/carrusel',tipo:'carrusel',laminas:[
 {fondo:'cafe',suelo:1130,capas:[T('Parecen\niguales.',72,110,210),A('S868/1',215,1270,640),A('Mn47/1',540,1270,640),A('t4l4/1',865,1270,640)]},
 {fondo:'crema',suelo:1140,capas:[T('1. Auricular\nde madera.',72,110,160),A('iBNg/3',720,1290,860),X('El resto es\nacero y latón\nlacados en negro.',72,560,42)]},
 {fondo:'vino',suelo:1140,capas:[T('2. Sin disco.',72,110,170),A('lm6a/4',560,1240,860),X('Western Electric, de entre 1915 y 1926.',72,1320,42)]},
 {fondo:'topo',suelo:1130,capas:[T('3. Hecho en\nCoventry.',72,110,170),A('Mn47/2',560,1200,680),X('Lo pone en la columna:\n«Telephone Works Coventry England».',72,1270,42)]},
 {fondo:'cafe',suelo:1130,capas:[T('4. Pasó por\nArgentina.',72,110,170),A('t4l4/2',560,1200,680),X('Lo cuenta la tarjeta del disco, de ENTel,\nsu compañía telefónica estatal.',72,1270,42)]},
 {fondo:'crema',suelo:1130,capas:[T('5. Dorado.',72,110,190),A('S868/3',760,1240,880),X('Los originales eran\nnegros, niquelados\no grises.\n\nEste se salió\ndel catálogo.',72,440,42)]},
 {fondo:'vino',plano:true,capas:[T('¿Con cuál\nte quedas?',72,110,190),X('Dime el número, del 1 al 5.',72,560,50),web(1330)]}]};

const discar={archivo:'3-miercoles-13-ene/reel',tipo:'reel',portada:2,escenas:[
 {dur:2.4,fondo:'topo',suelo:1420,son:g(rueda(.3,.9)),capas:[T('¿Marcar\no discar?',72,260,230),A('RUJF/1',540,1540,760,{ent:'sube'})]},
 {dur:1.8,fondo:'crema',plano:true,son:g(rueda(.2,.9)),capas:[T('En España,\nse marca.',72,740,200,{color:'vino'})]},
 {dur:3.0,fondo:'cafe',son:g(clic(.5),clic(.65)),capas:[F('RUJF/5',2.5,.503,.52,{velo:ABAJO,deriva:.04}),T('Este pide\n«discar».',72,1220,190,{color:C})]},
 {dur:2.1,fondo:'cafe',son:g(clic(.3)),capas:[F('mJWS/1',1.9,.516,.665,{velo:ABAJO}),T('Y este,\ntambién.',72,1220,190,{color:C})]},
 {dur:2.6,fondo:'cafe',suelo:1400,son:g(timbre(.05,.7)),capas:[T('Así se dice\nen Argentina.',72,260,160),A('t4l4/1',540,1480,840),X('Y en más países de América.',72,1540,50,{en:.4})]},
 {dur:1.8,fondo:'crema',plano:true,son:g(rueda(.15,1.2)),capas:[T('El gesto\nes el mismo.',72,740,180,{color:'vino'})]},
 {dur:2.4,fondo:'vino',plano:true,son:g(clic(.4)),capas:[T('¿Tú cómo\nlo dices?',72,640,210),X('Y cuéntame de dónde eres.',72,1140,56,{en:.35}),web(1500,{en:.5})]}]};

const linea={archivo:'5-viernes-15-ene/reel',tipo:'reel',portada:2.2,escenas:[
 {dur:2.6,fondo:'cafe',suelo:1420,son:g(clic(.4)),capas:[T('Imagina\ncompartir\nteléfono.',72,250,186),A('nxxI/1',560,1560,690,{ent:'sube'})]},
 {dur:2.9,fondo:'vino',plano:true,son:g(rueda(.1,1.3),{s:'timbre',t:1.5,d:.5}),capas:[X('Con otras',540,560,70,{al:'center'}),{t:'num',de:1,a:132,d:1.4,x:540,y:740,tam:530},X('personas.',540,1290,70,{al:'center'})]},
 {dur:2.0,fondo:'topo',suelo:1400,son:g(clic(.3)),capas:[T('Francia,\naños 1910.',72,270,190),A('nxxI/3',540,1540,840,{ent:'izq'})]},
 {dur:2.7,fondo:'crema',plano:true,son:g({s:'golpe',t:.7}),capas:[T('300.000 líneas.',72,620,140),T('40 millones\nde habitantes.',72,820,140,{en:.7,color:'vino'})]},
 {dur:2.2,fondo:'vino',suelo:1400,son:g(timbre(.05,.7)),capas:[T('Tenerlo era\npresumir.',72,270,180),A('nxxI/1',540,1540,820,{ent:'der'})]},
 {dur:2.1,fondo:'cafe',son:g(clic(.3),clic(.45)),capas:[F('nxxI/4',2.0,.57,.44,{velo:ABAJO}),T('Thomson-\nHouston, París.',72,1230,140,{color:C})]},
 {dur:2.4,fondo:'vino',plano:true,son:g(clic(.4)),capas:[T('¿Cuántos\nerais en casa\ncon un solo\nteléfono?',72,540,150),X('Dilo en comentarios.',72,1210,56,{en:.35}),web(1500,{en:.5})]}]};

const etiqueta={archivo:'6-sabado-16-ene/carrusel',tipo:'carrusel',laminas:[
 {fondo:'cafe',capas:[F('DmMo/2',2.9,.735,.31,{velo:'linear-gradient(180deg,rgba(23,11,11,.9) 14%,rgba(23,11,11,0) 46%)'}),T('Lee la\netiqueta.',72,110,200,{color:C})]},
 {fondo:'vino',plano:true,capas:[T('18 de\nnoviembre\nde 1941.',72,110,200),X('Es la fecha del contrato con el que\nse entregó este teléfono en Francia.',72,1220,46)]},
 {fondo:'topo',suelo:1110,capas:[T('Francia\nestaba\nocupada.',72,110,160),A('DmMo/1',620,1330,660)]},
 {fondo:'crema',suelo:1080,capas:[T('El diseño es\nde 1934.',72,110,170),A('DmMo/3',540,1180,620,ESQ),X('Baquelita negra. Lo fabricaba en Francia\nla filial de Ericsson.',72,1270,42)]},
 {fondo:'cafe',suelo:1090,capas:[T('La fecha va\nen el auricular.',72,110,136),A('DmMo/2',540,1190,740),X('Una chapa pequeña, con dos tornillos.',72,1310,42)]},
 {fondo:'vino',plano:true,capas:[T('Busca\nsiempre\nla chapa.',72,110,210),X('Modelo, fabricante y, con suerte, la fecha.\nMira en el auricular y debajo de la base.',72,860,46),web(1330)]}]};

const historias=[
 H('1-lunes-11-ene/historia-1',{fondo:'crema',suelo:1240,capas:[T('¿De época o\nde imitación?',72,270,156),A('HL9B/1',540,1330,680)]}),
 H('1-lunes-11-ene/historia-2',{fondo:'cafe',capas:[F('HL9B/4',1.1,.52,.52,{velo:ARRIBA}),T('Imitación.',72,270,200,{color:C})]}),
 H('2-martes-12-ene/historia-1',{fondo:'cafe',capas:[F('iBNg/1',2.6,.32,.55,{velo:ARRIBA}),T('¿De qué\nestá hecho?',72,270,180,{color:C})]}),
 H('2-martes-12-ene/historia-2',{fondo:'vino',suelo:1240,capas:[T('De madera.',72,270,190),A('iBNg/3',560,1330,860),X('Un auricular torneado, en un candelero\nde entre 1919 y 1931.',72,1410,44)]}),
 H('3-miercoles-13-ene/historia-1',{fondo:'topo',suelo:1240,capas:[T('¿Marcar\no discar?',72,270,210),A('C5cc/1',540,1370,620)]}),
 H('3-miercoles-13-ene/historia-2',{fondo:'cafe',capas:[F('RUJF/5',2.2,.503,.385,{velo:ARRIBA}),T('Aquí lo\npone claro.',72,270,190,{color:C})]}),
 H('4-jueves-14-ene/historia-1',{fondo:'crema',suelo:1200,capas:[T('Blanco, gris\no negro. ¿Cuál se\nvendió más?',72,270,128),A('r2I7/1',540,1450,680)]}),
 H('4-jueves-14-ene/historia-2',{fondo:'vino',suelo:1240,capas:[T('El gris.',72,270,240),A('r2I7/1',540,1340,760),X('Más de la mitad de los Ericsson Dialog\nque se vendieron en Suecia eran grises.',72,1410,44)]}),
 H('5-viernes-15-ene/historia-1',{fondo:'topo',suelo:1240,capas:[T('Hoy sale\nsu reel.',72,270,190),A('nxxI/1',540,1560,840)]}),
 H('5-viernes-15-ene/historia-2',{fondo:'cafe',capas:[F('nxxI/4',2.0,.57,.33,{velo:ARRIBA}),T('París.',72,270,240,{color:C})]}),
 H('6-sabado-16-ene/historia-1',{fondo:'cafe',capas:[F('DmMo/2',2.7,.735,.36,{velo:ARRIBA}),T('¿De qué año\nes el contrato?',72,270,142,{color:C})]}),
 H('6-sabado-16-ene/historia-2',{fondo:'crema',suelo:1240,capas:[N('1941',290,460,{color:'vino'}),A('DmMo/1',540,1330,640),X('En la Francia ocupada.',540,1400,46,{al:'center'})]}),
 H('7-domingo-17-ene/historia-1',{fondo:'vino',suelo:1200,capas:[T('Solo puedes\nsalvar uno.',72,270,170),A('RUJF/1',290,1250,460),A('l5YH/3',800,1250,360)]}),
 H('7-domingo-17-ene/historia-2',{fondo:'topo',suelo:1240,capas:[T('¿Qué teléfono\nestás buscando?',72,270,134),A('wFRD/1',540,1600,600)]})];

const textos={
'1-lunes-11-ene':`REEL · publícalo sobre las 20:30
Portada: reel-portada.jpg

TEXTO PARA COPIAR
Este teléfono antiguo no es tan antiguo. ¿Lo habrías visto?

Imita los de 1900 a 1920, pero se hizo como decoración, casi seguro en los años 60 o 70. Las pistas: el cuerpo es de plástico, el disco lleva letras y no hay marca de fabricante a la vista.

Como adorno es precioso. Lo malo es pagarlo como si fuera de época.

Guárdalo para el próximo rastro.

#telefonosantiguos #antiguedades #rastro #coleccionismo #belleepoque

HISTORIA 1 · por la mañana
Sticker: Encuesta, con «De época» e «Imitación». Ponla debajo del teléfono.

HISTORIA 2 · después de publicar el reel
Comparte el reel en otra historia justo después de esta.`,
'2-martes-12-ene':`CARRUSEL · publícalo sobre las 20:30
Sube las 7 fotos en orden (carrusel-1 a carrusel-7), en formato vertical completo.

TEXTO PARA COPIAR
Cinco teléfonos antiguos que parecen iguales. Fíjate bien.

1. El del auricular de madera.
2. El que no tiene disco.
3. El que lleva Coventry grabado en la columna.
4. El que pasó por Argentina.
5. El dorado.

A todos se les llama candeleros. ¿Con cuál te quedas?

#telefonosantiguos #candelero #westernelectric #antiguedades #coleccionismo

HISTORIA 1 · por la mañana
Sticker: Test. Pregunta «¿De qué es el auricular?». Opciones: «Latón», «Madera» (correcta), «Baquelita». Ponlo abajo.

HISTORIA 2 · por la tarde
Comparte el carrusel en otra historia justo después de esta.`,
'3-miercoles-13-ene':`REEL · publícalo sobre las 20:30
Portada: reel-portada.jpg
Es el que más comentarios puede traer de la semana. Contesta a todos durante la primera hora.

TEXTO PARA COPIAR
¿Marcar o discar? En este teléfono antiguo lo pone bien claro: «Escuche el tono antes de discar».

En España marcamos. En Argentina, y en más países de América, se disca. El gesto es el mismo: el dedo en el agujero y hasta el tope.

¿Tú cómo lo dices? ¿Y de dónde eres?

#telefonosantiguos #telefonodedisco #español #argentina #nostalgia

HISTORIA 1 · por la mañana
Sticker: Encuesta, con «Marcar» y «Discar». Ponla debajo del teléfono.

HISTORIA 2 · después de publicar el reel
Comparte el reel en otra historia justo después de esta.`,
'4-jueves-14-ene':`Hoy solo hay historias.

HISTORIA 1 · por la mañana
Sticker: Test. Pregunta «¿Qué color ganó?». Opciones: «Blanco», «Gris» (correcta), «Negro». Ponlo debajo del teléfono.

HISTORIA 2 · por la tarde
Sticker: Enlace a https://www.phonefinder.es/p/pf-r2I76soSOXIFjLehfC8q con el texto «Ver la pieza». Es el Ericsson Dialog de pared.`,
'5-viernes-15-ene':`REEL · publícalo sobre las 20:30
Portada: reel-portada.jpg

IMPORTANTE: es el Thomson-Houston de la encuesta del domingo 3. Si ganó él, publica esta carpeta el viernes 8 y deja la del 8 para hoy. Las dos están pensadas para eso.

TEXTO PARA COPIAR
Imagina compartir este teléfono antiguo con otras 132 personas.

Hacia 1910-1920, en Francia había apenas 300.000 líneas para 40 millones de habitantes: una para cada 133. Tener uno en casa era presumir.

Este es un Thomson-Houston fabricado en Francia, de entre 1910 y 1925.

¿Cuántos erais en tu casa con un solo teléfono?

#telefonosantiguos #historia #francia #antiguedades #coleccionismo

HISTORIA 1 · por la mañana
Sticker: Cuenta atrás hasta las 20:30.

HISTORIA 2 · después de publicar el reel
Comparte el reel en otra historia justo después de esta.`,
'6-sabado-16-ene':`CARRUSEL · publícalo sobre las 12:00
Sube las 6 fotos en orden (carrusel-1 a carrusel-6), en formato vertical completo.

TEXTO PARA COPIAR
Este teléfono antiguo lleva escrita su fecha: 18 de noviembre de 1941. Francia estaba ocupada.

Lo pone en una chapa pequeña, atornillada al auricular. Es la fecha del contrato con el que se entregó. El modelo es de 1934 y lo fabricaba la filial francesa de Ericsson.

Si tienes uno en casa, busca la chapa. ¿Qué pone en la tuya?

#telefonosantiguos #ericsson #historia #baquelita #coleccionismo

HISTORIA 1 · por la mañana
Sticker: Test. Pregunta «¿De qué año es?». Opciones: «1934», «1941» (correcta), «1951». Ponlo abajo.

HISTORIA 2 · por la tarde
Comparte el carrusel en otra historia justo después de esta.`,
'7-domingo-17-ene':`Hoy solo hay historias. Y hoy te llega el pack de la semana siguiente.

HISTORIA 1 · por la mañana
Sticker: Encuesta, con «El de madera» y «El rojo». Ponla debajo de los teléfonos.

HISTORIA 2 · por la tarde
Sticker: Preguntas, con «Dime cuál buscas». Ponlo entre el título y el teléfono. Contesta a cada uno: son posibles compradores.`};

export default {semana:'2027-01-11',textos,piezas:[impostor,candeleros,discar,linea,etiqueta,...historias]};
