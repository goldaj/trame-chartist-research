const L=12;
function route(w,policy){
 const closed=[],out=[];
 for(let i=0,start=0,last=0,mode=false;i<w.length;i++){
   if(i===start){
    mode=policy==='adapt'?closed.length>=2&&closed.at(-1)===closed.at(-2):
         policy==='raw2'?i>=2&&w[i-1]===w[i-2]:
         policy==='clock'?out.length%2===1:policy==='break';
   }
   const hit=last!==0&&((w[i]!==last)===mode);last=w[i];
   if(hit||i-start===5){out.push([i-start+1,+hit,+mode]);if(hit)closed.push(last);start=i+1;last=0;}
 }
 return out;
}
function audit(){
 const ps=["adapt","echo","break","clock","raw2"],stats={};
 for(let a=1;a<=3;a++){
  let sum=0;const H=Object.fromEntries(ps.map(s=>[s,new Array(6*2*2).fill(0)]));
  for(let id=0;id<2**L;id++){
   const w=Array.from({length:L},(_,i)=>(id>>i)&1?1:-1);
   let weight=1;
   for(let i=1;i<L;i++)weight*=w[i]===w[i-1]?a:4-a;
   sum+=weight;
   for(let s of ps)for(let [n,h,m] of route(w,s))H[s][4*(n-1)+2*h+m]+=weight;
  }
  if(sum!==2*4**(L-1))throw Error('weight');
  const aggregate={};for(let s of ps){const z=H[s];const total=z.reduce((a,b)=>a+b,0);
   aggregate[s]={closed:z.reduce((a,b,i)=>a+(i%4>=2?b:0),0)/total,
       mean:z.reduce((a,b,i)=>a+(Math.floor(i/4)+1)*b,0)/total,
       rupture:z.reduce((a,b,i)=>a+(i%2===1?b:0),0)/total};
  }
  stats[a]={sum,aggregate};
 }
 return stats;
}
const r=audit(); if(r[1].aggregate.adapt.closed>r[1].aggregate.clock.closed||r[3].aggregate.adapt.closed<r[3].aggregate.clock.closed||Math.abs(r[2].aggregate.adapt.closed-r[2].aggregate.clock.closed)>1e-12)throw Error('fixture');console.log(JSON.stringify(r));
