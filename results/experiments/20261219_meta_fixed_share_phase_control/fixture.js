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
function route(rows,delay,alpha,clock,phase=0){
 let w=.5,last=0;
 return rows.map(({e},i)=>{
  if(i>=delay){
   const q=rows[i-delay], a=w*Math.exp(-.5*+(q.e[0]!==q.y)),b=(1-w)*Math.exp(-.5*+(q.e[1]!==q.y));
   w=(1-alpha)*a/(a+b)+alpha*.5;
  }
  if(i%clock===phase)last=+(w<.5);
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
const phases=[0,8,16,24,32,40,48,56], out=[];
for(const [j,delay] of [1,4,16].entries()){
 const ds=seeds.map(seed=>data(seed,64));
 const avg=fn=>ds.reduce((a,r)=>a+ba(r,fn(r)),0)/ds.length;
 const vals=phases.map(phase=>avg(r=>route(r,delay,.05,64,phase)));
 if(+(vals[0].toFixed(2))!==[25.67,25.74,25.36][j])throw Error("phase zero changed");
 out.push({delay,byPhase:vals.map(x=>+x.toFixed(2)),mean:+(vals.reduce((a,b)=>a+b,0)/vals.length).toFixed(2),
 immediate:+avg(r=>route(r,delay,.05,1)).toFixed(2),fixed:+avg(r=>r.map(x=>x.e[0])).toFixed(2)});
}
console.log(JSON.stringify(out));