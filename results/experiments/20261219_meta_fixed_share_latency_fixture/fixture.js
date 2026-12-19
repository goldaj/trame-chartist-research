// node fixture.js
const N=4096, seeds=[17,29,41,53,67];
function data(seed,block){
 let state=seed;
 function u(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/2**32;}
 return Array.from({length:N},(_,i)=>{
 const y=+(u()<.5),reg=Math.floor(i/block)%2;
 const champion=u()<.75?y:1-y;
 return {y,e:reg===0?[champion,1-champion]:[1-champion,champion],reg};
 });
}
function route(rows,delay,alpha,clock){
 let w=.5,last=0;
 return rows.map(({e},i)=>{
  if(i>=delay){
   const q=rows[i-delay], a=w*Math.exp(-.5*+(q.e[0]!==q.y)),b=(1-w)*Math.exp(-.5*+(q.e[1]!==q.y));
   w=(1-alpha)*a/(a+b)+alpha*.5;
  }
  if(i%clock===0)last=+(w<.5);
  return e[last];
 });
}
function ba(rows,p){
 const n=[0,0],c=[0,0];
 rows.forEach(({y},i)=>{n[y]++;c[y]+=+(p[i]===y)});
 return 50*(c[0]/n[0]+c[1]/n[1]);
}
const q=data(17,16), changed=q.map((r,i)=>i>=200?{...r,y:1-r.y}:r);
if (JSON.stringify(route(q,4,.05,1).slice(0,204))!==JSON.stringify(route(changed,4,.05,1).slice(0,204)))throw Error("leak");
const out=[];
for(const block of [16,64,256])for(const delay of [1,4,16]){
 const all=seeds.map(seed=>{
 const r=data(seed,block);
 return [route(r,delay,.05,1),route(r,delay,0,1),route(r,delay,.05,64),
 r.map(x=>x.e[0]),r.map(x=>x.e[x.reg])].map(p=>ba(r,p));
 });
 out.push([block,delay,...all[0].map((_,k)=>+(all.reduce((a,b)=>a+b[k],0)/seeds.length).toFixed(2))]);
}
console.log(JSON.stringify(out));