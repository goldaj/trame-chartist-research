function deletion(w){return new Set([...w].map((_,i)=>w.slice(0,i)+w.slice(i+1)));}
function classify(w){
 const [a,b,c]=w.map(deletion),ab=[...a].filter(x=>b.has(x)),ac=[...a].filter(x=>c.has(x)),bc=[...b].filter(x=>c.has(x));
 return {pair:[ab,ac,bc],triple:ab.filter(x=>c.has(x)),closed:ab.length&&ac.length&&bc.length&&!ab.some(x=>c.has(x))};
}
function audit(){
 let n=5,M=2**n,s=Array.from({length:M},(_,x)=>x.toString(2).padStart(n,'0'));
 let totals={},earliest={},examples={},symmetry=0;
 for(let a of s)for(let b of s)for(let c of s){
   let prefix=0;
   for(let j=3;j<=n;j++){
     let w=[a.slice(0,j),b.slice(0,j),c.slice(0,j)],k=classify(w);
     let r=classify(w.map(u=>u.replaceAll('0','x').replaceAll('1','0').replaceAll('x','1')));
     if(Boolean(k.closed)!==Boolean(r.closed)||Boolean(k.closed)!==Boolean(classify([w[2],w[0],w[1]]).closed))symmetry++;
     if(!k.closed)continue;
     totals[j]=(totals[j]||0)+1;
     if(!prefix){prefix=j;examples[j]??={w,k};}
   }
   earliest[prefix]=(earliest[prefix]||0)+1;
 }
 return {words:M**3,totals,earliest,examples,symmetry};
}

console.log(JSON.stringify(audit(),null,2));
