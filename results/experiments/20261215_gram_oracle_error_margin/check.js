function experiment(){
const o={setups:0,below:0,at:0,above:0,aboveZeroTolerance:0,differentBudgets:0,example:null,checkedPairs:0};
for(let p=2;p<=7;p++)for(let n=2;n<=7;n++)for(let a=0;a<=p;a++)for(let b=0;b<=n;b++)for(let u=0;u<=a;u++)for(let v=0;v<=b;v++){
 const denominator=2*p*n,z=a*n+b*p,H=5*z-3*denominator;
 const q=Array(u).fill(5*n).concat(Array(v).fill(5*p)).sort((x,y)=>x-y);
 const ok=(p)=>{if(H<0)return -1;let running=0,k=0;while(k<p.length&&(running+=p[k])<=H)k++;return k;};
 const few=ok(q),all=ok([...q].reverse());
 const grouped=Array.from({length:u+v+1},()=>[]);
 for(let i=0;i<=u;i++)for(let j=0;j<=v;j++){grouped[i+j].push(5*(i*n+j*p)<=H);o.checkedPairs++;}
 const possible=Math.max(-1,...grouped.map((s,k)=>s.some(Boolean)?k:-1));
 const guaranteed=Math.max(-1,...grouped.map((s,k)=>s.every(Boolean)?k:-1));
 if(possible!==few||guaranteed!==all)throw Error("budgets");
 if(H===0&&(few!==0||all!==0))throw Error("exact threshold");
 o.setups++;o.below+=+(H<0);o.at+=+(H===0);o.above+=+(H>0);
 o.aboveZeroTolerance+=+(H>0&&q.length>0&&few===0);
 o.differentBudgets+=+(few!==all);
 if(few>all&&!o.example)o.example={p,n,a,b,u,v,oracle:z/denominator,possible:few,guaranteed:all,costs:[1/(2*p),1/(2*n)]};
}
return o;
}
console.log(JSON.stringify(experiment(), null, 2));
