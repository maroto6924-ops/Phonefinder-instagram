// Semana del lunes 4 al domingo 10 de enero de 2027 (Reyes)
import {T,X,N,A,F,H,ESQ,PIE,web,ABAJO,ARRIBA,g,clic,rueda,timbre} from '../ayudas.mjs';
const C='#f5edea';

const caja={archivo:'1-lunes-4-ene/reel',tipo:'reel',portada:2,escenas:[
 {dur:2.6,fondo:'topo',suelo:1400,son:g(clic(.4),clic(.55)),capas:[T('¿Qué hay\nen esta\ncaja?',72,250,190),A('2lAl/3',540,1530,560,{ent:'der'})]},
 {dur:1.8,fondo:'cafe',son:g(clic(.3)),capas:[F('2lAl/3',1.7,.55,.62,{velo:ABAJO}),T('Pista 1:\nes militar.',72,1230,170,{color:C})]},
 {dur:2.0,fondo:'cafe',son:g(clic(.3),clic(.45)),capas:[F('2lAl/5',1.35,.79,.6,{velo:ABAJO}),T('Pista 2:\nhabla rumano.',72,1230,146,{color:C})]},
 {dur:1.6,fondo:'crema',plano:true,son:[clic(0),clic(.5),clic(1),{s:'sube',t:.6,d:1}],capas:[T('¿Lo tienes?',540,780,200,{al:'center',color:'vino'})]},
 {dur:2.5,fondo:'cafe',son:g(timbre(.05,.9)),capas:[F('2lAl/1',1.05,.5,.55,{velo:ABAJO}),T('Es un\nteléfono.',72,1200,210,{color:C})]},
 {dur:2.6,fondo:'cafe',son:g(rueda(.2,.8)),capas:[F('2lAl/4',1.05,.42,.42,{velo:ABAJO}),T('De campaña.',72,1230,170,{color:C}),X('Para las transmisiones militares\nde la Guerra Fría.',72,1440,50,{en:.4,color:C})]},
 {dur:2.2,fondo:'vino',plano:true,son:g(clic(.4)),capas:[T('¿Lo habías\nadivinado?',72,640,180),X('Dilo en comentarios.',72,1080,56,{en:.35}),web(1500,{en:.5})]}]};

const reyes={archivo:'2-martes-5-ene/carrusel',tipo:'carrusel',laminas:[
 {fondo:'vino',suelo:1170,capas:[T('Queridos\nReyes Magos:',72,110,166),A('l5YH/3',560,1290,760)]},
 {fondo:'crema',suelo:1110,capas:[T('Quiero uno\nrojo.',72,110,180),A('unqO/4',560,1210,640,ESQ),X('Ericsson Dialog. Suecia, años 60 y 70.',72,1320,42)]},
 {fondo:'cafe',suelo:1100,capas:[T('O uno\nde madera.',72,110,180),A('RUJF/1',540,1210,700),X('De pared, con sus dos campanas.',72,1320,42)]},
 {fondo:'topo',suelo:1100,capas:[T('O uno\ndorado.',72,110,190),A('S868/3',700,1220,900),X('Un candelero\nde entre 1915\ny 1926.',72,560,42)]},
 {fondo:'vino',suelo:1100,capas:[T('Pero que\ntenga cable.',72,110,170),A('TmWq/3',540,1160,540,{sx:12,sw:76}),X('Y que se pueda colgar de golpe.',72,1320,42)]},
 {fondo:'crema',suelo:1100,capas:[T('Y sin\nWhatsApp.',72,110,190),A('C5cc/1',560,1210,620),X('Por favor.',72,1320,42)]},
 {fondo:'vino',plano:true,capas:[T('¿Cuál\npides tú?',72,110,230),X('Escribe tu carta en comentarios.\nY etiqueta a tu Rey Mago.',72,660,50),web(1330)]}]};

