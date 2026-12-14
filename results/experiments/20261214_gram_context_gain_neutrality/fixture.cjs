'use strict';
const assert=require('node:assert/strict');
function parse(x,ord,mode){
 let base=[0,0], ctx=Array.from({length:2**ord},()=>[0,0]),start=0,top=1n,bot=1n,h=0;
 const ends=[],reasons=[];
 for(let i=0;i<x.length;i++){
    const v=x[i],known=i-start>=ord;
    const c=known&&mode!=='uniform'?ctx[h]:[0,0];
    const seen=c[0]+c[1]>0;
    if(mode!=='restricted'||seen){
        top*=BigInt((2*c[v]+1)*(2*(base[0]+base[1])+2));
        bot*=BigInt((2*base[v]+1)*(2*(c[0]+c[1])+2));
    }
    if(known&&mode!=='uniform')ctx[h][v]++;
    base[v]++;h=(2*h+v)%(2**ord);
    const gain=top>=2n*bot,cap=i-start===7;
    if(gain||cap){
      ends.push(i+1);reasons.push(gain?(cap?'both':'gain'):'cap');
      base=[0,0];ctx=Array.from({length:2**ord},()=>[0,0]);start=i+1;top=bot=1n;h=0;
    }
 }
 return {ends,reasons};
}
const methods={raw2:[2,'raw'],uniform:[2,'uniform'],credit2:[2,'restricted'],credit1:[1,'restricted']};
const result={};
for(const name in methods)result[name]={fits:4096,prefix_checks:0,ends:0,gain:0,cap:0,both:0,diff_fixed:0,diff_uniform:0};
for(let w=0;w<4096;w++){
 const x=Array.from({length:12},(_,i)=>(w>>i)&1);
 const u=parse(x,...methods.uniform);
 for(const [name,args] of Object.entries(methods)){
    const r=parse(x,...args),t=result[name];
    assert.deepEqual(r,parse(x.map(v=>1-v),...args));
    for(let j=0;j<=x.length;j++){
       const q=parse(x.slice(0,j),...args),n=r.ends.filter(a=>a<=j).length;
       assert.deepEqual(q,{ends:r.ends.slice(0,n),reasons:r.reasons.slice(0,n)});
       t.prefix_checks++;
    }
    t.ends+=r.ends.length;
    for(const v of r.reasons)t[v]++;
    t.diff_fixed+=Number(r.ends.join()!=='8');
    t.diff_uniform+=Number(r.ends.join()!==u.ends.join());
 }
}
console.log(JSON.stringify(result,null,2));