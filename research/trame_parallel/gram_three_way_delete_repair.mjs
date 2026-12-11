const d=w=>[...w].map((_,i)=>w.slice(0,i)+w.slice(i+1));
function full(w){const m=w.map(d);return m[0].some(a=>m[1].includes(a)&&m[2].includes(a));}
function cut(w){
 const m=w.map(d),links=[[0,1],[0,2],[1,2]];
 if(full(w)||!links.every(([i,j])=>m[i].some(a=>m[j].includes(a))))return null;
 let sync=links.filter(([i,j])=>m[i].some((a,k)=>a===m[j][k])).length,repair=0,par=[0,0,0];
 for(let i=0;i<3;i++)for(let j=0;j<w[i].length;j++){
   let x=w.slice();x[i]=w[i].slice(0,j)+(w[i][j]==='0'?'1':'0')+w[i].slice(j+1);
   if(full(x)){repair++;par[i]++;}
 }
 return {sync,repair,channels:par.filter(Boolean).length};
}
function audit(){
 let n=5,M=2**n,s=Array.from({length:M},(_,x)=>x.toString(2).padStart(n,'0')),h={},r={},m={},example={},total=0;
 for(let a of s)for(let b of s)for(let c of s)for(let j=3;j<=n;j++){
   const w=[a.slice(0,j),b.slice(0,j),c.slice(0,j)],k=cut(w);if(!k)continue;
   h[k.sync]=(h[k.sync]||0)+1;r[k.repair]=(r[k.repair]||0)+1;m[k.channels]=(m[k.channels]||0)+1;
   example[k.repair]??={w,k};total++;break;
 }
 return {total,sync:h,repair:r,channels:m,example};
}

console.log(JSON.stringify(audit(),null,2));
