function maximum(w){const m=Math.max(...w);return w.filter(x=>x===m).length===1?w.indexOf(m):-1;}
function stationary(a){const t=[];for(let i=0;i<3;i++){const [j,k]=[0,1,2].filter(x=>x!==i);t[i]=a[j][i]*a[k][i]+a[j][i]*a[k][j]+a[j][k]*a[k][i];}
 const b=a.map((r,i)=>t[i]*r.reduce((x,y)=>x+y));
 for(let i=0;i<3;i++)if(t.reduce((sum,z,j)=>sum+z*a[j][i],0)!==b[i])throw Error('stationary');return b;}
function cut(w){const a=[[1,1,1],[1,1,1],[1,1,1]];
 let prior=false;for(let n=2;n<=w.length;n++){
  a[w[n-2]][w[n-1]]++;
  const enter=[0,1,2].map(i=>a.reduce((s,r)=>s+r[i],0));
  const b=stationary(a),u=maximum(enter),v=maximum(b);
  if(n>=4&&prior&&u>=0&&v>=0&&u!==v)return{n,u,v,enter,b};
  prior=u>=0&&u===v;
 }return null;}
function audit(){let counts={},bags={},collision=null,flat=0,numerical=0;
for(let i=0;i<19683;i++){let w=Array.from({length:9},(_,k)=>Math.floor(i/3**k)%3),r=cut(w);
 const p=cut(w.map(x=>(x+1)%3));
 if((r?.n??0)!==(p?.n??0)||r&&((r.u+1)%3!==p.u||(r.v+1)%3!==p.v))throw Error('label');
 if(w.every(x=>x===w[0])){if(r)throw Error('constant');flat++;}
 if(r){counts[r.n]=(counts[r.n]??0)+1;const t=cut(w.slice(0,r.n));if(JSON.stringify(r)!==JSON.stringify(t))throw Error('causal');}
 if(!collision){let k=w.slice().sort((x,y)=>x-y).join('');bags[k]??={};bags[k][r?'yes':'no']??={w,r};if(bags[k].yes&&bags[k].no)collision=bags[k];}
}return{total:19683,counts,flat,collision};
}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));