// Cuatro dias sueltos: del jueves 24 al domingo 27 de diciembre de 2026 (Navidad)
import {T,X,N,A,F,H,ESQ,web,ABAJO,ARRIBA,g,clic,rueda,timbre} from '../ayudas.mjs';
const C='#f5edea', PARED={sombra:0};

const llama={archivo:'1-jueves-24-dic/reel',tipo:'reel',portada:1.8,escenas:[
 {dur:2.3,fondo:'cafe',suelo:1400,son:g(clic(.4),clic(.55)),capas:[T('Esta noche,\nno escribas.',72,260,176),A('l5YH/1',540,1510,760,{ent:'sube'})]},
 {dur:1.9,fondo:'vino',plano:true,son:g(timbre(.05,.7),timbre(1.05,.6)),capas:[T('Llama.',540,740,340,{al:'center'})]},
 {dur:1.2,fondo:'crema',suelo:1400,son:g(rueda(.1,.6)),capas:[T('A tu madre.',72,280,180),A('wFRD/1',540,1480,780,{ent:'der'})]},
 {dur:1.2,fondo:'topo',suelo:1400,son:g(rueda(.1,.6)),capas:[T('A tu abuelo.',72,280,174),A('xpjh/1',540,1510,900,{ent:'izq'})]},
 {dur:1.2,fondo:'cafe',suelo:1400,son:g(rueda(.1,.6)),capas:[T('A tu hermana.',72,280,154),A('EL2O/3',540,1510,920,{ent:'der'})]},
 {dur:2.4,fondo:'crema',suelo:1400,son:g(clic(.4)),capas:[T('A quien hace\nmucho que\nno llamas.',72,250,160),A('aBiA/1',560,1530,700,{ent:'sube'})]},
 {dur:1.6,fondo:'topo',plano:true,son:g(clic(.3)),capas:[T('Un mensaje\nse lee.',72,740,186,{color:'vino'})]},
 {dur:2.2,fondo:'vino',suelo:1400,son:g(timbre(.05,.9)),capas:[T('Una voz\nse recuerda.',72,260,176),A('cPLg/3',540,1560,860)]},
 {dur:2.6,fondo:'vino',plano:true,son:g(timbre(.3,.5)),capas:[T('Feliz\nNochebuena.',72,640,164),X('¿A quién vas a llamar tú?',72,1070,56,{en:.35}),web(1500,{en:.5})]}]};

const navidad={archivo:'2-viernes-25-dic/foto',tipo:'foto',laminas:[{fondo:'crema',suelo:1110,capas:[T('Feliz Navidad.',540,130,156,{al:'center',color:'vino'}),A('EL2O/3',800,1230,840),A('l5YH/1',370,1230,560),X('El rojo y el verde los ponemos nosotros.',540,1320,44,{al:'center'})]}]};

const reloj={archivo:'3-sabado-26-dic/carrusel',tipo:'carrusel',laminas:[
 {fondo:'crema',plano:false,suelo:1500,capas:[T('¿Un reloj\nde pared?',72,110,140),A('nYZd/3',890,1400,1310,PARED)]},
 {fondo:'cafe',capas:[F('nYZd/1',2.0,.52,.42,{velo:ABAJO}),T('Tiene\ncampana.',72,960,190,{color:C})]},
 {fondo:'cafe',capas:[F('nYZd/1',2.0,.53,.71,{velo:ABAJO}),T('Tiene\nnúmeros.',72,960,190,{color:C})]},
 {fondo:'vino',suelo:1500,capas:[T('Pero es un\nteléfono.',72,110,170),A('nYZd/3',860,1410,1080,PARED),X('De nogal tallado\ny latón.\n\nEl auricular cuelga\npor debajo.',72,560,44)]},
 {fondo:'cafe',capas:[F('nYZd/4',1.05,.55,.35,{velo:ABAJO}),T('Se hablaba\npor aquí.',72,910,156,{color:C}),X('La pieza lleva grabada una patente\nde 1895 y «Made in Sweden».',72,1270,42,{color:C})]},
 {fondo:'vino',plano:true,capas:[T('¿En qué\npared lo\npondrías?',72,110,200),X('Dilo en comentarios.',72,800,50),web(1330)]}]};

const corte=(f,b,alto,ent,s=clic(.12))=>({dur:.7,fondo:b,suelo:1400,son:g(s),capas:[A(f,540,1480,alto,{ent,deriva:.05})]});
const color={archivo:'4-domingo-27-dic/reel',tipo:'reel',portada:1.7,escenas:[
 {dur:2.2,fondo:'crema',suelo:1400,son:g(rueda(.3,.8)),capas:[T('¿Eres más\nclásico…',72,260,200),A('wFRD/1',540,1520,740,{ent:'sube'})]},
 corte('DmMo/1','topo',900,'izq'),corte('Mn47/1','crema',1180,'der'),corte('lm6a/1','topo',1180,'izq'),
 {dur:2.0,fondo:'crema',suelo:1400,son:g(timbre(.05,.8)),capas:[T('…o más\natrevido?',72,260,200,{color:'vino'}),A('l5YH/1',540,1520,760,{ent:'zoom'})]},
 corte('EL2O/3','cafe',1180,'der'),corte('unqO/2','crema',860,'izq'),corte('EL2O/5','vino',1180,'der'),corte('C5cc/1','cafe',900,'izq'),
 {dur:2.6,fondo:'topo',suelo:1300,son:g(clic(.3),clic(.45)),capas:[T('Quédate\ncon uno.',72,260,210),A('wFRD/1',290,1400,400),A('l5YH/1',800,1400,400),T('A',290,1440,120,{al:'center',en:.3}),T('B',800,1440,120,{al:'center',en:.45})]},
 {dur:2.2,fondo:'vino',plano:true,son:g(timbre(.1,.4)),capas:[T('¿A o B?',72,700,260),X('Dilo en comentarios.',72,1080,56,{en:.3}),web(1500,{en:.4})]}]};