const magos={archivo:'3-miercoles-6-ene/foto',tipo:'foto',laminas:[{fondo:'crema',suelo:1090,capas:[T('Latón, madera\ny baquelita.',540,110,150,{al:'center'}),A('RUJF/1',560,1130,600),A('t4l4/1',210,1190,700),A('DmMo/1',845,1200,390),X('Feliz día de Reyes',540,1310,50,{al:'center'})]}]};

const llamar={archivo:'4-jueves-7-ene/reel',tipo:'reel',portada:2,escenas:[
 {dur:2.5,fondo:'vino',suelo:1400,son:g(rueda(.3,.9)),capas:[T('¿Sabrías\nllamar\ncon esto?',72,250,184),A('TmWq/2',560,1530,620,{ent:'sube'})]},
 {dur:1.9,fondo:'crema',suelo:1300,son:g(clic(.25),clic(.35)),capas:[X('Paso 1',72,270,54),T('Descuelga.',72,340,200),A('TmWq/3',540,1390,560,{ent:'izq',sx:12,sw:76})]},
 {dur:2.0,fondo:'cafe',son:[{s:'golpe',t:0},{s:'tono',t:.15,d:1.7}],capas:[F('TmWq/3',2.1,.33,.4,{velo:ARRIBA}),X('Paso 2',72,270,54,{color:C}),T('Espera\nel tono.',72,340,200,{color:C})]},
 {dur:2.8,fondo:'cafe',son:g(rueda(.2,1),rueda(1.5,1)),capas:[F('TmWq/2',1.6,.5,.5,{velo:ARRIBA,deriva:.05}),X('Paso 3',72,250,54,{color:C}),T('Gira hasta\nel tope.',72,320,180,{color:C})]},
 {dur:1.9,fondo:'topo',suelo:1400,son:g(clic(.3)),capas:[T('¿Te has\nequivocado?',72,270,176),A('TmWq/1',540,1490,680)]},
 {dur:1.8,fondo:'vino',plano:true,son:g({s:'golpe',t:.45}),capas:[T('Vuelta a\nempezar.',72,720,210)]},
 {dur:2.2,fondo:'crema',suelo:1400,son:g(timbre(.1,.8)),capas:[N('1965',290,430,{color:'vino',ent:'zoom'}),A('TmWq/2',560,1460,740),X('Ericsson Dialog, Suecia',540,1540,50,{al:'center',en:.3})]},
 {dur:2.2,fondo:'vino',plano:true,son:g(clic(.4)),capas:[T('Mándaselo a\nquien lo\nrecuerde.',72,600,170),web(1500,{en:.5})]}]};

const nombres={archivo:'5-viernes-8-ene/reel',tipo:'reel',portada:2.2,escenas:[
 {dur:2.8,fondo:'topo',suelo:1420,son:g(clic(.35),clic(.7),{s:'sube',t:1.8,d:1}),capas:[T('Un perro,\nuna torre y\nun molinillo.',72,250,160),A('cPLg/3',540,1560,720,{sil:1,deriva:.03})]},
 {dur:1.8,fondo:'vino',suelo:1400,son:g(clic(.3)),capas:[X('En Suecia lo llamaban',72,270,54),T('Taxen.',72,340,250),X('El teckel',72,620,54,{en:.4}),A('cPLg/3',540,1560,820,{ent:'izq'})]},
 {dur:1.8,fondo:'crema',suelo:1400,son:g(clic(.3)),capas:[X('En otros países de Europa',72,270,54),T('Eiffel.',72,340,250),X('La torre',72,620,54,{en:.4}),A('cPLg/1',560,1540,820,{ent:'zoom',...PIE})]},
 {dur:1.9,fondo:'cafe',suelo:1400,son:g(rueda(.2,1)),capas:[X('En Reino Unido',72,270,54),T('Coffee Mill.',72,340,186),X('El molinillo de café',72,570,54,{en:.4}),A('cPLg/5',540,1560,820,{ent:'der'})]},
 {dur:2.3,fondo:'vino',suelo:1400,son:g(timbre(.05,.8)),capas:[N('1892',290,440,{color:'crema',ent:'zoom'}),A('cPLg/1',560,1500,900,PIE),X('Diseño de Ericsson. El disco se añadió después.',540,1580,42,{al:'center',en:.3})]},
 {dur:2.2,fondo:'cafe',son:g(rueda(.2,.9)),capas:[F('cPLg/3',1.9,.56,.52,{velo:ABAJO}),T('Fue el logotipo\nde la marca.',72,1230,138,{color:C})]},
 {dur:2.3,fondo:'vino',plano:true,son:g(clic(.4)),capas:[T('¿Qué nombre\nle pondrías?',72,640,160),X('Dilo en comentarios.',72,1060,56,{en:.35}),web(1500,{en:.5})]}]};

