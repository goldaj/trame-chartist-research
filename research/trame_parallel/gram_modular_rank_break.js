const a=Array.from({length:25},(_,i)=>[Math.floor(i/5)-2,i%5-2]);
function det(x,y){return x[0]*y[1]-x[1]*y[0];}
function cut(w){const zs=w.map(i=>a[i]);
for(let i=1;i<zs.length;i++){
 const ds=zs.slice(0,i).map(z=>det(z,zs[i]));const first=ds.find(x=>x!==0);
 if(first===undefined)continue;
 return {i:i+1,part:ds.some(x=>x%2!==0)?'odd':ds.some(x=>x%3!==0)?'event':'both',sizes:ds.map(Math.abs),sign:Math.sign(first)};
}return {i:0,part:'no_rank'};}
function audit(){const counts={},closes={},abs={},cases={};let collision=null,zeroPair=0,mod3Added=0;
for(let n=0;n<390625;n++){let w=Array.from({length:4},(_,j)=>Math.floor(n/25**j)%25), r=cut(w);
counts[r.part]=(counts[r.part]??0)+1;
if(r.part==='both') mod3Added++;
if(r.part==='event'){
 closes[r.i]=(closes[r.i]??0)+1;
 for(let d of r.sizes.filter(Boolean))abs[d]=(abs[d]??0)+1;
 if(JSON.stringify(r)!==JSON.stringify(cut(w.slice(0,r.i))))throw Error('causal');
 if(r.sizes.some(x=>x%2)||!r.sizes.some(x=>x%3))throw Error('rank');
}
if(!collision){
 let k=w.slice().sort((x,y)=>x-y).join(':');
 cases[k]??={};cases[k][r.part]??={w:w.map(i=>a[i]),r};if(cases[k].event&&cases[k].odd)collision=[cases[k].event,cases[k].odd];
}
if(w.every(i=>i===12)){if(r.part!=='no_rank')throw Error('zero');zeroPair++;}
}return {total:390625,counts,closes,abs,mod3Added,collision,zeroPair};}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));