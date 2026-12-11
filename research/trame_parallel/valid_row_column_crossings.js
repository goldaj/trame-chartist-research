function q(a,b){const x=a.slice().sort((x,y)=>x-y),y=b.slice().sort((x,y)=>x-y),l=x.map((v,i)=>Math.min(v,y[i])),u=x.map((v,i)=>Math.max(v,y[i]));
 const m=a.map((v,i)=>Math.min(v,b[i])).sort((x,y)=>x-y),z=a.map((v,i)=>Math.max(v,b[i])).sort((x,y)=>x-y);
 let gap=0,rule=0;for(let i=0;i<a.length;i++){if(l[i]<m[i]||u[i]>z[i])throw Error('pointwise');gap+=z[i]-u[i];}
 for(const h of [1,2]){let up=0,down=0;for(let i=0;i<a.length;i++){if(a[i]>=h&&b[i]<h)up++;if(b[i]>=h&&a[i]<h)down++;}rule+=Math.min(up,down);}
 if(gap!==rule||l.reduce((s,v,i)=>s+Math.abs(v-m[i])+Math.abs(u[i]-z[i]),0)!==2*gap)throw Error('identity');
 return gap;}
function audit(){let assessed=0,close=0,strictCross=0,crossOnly=0,exactFromBag=0;const by={};
for(let i=0;i<59049;i++){let w=Array.from({length:10},(_,k)=>Math.floor(i/3**k)%3),first=0,c=0;
 const a=w.slice(0,5),b=w.slice(5);
 for(let n=2;n<=5;n++){let aa=a.slice(0,n),bb=b.slice(0,n),k=q(aa,bb);assessed++;if(!first&&k){first=n;by[n]=(by[n]??0)+1;}
 if(k){const counts=Array(9).fill(0);for(let j=0;j<n;j++)counts[3*aa[j]+bb[j]]++;
 const p=Math.min(counts[3]+counts[6],counts[1]+counts[2])+Math.min(counts[6]+counts[7],counts[2]+counts[5]);if(p!==k)throw Error('bag');exactFromBag++;}
 if(!c&&aa.some((v,j)=>v>bb[j])&&aa.some((v,j)=>v<bb[j]))c=n;}
 if(c)strictCross++;if(c&&!first)crossOnly++;if(first)close++;
}return{assessed,close,strictCross,crossOnly,exactFromBag,by};}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));