const fechar={archivo:'6-sabado-9-ene/carrusel',tipo:'carrusel',laminas:[
 {fondo:'cafe',suelo:1160,capas:[T('¿De qué año\nes tu teléfono?',72,110,142),A('wFRD/1',540,1280,740)]},
 {fondo:'crema',suelo:1100,capas:[T('¿No tiene\ndisco?',72,110,180),A('S868/1',760,1230,860),X('Entonces te atendía\nuna operadora.\n\nEste es de entre\n1915 y 1926.',72,560,42)]},
 {fondo:'vino',suelo:1080,capas:[T('¿Es de\nbaquelita?',72,110,180),A('DmMo/3',540,1180,620,ESQ),X('Lo más probable: entre los años 30 y los 50.\nEste modelo es de 1934.',72,1270,42)]},
 {fondo:'topo',suelo:1080,capas:[T('¿Es de\nplástico?',72,110,170),A('TmWq/2',550,1180,610),X('Lo más probable: años 60 o después.\nEste salió a la venta en 1965.',72,1270,42)]},
 {fondo:'crema',suelo:1080,capas:[T('¿El cordón\nes de tela?',72,110,170),A('cPLg/4',560,1210,680),X('Buena señal. Muchos se cambiaron\ndespués por otros modernos.',72,1270,42)]},
 {fondo:'vino',plano:true,capas:[T('Guárdalo\npara cuando\nveas uno.',72,110,176),X('Son pistas, no pruebas. Si hay marca\no etiqueta, manda la etiqueta.',72,740,48),web(1330)]}]};

