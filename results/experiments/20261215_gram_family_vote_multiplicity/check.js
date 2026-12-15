const run=()=>{
 function words(a,n){return n===0?[[]]:words(a,n-1).flatMap(w=>a.map(x=>[...w,x]));}
 function certify(v){const U=v.filter(x=>x===0).length,S=v.reduce((s,x)=>s+x,0);return S>U?1:S<-U?-1:0;}
 function orac(v){const u=v.filter(x=>x===0).length;const p=words([-1,1],u).map(w=>{let i=0;return Math.sign(v.reduce((s,x)=>s+(x||w[i++]),0));});return p.every(x=>x===p[0])?p[0]:0;}
 const m={test_cases:0,base_cert:0,copy_cert:0,opposite_cert:0,false_cert:0,lost_cert:0,oracle_disagreements:0};
 for(const w of words([-1,0,1],4))for(const n of words([1,2,3],4)){
   const data=w.flatMap((v,i)=>Array.from({length:n[i]},()=>[i,v]));
   const dedup=[...new Map(data).values()];const rev=[...new Map(data.slice().reverse()).values()];
   const c=certify(dedup),k=certify(data.map(x=>x[1]));m.test_cases++;
   if(c!==orac(w)||c!==certify(rev))m.oracle_disagreements++;
   m.base_cert+=Number(c!==0);m.copy_cert+=Number(k!==0);
   m.opposite_cert+=Number(k*c===-1);m.false_cert+=Number(c===0&&k!==0);m.lost_cert+=Number(c!==0&&k===0);
 }
 if(m.oracle_disagreements)throw Error('not invariant');
 return m;
};
console.log(JSON.stringify(run(),null,2));
