function run(){
 const x=Array.from({length:9},(_,i)=>i-4);
 function* fs(pool,n,start=0,p=[]){if(!n){yield p;return}for(let j=start;j<pool.length;j++)yield* fs(pool,n-1,j,p.concat(pool[j]));}
 const c=k=>Array.from({length:15},(_,j)=>j+1).filter(mask=>[1,2,4,8].filter(v=>mask&v).length===k).map(mask=>[1,2,3,4].filter((v,i)=>mask&(1<<i)));
 const dict=Object.fromEntries([1,2,3].map(k=>[k,c(k)]));
 function recon(d,z){return d.reduce((best,a)=>Math.abs(a-z)<Math.abs(best-z)?a:best,d[0]);}
 function err(v,u){return v.reduce((s,z,i)=>s+Math.abs(z-u[i]),0)}
 function fit(a,k){
   let best=Infinity,chosen=null;
   for(const d of dict[k]){const e=err(a,a.map(v=>recon(d,v)));if(e<best){best=e;chosen=d}}
   return [best,chosen];
 }
 const agg=Object.fromEntries(['train','unif','swap'].map(m=>[m,{base:0,adapt:0,better:0,worse:0,same:0}]));
 let n=0,changed=0,sizes={'2/2':0,'1/3':0,'3/1':0};
 for(const a of fs(x,7)){
    if(a[0]>=0||a.at(-1)<=0)continue;
    const neg=a.filter(v=>v<0).map(Math.abs),pos=a.filter(v=>v>0);
    const f=z=>[fit(neg,z),fit(pos,4-z)];
    const b=f(2);let A=b,k=2,e=b[0][0]+b[1][0];
    for(const j of [1,3]){const J=f(j),E=J[0][0]+J[1][0];if(E<e){A=J;k=j;e=E;}}
    n++;changed+=k!==2;sizes[k+'/'+(4-k)]++;
    function encode(f,p){return p.map(v=>v<0?-recon(f[0][1],-v):v>0?recon(f[1][1],v):0)}
    if(encode(A,x).some((z,i)=>Math.sign(z)!==Math.sign(x[i])))throw Error('sign');
    for(const [name,v] of [['train',a],['unif',x],['swap',a.map(v=>-v)]]){
       const c=agg[name],u=err(v,encode(b,v)),w=err(v,encode(A,v));
       if(name==='train'&&w>u)throw Error('objective');
       c.base+=u;c.adapt+=w;c[w<u?'better':w>u?'worse':'same']++;
    }
 }
 if(n!==5776||Object.values(agg).some(a=>a.better+a.worse+a.same!==n))throw Error('size');
 return {calibrations:n,changed,sizes,metrics:Object.fromEntries(Object.entries(agg).map(([m,a])=>[m,{...a,meanSymmetric:a.base/(n*(m==='unif'?9:7)),meanAdaptive:a.adapt/(n*(m==='unif'?9:7))}]))};
}

console.log(JSON.stringify(run(),null,2));