const historias=[
 H('1-lunes-4-ene/historia-1',{fondo:'cafe',suelo:1240,capas:[T('¿Qué hay\ndentro?',72,270,210),A('2lAl/3',540,1330,540)]}),
 H('1-lunes-4-ene/historia-2',{fondo:'cafe',capas:[F('2lAl/4',1.05,.42,.42,{velo:ABAJO}),T('Un teléfono\nde campaña.',72,1130,164,{color:C}),X('Con las instrucciones en rumano,\ndentro de la tapa.',72,1490,44,{color:C})]}),
 H('2-martes-5-ene/historia-1',{fondo:'crema',suelo:1180,capas:[T('¿Cuál le pides\na los Reyes?',72,270,146),A('unqO/4',290,1230,350,ESQ),A('RUJF/1',790,1230,440)]}),
 H('2-martes-5-ene/historia-2',{fondo:'negro',oscuro:true,suelo:1300,capas:[T('Esta noche,\nteléfono\ndescolgado.',72,270,170),A('TmWq/3',540,1390,540,{sx:12,sw:76}),X('Que no despierte a nadie.',72,1470,46)]}),
 H('3-miercoles-6-ene/historia-1',{fondo:'vino',suelo:1400,capas:[T('¿Qué te\nhan traído?',72,270,186),A('l5YH/3',540,1590,620)]}),
 H('3-miercoles-6-ene/historia-2',{fondo:'topo',suelo:1200,capas:[T('¿Latón o\nmadera?',72,270,190),A('t4l4/1',270,1290,570),A('RUJF/1',770,1270,470)]}),
 H('4-jueves-7-ene/historia-1',{fondo:'crema',suelo:1280,capas:[T('¿Has marcado\nalguna vez en\nun disco?',72,270,146),A('TmWq/1',540,1640,560)]}),
 H('4-jueves-7-ene/historia-2',{fondo:'cafe',capas:[F('TmWq/2',1.6,.5,.5,{velo:ARRIBA}),T('Hasta\nel tope.',72,270,220,{color:C})]}),
 H('5-viernes-8-ene/historia-1',{fondo:'vino',suelo:1240,capas:[T('Hoy sale\nsu reel.',72,270,190),A('cPLg/3',540,1560,840)]}),
 H('5-viernes-8-ene/historia-2',{fondo:'cafe',capas:[F('cPLg/3',1.9,.6,.5,{velo:ARRIBA}),T('Por esto,\n«molinillo».',72,270,170,{color:C})]}),
 H('6-sabado-9-ene/historia-1',{fondo:'topo',suelo:1160,capas:[T('¿Cuál es de\nplástico?',72,270,176),A('DmMo/3',290,1200,330,ESQ),A('TmWq/2',790,1200,410),T('A',290,1230,100,{al:'center'}),T('B',790,1230,100,{al:'center'})]}),
 H('6-sabado-9-ene/historia-2',{fondo:'vino',suelo:1240,capas:[T('El B.',72,270,240),A('TmWq/2',540,1300,720),X('El A es de baquelita, un modelo de 1934.\nEl B, de plástico, salió a la venta en 1965.',72,1390,44)]}),
 H('7-domingo-10-ene/historia-1',{fondo:'crema',suelo:1220,capas:[T('¿Cuántos\ncandeleros\ntenemos?',72,270,170),A('Mn47/2',560,1440,620)]}),
 H('7-domingo-10-ene/historia-2',{fondo:'topo',suelo:1240,capas:[T('Mañana,\nun impostor.',72,270,170),A('HL9B/1',540,1400,740,{sil:1})]})];

