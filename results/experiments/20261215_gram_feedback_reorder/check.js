function run(){
 const perm=a=>a.length?a.flatMap(x=>perm(a.filter(y=>x!==y)).map(r=>[x,...r])):[[]];
 const order=[0,1,2,3], cohort=()=>({n:0,sign_diff:0,update_diff:0,commutative_diff:0,mutation_diff:0});
 const by_step=Array.from({length:4},cohort),ordered=cohort();
 const rec=(labels,ids)=>ids.reduce((s,j)=>(s+2*labels[j])/3,0);
 const sum=(labels,ids)=>ids.reduce((s,j)=>s+labels[j],0);
 for(const p of perm(order)) for(let mask=0;mask<16;mask++){
   const label=order.map(j=>(mask>>j)&1?1:-1);
   for(let i=0;i<4;i++){
     const arrival=p.slice(0,i+1), origin=arrival.slice().sort((x,y)=>x-y);
     const altered=label.map((x,j)=>arrival.includes(j)?x:-x);
     const a=rec(label,arrival),o=rec(label,origin);
     const groups=p.join()==="0,1,2,3"?[by_step[i],ordered]:[by_step[i]];
     for(const g of groups){
       g.n++;
       g.sign_diff+=Number(Math.sign(a)!==Math.sign(o));
       g.update_diff+=Number(Math.abs(a-o)>1e-12);
       g.commutative_diff+=Number(sum(label,arrival)!==sum(label,origin));
       g.mutation_diff+=Number(rec(altered,arrival)!==a||rec(altered,origin)!==o);
     }
   }
 }
 const total=Object.fromEntries(Object.keys(ordered).map(key=>[key,by_step.reduce((s,row)=>s+row[key],0)]));
 if(total.n!==1536||total.mutation_diff||total.commutative_diff||ordered.update_diff||!total.sign_diff)throw Error("invalid fixture");
 return {by_step,total,ordered};
}
console.log(JSON.stringify(run(), null, 2));
