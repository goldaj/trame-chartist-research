'use strict';
function audit(Q){
 const grid=Array.from({length:Q*Q},(_,i)=>[Math.floor(i/Q),i%Q]);
 const dom=(a,b)=>a[0]>=b[0]&&a[1]>=b[1];
 const limits=F=>[Math.max(...F.map(a=>a[0])),Math.max(...F.map(a=>a[1]))];
 const kept=(F,v)=>F.filter(a=>!dom(v,a));
 const next=(F,v)=>F.some(a=>dom(a,v))?F:[...kept(F,v),v];
 const flags=(F,v)=>{
   const m=limits(F), n=kept(F,v).length, old=dom(m,v);
   return [old&&F.length-n>=2&&n>=1,old&&F.length>=2&&n===0];
 };
 const path=[],lookup=new Map();let witness=null;
 let antichains=0,probes=0,conflicts=0;
 function fronts(F=[],x=-1,y=Q){
   if(F.length){
     antichains++;
     const m=limits(F),peak=F.some(a=>a[0]===m[0]&&a[1]===m[1]);
     grid.forEach(v=>{
       const [p]=flags(F,v);
       const key=JSON.stringify([m,peak,F.length,v]);
       probes++;
       if(lookup.has(key)&&lookup.get(key).p!==p){
         conflicts++; if(!witness)witness={state:[m,peak,F.length],v,first:lookup.get(key),second:{p,F}};
       }else if(!lookup.has(key))lookup.set(key,{p,F});
     });
   }
   for(const v of grid) if(v[0]>x&&v[1]<y) fronts([...F,v],v[0],v[1]);
 }
 fronts();
 const stats={words:0,partial:0,full:0,both:0,partialEarlier:0,partialLater:0,independentPrefixes:0};
 function enumerate(F=[],p=0,f=0){
   if(path.length===5){
     const n=stats.words++;
     stats.partial+=!!p;stats.full+=!!f;stats.both+=!!p&&!!f;stats.partialEarlier+=!!p&&!!f&&p<f;stats.partialLater+=!!p&&!!f&&p>f;
     if(n%128===0){
       let pf=0,ff=0,prior=[];
       for(let j=0;j<path.length;j++){
         const v=path[j];
         const before=[...new Set(prior)].filter(a=>!prior.some(b=>a!==b&&dom(b,a)));
         const both=[...new Set([...prior,v])];
         const after=both.filter(a=>!both.some(b=>a!==b&&dom(b,a)));
         const join=before.filter(a=>!after.includes(a)).length;
         const remain=before.filter(a=>after.includes(a)).length;
         if(join>=2&&dom(limits(before),v)){if(remain&&!pf)pf=j+1;if(!remain&&!ff)ff=j+1;}
         prior.push(v);stats.independentPrefixes++;
       }
       if(p!==pf||f!==ff) throw Error('recalculation');
     }
     return;
   }
   for(const v of grid){
     const [a,b]=flags(F,v);
     path.push(v);enumerate(next(F,v),p||(a?path.length:0),f||(b?path.length:0));path.pop();
   }
 }
 enumerate();
 return {antichains,probes,conflicts,witness,stats};
}
console.log(JSON.stringify({g3:audit(3),g4:audit(4)},null,2));
