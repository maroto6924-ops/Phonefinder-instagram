// Compone la semana: node montar.mjs semanas/AAAA-MM-DD.mjs <carpeta de datos> <carpeta de salida> [--solo texto] [--muestra]
//  --solo texto : solo las piezas cuyo nombre contiene ese texto
//  --muestra    : de los reels saca 1 fotograma cada medio segundo (para revisar) en vez del video
import {createRequire} from 'module';import fs from 'fs';import path from 'path';import http from 'http';import {spawn,execFileSync} from 'child_process';import {fileURLToPath} from 'url';
const req=createRequire('/opt/node22/lib/node_modules/');let pw;try{pw=req('playwright')}catch{pw=createRequire(import.meta.url)('playwright')}
const [sem,datos,out]=process.argv.slice(2),arg=n=>{const i=process.argv.indexOf(n);return i<0?null:process.argv[i+1]||true},solo=arg('--solo'),muestra=process.argv.includes('--muestra');
const AQUI=path.dirname(fileURLToPath(import.meta.url)),S=(await import(path.resolve(sem))).default,PY=process.env.PY||'python3',FPS=30;
const ids=fs.readdirSync(datos+'/corte');const larga=f=>{const [i,n]=f.split('/'),h=ids.filter(x=>x.includes(i));if(h.length!==1)throw new Error('Foto ambigua o sin recortar: '+f);return h[0]+'/'+n};
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]),f=u.startsWith('/datos/')?path.join(datos,u.slice(7)):path.join(AQUI,u);fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':{'.html':'text/html; charset=utf-8','.webp':'image/webp','.jpg':'image/jpeg','.woff2':'font/woff2'}[path.extname(f)]||'application/octet-stream'});r.end(b)})}).listen(0);
await new Promise(r=>srv.on('listening',r));const U=`http://127.0.0.1:${srv.address().port}/`;
const nav=await pw.chromium.launch();const ALTOS={reel:1920,historia:1920,foto:1440,carrusel:1440};
const trabajos=[];
for(const p of S.piezas){if(solo&&!p.archivo.includes(solo))continue;const alto=ALTOS[p.tipo];
 for(const e of (p.escenas||p.laminas))for(const c of e.capas)if(c.foto)c.foto=larga(c.foto);
 if(p.tipo==='reel'){trabajos.push({p,alto,escenas:p.escenas,f:p.archivo+'.mp4',video:true});if(p.portada)trabajos.push({alto,escenas:p.escenas,f:p.archivo+'-portada.jpg',t:p.portada})}
 else p.laminas.forEach((l,i)=>trabajos.push({alto,escenas:[l],f:p.archivo+(p.laminas.length>1?'-'+(i+1):'')+'.jpg',t:9,quieta:true}))}
async function hacer(j){const pg=await nav.newPage({viewport:{width:1080,height:j.alto}});pg.on('pageerror',e=>{console.error(j.f,e.message);process.exitCode=1});await pg.goto(U+'lienzo.html');
 if(j.quieta)j.escenas.forEach(e=>e.capas.forEach(c=>{c.deriva=0}));
 const dur=await pg.evaluate(([p,d])=>montar(p,d),[{alto:j.alto,escenas:j.escenas},'datos/']);const f=path.join(out,j.f);fs.mkdirSync(path.dirname(f),{recursive:true});
 {let a=0;for(const e of j.escenas){a+=e.dur||1;const m=await pg.evaluate(t=>{pinta(t);return desbordes()},j.quieta?9:a-.02);if(m.length&&!j.t||m.length&&j.quieta)console.log('TEXTO FUERA',j.f,m.join(' | '))}}
 const cap=async(t,q)=>{await pg.evaluate(t=>new Promise(r=>{pinta(t);requestAnimationFrame(()=>r())}),t);return pg.screenshot({type:'jpeg',quality:q})};
 if(!j.video){fs.writeFileSync(f,await cap(j.t,95))}
 else if(muestra){for(let t=.25,k=0;t<dur;t+=.5,k++)fs.writeFileSync(f.replace('.mp4','')+'_m'+String(k).padStart(2,'0')+'.jpg',await cap(t,80))}
 else{const son=[];let a=0;for(const e of j.escenas){for(const s of e.son||[])son.push({...s,t:a+s.t});a+=e.dur||1}const wav=f+'.wav';execFileSync(PY,[AQUI+'/sonido.py',JSON.stringify(son),String(dur),wav]);
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',FPS,'-c:v','mjpeg','-i','-','-i',wav,'-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-maxrate','14M','-bufsize','28M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f],{stdio:['pipe','inherit','inherit']});
  const fin=new Promise((r,x)=>ff.on('close',c=>c?x(new Error('ffmpeg '+c)):r()));for(let k=0;k<Math.round(dur*FPS);k++){const b=await cap(k/FPS,94);if(!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();await fin;fs.unlinkSync(wav)}
 await pg.close();console.log(j.f,j.video?dur.toFixed(1)+' s':'')}
trabajos.sort((a,b)=>(b.video?1:0)-(a.video?1:0));await Promise.all([0,1,2,3].map(async()=>{for(let j;j=trabajos.shift();)await hacer(j)}));
for(const [d,x] of Object.entries(S.textos||{})){if((x.match(/#[\wáéíóúñ]+/g)||[]).length>5)throw new Error('Más de 5 hashtags en '+d);fs.mkdirSync(path.join(out,d),{recursive:true});fs.writeFileSync(path.join(out,d,'texto.txt'),x.trim()+'\n')}
await nav.close();srv.close();