const historias=[
 H('1-jueves-24-dic/historia-1',{fondo:'crema',suelo:1300,capas:[T('¿A quién\nllamas esta\nnoche?',72,270,180),A('l5YH/1',540,1640,560)]}),
 H('1-jueves-24-dic/historia-2',{fondo:'negro',oscuro:true,suelo:1300,capas:[T('Feliz\nNochebuena.',72,270,164),A('aBiA/1',540,1520,820)]}),
 H('2-viernes-25-dic/historia-1',{fondo:'vino',suelo:1300,capas:[T('Feliz\nNavidad.',72,270,210),A('EL2O/3',540,1540,740)]}),
 H('2-viernes-25-dic/historia-2',{fondo:'topo',suelo:1280,capas:[T('¿Quién ha\nllamado hoy\nprimero?',72,270,170),A('wFRD/1',540,1640,580)]}),
 H('3-sabado-26-dic/historia-1',{fondo:'cafe',capas:[F('nYZd/1',2.2,.52,.24,{velo:ARRIBA}),T('¿Qué es\nesto?',72,270,220,{color:C})]}),
 H('3-sabado-26-dic/historia-2',{fondo:'crema',suelo:1800,capas:[T('Un teléfono\nde pared.',72,270,150),A('nYZd/3',800,1640,1120,PARED),X('Con campana, disco\ny el auricular colgando\npor debajo.',72,660,44)]}),
 H('4-domingo-27-dic/historia-1',{fondo:'topo',suelo:1180,capas:[T('¿Clásico o\natrevido?',72,270,190),A('wFRD/1',290,1240,400),A('l5YH/1',800,1240,400)]}),
 H('4-domingo-27-dic/historia-2',{fondo:'vino',suelo:1240,capas:[T('Mañana, uno\nde estos dos\nmiente.',72,270,154),A('7kKU/1',300,1400,520),A('R5Ru/1',790,1400,440)]})];

const textos={
'1-jueves-24-dic':`REEL · publícalo HOY sobre las 18:00, antes de la cena
Portada: reel-portada.jpg

TEXTO PARA COPIAR
Esta noche, no escribas. Llama.

Los teléfonos antiguos solo servían para una cosa, y hoy es la noche perfecta para usarla: a tu madre, a tu abuelo o a esa persona a la que hace mucho que no llamas.

Mándale este vídeo a alguien y, después, llámale.

Feliz Nochebuena. ¿A quién vas a llamar tú?

#nochebuena #navidad #telefonosantiguos #nostalgia #vintage

HISTORIA 1 · esta mañana
Sticker: Preguntas, con «Cuéntamelo». Ponlo entre el título y el teléfono.

HISTORIA 2 · sobre las 20:00
Sin sticker. Después comparte el reel.`,
'2-viernes-25-dic':`FOTO · publícala sobre las 12:00

TEXTO PARA COPIAR
Feliz Navidad. El rojo y el verde los ponemos nosotros.

El verde es un Ericofon, de Ericsson, un diseño sueco de 1954. El rojo, un teléfono antiguo de baquelita, de entre los años 40 y 60.

¿Con cuál te quedas?

#feliznavidad #telefonosantiguos #ericofon #baquelita #vintage

HISTORIA 1 · por la mañana
Sin sticker. Añade un villancico desde Instagram.

HISTORIA 2 · por la tarde
Sticker: Encuesta, con «Mi madre» y «Nadie, solo mensajes». Ponla entre el título y el teléfono.`,
'3-sabado-26-dic':`CARRUSEL · publícalo sobre las 12:00
Sube las 6 fotos en orden (carrusel-1 a carrusel-6), en formato vertical completo.

TEXTO PARA COPIAR
Parece un reloj de pared, pero es un teléfono antiguo.

Es de nogal tallado y latón. Arriba lleva la campana, en el centro el disco y, colgando por debajo, el auricular. En la pieza por la que se habla hay grabada una patente de 1895 y se lee «Made in Sweden».

¿En qué pared de tu casa lo pondrías?

#telefonosantiguos #antiguedades #ericsson #decoracionvintage #coleccionismo

HISTORIA 1 · por la mañana
Sticker: Test. Pregunta «¿Qué es?». Opciones: «Un reloj», «Un teléfono» (correcta), «Un barómetro». Ponlo abajo.

HISTORIA 2 · por la tarde
Sticker: Enlace a https://www.phonefinder.es/p/pf-nYZdQqbl5zGaCnXBKN2D con el texto «Ver la pieza». Ponlo a la izquierda, debajo del texto.`,
'4-domingo-27-dic':`REEL · publícalo sobre las 20:30
Portada: reel-portada.jpg

TEXTO PARA COPIAR
¿Eres más clásico o más atrevido?

Todos estos teléfonos antiguos son de la colección. Quédate solo con uno: A, el clásico, o B, el rojo.

Mándaselo a quien elegiría el otro.

#telefonosantiguos #vintage #baquelita #coleccionismo #decoracionvintage

HISTORIA 1 · por la mañana
Sticker: Encuesta, con «Clásico» y «Atrevido». Ponla debajo de los teléfonos.

HISTORIA 2 · por la noche
Sin sticker. Anuncia el reel de mañana, el primero del pack del 28 de diciembre.`};

export default {semana:'2026-12-24',textos,piezas:[llama,navidad,reloj,color,...historias]};
