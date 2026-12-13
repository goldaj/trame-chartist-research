function run(){
 const emit=(p,u,n)=>p>n/2?"oui":p+u<=n/2?"non":"indéterminé";
 const out={};
 for(const n of [6,12]){
  const R={histograms:0,definitely_positive:0,definitely_not_positive:0,indeterminate:0,imputation_converts_unknown_to_no:0};
  for(let p=0;p<=n;p++)for(let m=0;m<=n-p;m++)for(let z=0;z<=n-p-m;z++){
   const u=n-p-m-z;const e=emit(p,u,n); const P=[p];
   if(n===6){P.length=0; for(let i=0;i<3**u;i++){let x=i, k=p;for(let j=0;j<u;j++){k+=Number(x%3===0);x=Math.floor(x/3)}P.push(k);}}
   else {let a=new Set([p]);for(let k=0;k<u;k++)a=new Set([...a].flatMap(x=>[x,x+1]));P.length=0;P.push(...a);}
   if(Math.min(...P)!==p||Math.max(...P)!==p+u)throw Error("interval");
   const q=new Set(P.map(x=>x>n/2));
   if(e!==(q.size===2?"indéterminé":q.has(true)?"oui":"non"))throw Error("verdict");
   R.histograms++;R[e==="oui"?"definitely_positive":e==="non"?"definitely_not_positive":"indeterminate"]++;
   R.imputation_converts_unknown_to_no+=Number(e==="indéterminé"&&emit(p,0,n)==="non");
  }
  out[n]=R;
 }
 return out;
}
console.log(JSON.stringify(run(),null,2));
