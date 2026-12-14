'use strict';
const assert=require('node:assert/strict');
function parse(x,type) {
 let s=0,n=0,ends=[];
 for(let i=1;i<x.length;i+=2){
    n++;
    const d=x[i]-x[i-1];
    if(type==='diff')s+=d;
    if(type==='sum')s+=x[i]+x[i-1];
    if(type==='cadence')s+=Math.abs(d);
    if(Math.abs(s)>=4||n===3){ends.push(i+1);n=0;s=0;}
 }
 return ends;
}
const stats={n:4096,prefix_checks:0,differs_fixed:0,differs_sum:0,differs_cadence:0,cells:0,multiword_cells:0,split_cells:0,words_in_split_cells:0};
const map=new Map();
for(let w=0;w<4096;w++){
 const x=Array.from({length:12},(_,i)=>(w>>i)&1?1:-1);
 const y=parse(x,'diff');assert.deepEqual(y,parse(x.map(v=>-v),'diff'));
 for(let h=0;h<=x.length;h++){assert.deepEqual(parse(x.slice(0,h),'diff'),y.filter(v=>v<=h));stats.prefix_checks++;}
 const sum=parse(x,'sum'),cad=parse(x,'cadence');
 stats.differs_fixed+=Number(y.join()!=='6,12');
 stats.differs_sum+=Number(y.join()!==sum.join());
 stats.differs_cadence+=Number(y.join()!==cad.join());
 const histogram=[0,0,0,0],coarse=[],counts=[0,0];
 for(let i=1;i<12;i++){
   histogram[2*Number(x[i-1]>0)+Number(x[i]>0)]++;
   if(i%2){coarse.push(x[i-1]+x[i]);const d=x[i]-x[i-1];if(d)counts[Number(d>0)]++;}
 }
 const k=JSON.stringify([histogram,coarse,counts,cad]);
 if(!map.has(k))map.set(k,new Map());
 if(!map.get(k).has(y.join()))map.get(k).set(y.join(),[]);
 map.get(k).get(y.join()).push(x.map(v=>v>0?'+':'-').join(''));
}
stats.cells=map.size;
for(const c of map.values()){
 const n=[...c.values()].reduce((a,v)=>a+v.length,0);
 stats.multiword_cells+=Number(n>1);
 if(c.size>1){stats.split_cells++;stats.words_in_split_cells+=n;
   if(!stats.witness)stats.witness=[...c.entries()].map(([ends,ws])=>[ends,ws[0]]);
 }
}
console.log(JSON.stringify(stats,null,2));
