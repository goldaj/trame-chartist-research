'use strict';
const assert=require('node:assert/strict');
function parse(x,ord){
 let base=[0,0], ctx=Array.from({length:2**ord},()=>[0,0]),start=0,top=1n,bot=1n,h=0;
 const ends=[],reason=[],newcontext=[];let contextWasUsed=false;
 for(let i=0;i<x.length;i++){
    const v=x[i],known=i-start>=ord;
    const c=known?ctx[h]:[0,0];
    const contextSeen=c[0]+c[1]>0;
    contextWasUsed||=contextSeen;
    top*=BigInt((2*c[v]+1)*(2*(base[0]+base[1])+2));
    bot*=BigInt((2*base[v]+1)*(2*(c[0]+c[1])+2));
    if(known)ctx[h][v]++;
    base[v]++;h=(2*h+v)%(2**ord);
    if(top>=2n*bot||i-start===7){
       ends.push(i+1);reason.push(top>=2n*bot);
       newcontext.push(top>=2n*bot&&!contextWasUsed);contextWasUsed=false;
       base=[0,0];ctx=Array.from({length:2**ord},()=>[0,0]);start=i+1;top=bot=1n;h=0;
    }
 }
 return {ends,reason,newcontext};
}
const stats={n:4096,prefix_checks:0,ends_order2:0,early_gain_order2:0,ends_order1:0,early_gain_order1:0,diff_fixed:0,diff_order1:0,classes:0,multiclasses:0,split:0,words_split:0};
const m=new Map();
for(let w=0;w<4096;w++){
 const x=Array.from({length:12},(_,i)=>(w>>i)&1);
 const z=parse(x,2),one=parse(x,1);
 assert.deepEqual(z,parse(x.map(v=>1-v),2));
 for(let j=0;j<=x.length;j++){
    const q=parse(x.slice(0,j),2),n=z.ends.filter(t=>t<=j).length;
    assert.deepEqual(q,{ends:z.ends.slice(0,n),reason:z.reason.slice(0,n),newcontext:z.newcontext.slice(0,n)});
    stats.prefix_checks++;
 }
 stats.ends_order2+=z.ends.length;stats.early_gain_order2+=z.reason.filter(Boolean).length;
 stats.ends_order1+=one.ends.length;stats.early_gain_order1+=one.reason.filter(Boolean).length;
 stats.gains_without_seen_context=(stats.gains_without_seen_context??0)+z.newcontext.filter(Boolean).length;
 stats.diff_fixed+=Number(z.ends.join()!=='8');
 stats.diff_order1+=Number(z.ends.join()!==one.ends.join());
 const c=[0,0,0,0];for(let i=1;i<x.length;i++)c[2*x[i-1]+x[i]]++;
 const k=JSON.stringify([x.reduce((a,b)=>a+b),c,one.ends]);
 if(!m.has(k))m.set(k,new Map());
 if(!m.get(k).has(z.ends.join()))m.get(k).set(z.ends.join(),[]);
 m.get(k).get(z.ends.join()).push(x.join(''));
}
stats.classes=m.size;
for(const c of m.values()){
 const n=[...c.values()].reduce((a,v)=>a+v.length,0);
 stats.multiclasses+=Number(n>1);
 if(c.size>1){stats.split++;stats.words_split+=n;if(!stats.witness)stats.witness=[...c.entries()].slice(0,2).map(([e,l])=>[e,l[0]]);}
}
console.log(JSON.stringify(stats,null,2));
