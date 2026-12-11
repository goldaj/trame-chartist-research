function cut(w){const cs=[0];for(let x of w)cs.push(cs.at(-1)+x);
 for(let n=4;n<=w.length;n++){
  for(let k=2;2*k<=n;k++){
   let best=null,options=0;
   for(let i=0;i+2*k<=n;i++)for(let j=i+k;j+k<=n;j++){
    const d=(cs[j+k]-cs[j])-(cs[i+k]-cs[i]);
    if(Math.abs(d)>=2){if(!best)best={i,j,d};options++;}
   }
   if(best)return {n,k,...best,options};
  }
 }
 return null;}
function audit(){let all={},rare={},hist={},example=null,flat=0;
for(let i=0;i<4096;i++){let w=Array.from({length:12},(_,j)=>(i>>j)&1),r=cut(w),t=cut(w.map(x=>1-x));
if((r?.n??0)!==(t?.n??0)||(r?.k??0)!==(t?.k??0))throw Error('mirror');
if(w.every(x=>x===w[0])){if(r)throw Error('constant');flat++;}
if(r){all[r.k]=(all[r.k]??0)+1;
if(JSON.stringify(r)!==JSON.stringify(cut(w.slice(0,r.n))))throw Error('causal');
if(r.k>2)rare[r.n]=(rare[r.n]??0)+1;}
if(!example){
 const k=w.reduce((x,y)=>x+y);
 hist[k]??={};const role=r&&r.k>2?'late':'other';hist[k][role]??={w,r};
 if(hist[k].late&&hist[k].other)example=hist[k];
}
}return{total:4096,all,rare,flat,example};}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));