const rot=(s,k)=>s.slice(k)+s.slice(0,k);
function code(w){
 if(w.length!==8)throw Error("8 observed steps required");
 let motif=w,phase=0;
 for(let k=1;k<8;k++){const r=rot(w,k);if(r<motif){motif=r;phase=k;}}
 return [motif,phase];
}
function run(){
 const systems={chronological:w=>w,motif:w=>code(w)[0],anchored:w=>code(w).join(':')};
 const acc={};
 for(const [k,f] of Object.entries(systems)){
   let cells=new Map(), last=0, causal=0, nullKnown=0, nullLast=0, invariance=0;
   for(let j=0;j<256;j++){
     const w=j.toString(2).padStart(8,'0'), [m,p]=code(w), d=rot(m,(8-p)%8);
     if(d!==w)throw Error("inverse");
     const g=f(w);
     if(!cells.has(g))cells.set(g,{cyclic:[0,0],independent:[0,0]});
     const c=cells.get(g);
     c.cyclic[+w[0]]++; last+=Number(w[7]===w[0]); causal+=Number(d[0]===w[0]);
     for(const z of ["0","1"]){
       c.independent[+z]++;
       invariance+=Number(f((w+z).slice(0,8))===g);
       nullKnown+=Number(d[0]===z); nullLast+=Number(w[7]===z);
     }
   }
   const exact=kind=>Array.from(cells.values()).reduce((s,c)=>s+Math.max(...c[kind]),0);
   acc[k]={codes:cells.size,cyclicOracle:exact('cyclic'),independentOracle:exact('independent'),invariance,cyclicPersistence:last,independentPersistence:nullLast};
   if(k==="anchored"){acc[k].cyclicCausal=causal;acc[k].independentCausal=nullKnown;}
 }
 if(acc.motif.codes!==36||acc.anchored.codes!==256||acc.anchored.cyclicCausal!==256||acc.motif.independentOracle!==256)throw Error("invariant");
 return acc;
}

console.log(JSON.stringify(run(),null,2));
