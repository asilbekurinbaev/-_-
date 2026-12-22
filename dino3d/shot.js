const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
// usage: node shot.js <episode> <outdir> <w> <h> <t...> | range <from> <to> <k> <n>
const [,,ep,out,w,h,...ts]=process.argv;
(async()=>{const s=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':f.endsWith('js')?'text/javascript':'text/html'});r.end(e?'':d)})}).listen(0,'127.0.0.1');await new Promise(r=>s.on('listening',r));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:+w,height:+h}});p.on('console',m=>m.type()=='error'&&console.log(m.text()));p.on('pageerror',e=>console.log('ERR',e.stack));
await p.goto(`http://127.0.0.1:${s.address().port}/index.html?ep=${ep}&w=${w}&h=${h}`);await p.waitForFunction('window.ready',null,{timeout:90000});
let list=ts;if(ts[0]=='range'){const[a,z,k,n]=ts.slice(1).map(Number);list=[];for(let i=a;i<z;i++)if(i%n==k)list.push(i)}
const t0=Date.now();for(const t of list){const rg=ts[0]=='range',f=rg?`${out}/${String(t).padStart(4,'0')}.jpg`:`${out}/s${t}.jpg`;if(rg&&fs.existsSync(f))continue;const d=await p.evaluate(t=>{draw(t);return document.querySelector('canvas').toDataURL('image/jpeg',.95)},rg?t/24:+t);fs.writeFileSync(f,Buffer.from(d.split(',')[1],'base64'))}
console.log('ms/frame',(Date.now()-t0)/list.length);await b.close();s.close()})()
