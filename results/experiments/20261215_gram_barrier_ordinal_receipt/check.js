function run() {
 const perm = a => a.length ? a.flatMap(x=>perm(a.filter(y=>y!==x)).map(r=>[x,...r])) : [[]];
 const names=["macro","last","barrier","target"], flips=[-1,1];
 function token(mode, prior, seq) {
   const i=seq.findIndex(x=>x[0]==="barrier");
   const ctx = mode==="strict" ? [] : mode==="cursor" ? seq.slice(0,i) : seq;
   const lookup = key => ctx.find(([k])=>k===key)?.[1] ?? null;
   return JSON.stringify([prior,lookup("macro"),lookup("last")]);
 }
 const accum=()=>({n:0,correct:{strict:0,inclusive:0,cursor:0},prefix:{strict:0,inclusive:0,cursor:0}});
 const all=accum(), both=accum(); let ineligible=0;
 for(const p of perm(names)) for(const prior of flips) for(const macro of flips) for(const last of flips) for(const target of flips){
   const b=p.indexOf("barrier");
   if(p.indexOf("target")<=b){ineligible++;continue;}
   const values={macro,last,target};
   const seq=p.map(k=>[k,values[k]??null]);
   const ref=JSON.stringify([prior,p.indexOf("macro")<b?macro:null,p.indexOf("last")<b?last:null]);
   const mutated=seq.map(([k,v],j)=>[k,j>b ? -v : v]);
   const groups=p.indexOf("macro")<b && p.indexOf("last")<b ? [all,both] : [all];
   for(const g of groups){
     g.n++;
     for(const m of Object.keys(g.correct)){
       const x=token(m,prior,seq);
       g.correct[m]+=Number(x===ref);
       g.prefix[m]+=Number(x===token(m,prior,mutated));
       const targetOnly=seq.map(([k,v])=>[k,k==="target"?-v:v]);
       if(x!==token(m,prior,targetOnly))throw new Error("target leak");
     }
   }
 }
 if(all.n+ineligible!==384 || all.n!==192 || both.n!==32 || all.correct.cursor!==all.n || all.prefix.cursor!==all.n)throw new Error("fixture invariant");
 return {all,both,ineligible};
}
console.log(JSON.stringify(run(), null, 2));
