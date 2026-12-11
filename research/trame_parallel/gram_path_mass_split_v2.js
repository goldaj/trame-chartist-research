// GRAM: the best single regime path and all paths can favour different final regimes.
const W=9;
function read(w,k=5){
 let u=1,v=1,p=1,q=1;
 for(let i=0;i<w.length;i++){
    const a=3-Number(w[i]),b=1+Number(w[i]);
    [u,v,p,q]=[a*(k*u+v),b*(u+k*v),a*Math.max(k*p,q),b*Math.max(p,k*q)];
    if(i>=3&&(u-v)*(p-q)<0)return [i+1,Math.sign(u-v),u,v,p,q];
 }
 return [0,0,0,0,0,0];
}
function brute(w){
 let u=0,v=0,p=0,q=0;
 for(let bits=0;bits<1<<w.length;bits++){
    let weight=1,j=0;
    for(let i=0;i<w.length;i++){
      const s=(bits>>i)&1,x=Number(w[i]);
      weight*=s?1+x:3-x;
      if(i&&s===j)weight*=5;
      j=s;
    }
    if(j){v+=weight;q=Math.max(q,weight);}else{u+=weight;p=Math.max(p,weight)}
 }
 return [u,v,p,q]
}
function histogram(w){return [...w].sort().join('')}
function audit(){
 const bins={},signs={},rows={};let swapped=0,stability=0,null_violations=0,fixture=null;
 for(let i=0;i<3**W;i++){
   const w=i.toString(3).padStart(W,'0'), [n,x,u,v,p,q]=read(w);
   bins[n]=(bins[n]??0)+1;
   let mirror=[...w].map(c=>2-Number(c)).join('');
   const [m,y]=read(mirror);if(m!==n||y!==-x)swapped++;
   if(read(w,1)[0])null_violations++;
   if(n){signs[x]=(signs[x]??0)+1;
     const a=w.slice(0,n);for(let z of ['000','111','222'])if(String(read(a+z))!==String([n,x,u,v,p,q]))stability++;
   }
   for(let j=4;j<=W&&!fixture;j++){
     if(n&&n<j)break;
     const a=w.slice(0,j),key=[j,a[0],a.at(-1),histogram(a)].join(',');
     const r={w:a,close:n===j};
     if(rows[key]&&rows[key].close!==r.close)fixture=[rows[key],r];
     rows[key]=r;
   }
 }
 if(!fixture||swapped||stability||null_violations)throw Error('failed synthetic preconditions');
 const winner=fixture.find(x=>x.close);
 const b=brute(winner.w);
 if(String(b)!==String(read(winner.w).slice(2).map((w,i)=>w/(i<2?6:5))))throw Error('path enumeration mismatch');
 return {fixtures:3**W,bins,signs,fixture,brute_path_weights:b,swapped,stability,null_violations};
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));