const textos={
'1-lunes-4-ene':`REEL · publícalo sobre las 20:30
Portada: reel-portada.jpg

TEXTO PARA COPIAR
Parece una caja de herramientas, pero dentro hay un teléfono antiguo.

Es un F-1603, un teléfono de campaña para las transmisiones militares de la Guerra Fría. Todo va en una caja portátil con cierres metálicos. Las instrucciones van dentro de la tapa, y están en rumano.

¿Qué pensabas que había dentro?

#telefonosantiguos #telefonodecampaña #militaria #coleccionismo #guerrafria

HISTORIA 1 · por la mañana
Sticker: Test. Pregunta «¿Qué es?». Opciones: «Herramientas», «Un teléfono» (correcta), «Una radio». Ponlo debajo de la caja.

HISTORIA 2 · después de publicar el reel
Comparte el reel en otra historia justo después de esta.`,
'2-martes-5-ene':`CARRUSEL · publícalo sobre las 12:00, antes de la cabalgata
Sube las 7 fotos en orden (carrusel-1 a carrusel-7), en formato vertical completo.

TEXTO PARA COPIAR
Queridos Reyes Magos: este año quiero un teléfono antiguo.

Me vale rojo, de madera o dorado. Pero que tenga cable. Y sin WhatsApp, por favor.

Etiqueta a tu Rey Mago y dile cuál quieres. Todos están en phonefinder.es, enlace en el perfil.

#reyesmagos #telefonosantiguos #vintage #antiguedades #coleccionismo

HISTORIA 1 · por la mañana
Sticker: Encuesta, con «El rojo» y «El de madera». Ponla debajo de los teléfonos.

HISTORIA 2 · por la noche, después de la cabalgata
Sin sticker.`,
'3-miercoles-6-ene':`FOTO · publícala sobre las 12:00

TEXTO PARA COPIAR
Latón, madera y baquelita. Nuestros tres reyes.

El de latón es un candelero con disco, de entre 1919 y 1931. El de madera es de pared y lleva dos campanas. Y el de baquelita es un Ericsson francés, modelo de 1934.

Feliz día de Reyes. ¿Cuál es tu favorito?

#reyesmagos #telefonosantiguos #antiguedades #coleccionismo #baquelita

HISTORIA 1 · por la mañana
Sticker: Preguntas, con «Cuéntamelo». Ponlo entre el título y el teléfono.

HISTORIA 2 · por la tarde
Sticker: Encuesta, con «Latón» y «Madera». Ponla debajo de los teléfonos.`,
'4-jueves-7-ene':`REEL · publícalo sobre las 20:30
Portada: reel-portada.jpg

TEXTO PARA COPIAR
¿Sabrías llamar con un teléfono de disco?

Descuelga, espera el tono y gira hasta el tope. Un número cada vez. Y si te equivocas, vuelta a empezar.

Este es un Ericsson Dialog. Salió a la venta en Suecia en 1965.

Enséñaselo a alguien de menos de 20 años y cuéntame qué dice.

#telefonosantiguos #telefonodedisco #nostalgia #vintage #ericsson

HISTORIA 1 · por la mañana
Sticker: Encuesta, con «Mil veces» y «Nunca». Ponla entre el título y el teléfono.

HISTORIA 2 · después de publicar el reel
Comparte el reel en otra historia justo después de esta.`,
'5-viernes-8-ene':`REEL · publícalo sobre las 20:30
Portada: reel-portada.jpg

IMPORTANTE: es el Ericsson de la encuesta del domingo 3. Si ganó el otro teléfono, el Thomson-Houston, cambia esta carpeta entera por la del viernes 15 de enero, que viene en el otro ZIP. Las dos están pensadas para eso.

TEXTO PARA COPIAR
Un perro, una torre y un molinillo de café. Los tres son este teléfono antiguo.

Es el esqueleto de Ericsson, un diseño de 1892. En Suecia lo llamaban Taxen, el teckel. En otros países de Europa, Eiffel. Y en Reino Unido, Coffee Mill, el molinillo. Durante años, su silueta fue el logotipo de la marca.

El disco de este se añadió más tarde.

¿Qué nombre le pondrías tú?

#telefonosantiguos #ericsson #antiguedades #coleccionismo #historia

HISTORIA 1 · por la mañana
Sticker: Cuenta atrás hasta las 20:30.

HISTORIA 2 · después de publicar el reel
Comparte el reel en otra historia justo después de esta.`,
'6-sabado-9-ene':`CARRUSEL · publícalo sobre las 12:00
Sube las 6 fotos en orden (carrusel-1 a carrusel-6), en formato vertical completo.

TEXTO PARA COPIAR
¿De qué año es tu teléfono antiguo? Cuatro pistas para hacerte una idea.

Sin disco: te atendía una operadora.
De baquelita: lo más probable, entre los años 30 y los 50.
De plástico: lo más probable, años 60 o después.
Con cordón de tela: buena señal, si es el original.

Son pistas, no pruebas. Si encuentras una marca o una etiqueta, fíate de ella.

Guárdalo para el próximo rastro. ¿Tienes uno en casa? Cuéntame cómo es.

#telefonosantiguos #antiguedades #baquelita #rastro #coleccionismo

HISTORIA 1 · por la mañana
Sticker: Test. Pregunta «¿Cuál es de plástico?». Opciones: «A», «B» (correcta). Ponlo debajo de las letras.

HISTORIA 2 · por la tarde
Comparte el carrusel en otra historia justo después de esta.`,
'7-domingo-10-ene':`Hoy solo hay historias.

HISTORIA 1 · por la mañana
Sticker: Test. Pregunta «¿Cuántos hay en la colección?». Opciones: «5», «9» (correcta), «14». Ponlo debajo del teléfono. El martes salen cinco de ellos.

HISTORIA 2 · por la tarde
Sin sticker. Anuncia el reel de mañana, el de la imitación.`};

export default {semana:'2027-01-04',textos,piezas:[caja,reyes,magos,llamar,nombres,fechar,...historias]};
