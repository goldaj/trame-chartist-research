function row(a){return a.map(r=>r.slice().sort((x,y)=>x-y));}
function col(a){return [a[0].map((x,i)=>Math.min(x,a[1][i])),a[0].map((x,i)=>Math.max(x,a[1][i]))];}
function cut(a,b){for(let n=2;n<=a.length;n++){const q=[a.slice(0,n),b.slice(0,n)],l=col(row(q)),r=row(col(q));
const d=l.flat().map((x,i)=>x-r.flat()[i]);
if(d.some(Boolean)){const x=l.flat(),y=r.flat();
if(x[0]!==y[0]||x[x.length-1]!==y[y.length-1]||d.reduce((a,b)=>a+b)!==0)throw Error('control');
return {n,l,r,d,l1:d.reduce((s,x)=>s+Math.abs(x),0)};}}
return null;}
function audit(){let counts={},bags={},collision=null,flat=0,monotone=0;
for(let i=0;i<59049;i++){let w=Array.from({length:10},(_,k)=>Math.floor(i/3**k)%3),a=w.slice(0,5),b=w.slice(5),z=cut(a,b);
 if(a.every((x,j)=>x===b[j])){if(z)throw Error('identity');flat++;}
 if(a.every((x,j)=>x<=b[j])||a.every((x,j)=>x>=b[j])){if(z)throw Error('dominance');monotone++;}
 if(z){counts[z.n]=(counts[z.n]??0)+1;
  if(JSON.stringify(z)!==JSON.stringify(cut(a.slice(0,z.n),b.slice(0,z.n))))throw Error('causal');}
 if(!collision){let k=[a,b].map(x=>x.slice().sort((x,y)=>x-y).join('')).join(':');bags[k]??={};bags[k][z?'yes':'no']??={a,b,z};if(bags[k].yes&&bags[k].no)collision=bags[k];}
}return{total:59049,counts,flat,monotone,collision};
}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));