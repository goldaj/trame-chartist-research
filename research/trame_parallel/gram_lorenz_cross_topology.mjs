const fac=n=>n<=1?1:n*fac(n-1);
function words(n){
 const r=[];function go(w){if(w.length===n){let c=[1,2,3,4].map(v=>w.filter(x=>x===v).length);r.push({w,weight:fac(n)/c.reduce((x,k)=>x*fac(k),1)});return;}for(let v=w.at(-1)||1;v<=4;v++)go([...w,v]);}go([]);return r;
}
function signCross(a,b){
 let A=a.reduce((s,x)=>s+x,0),B=b.reduce((s,x)=>s+x,0),p=0,q=0,d=[];
 for(let i=0;i<a.length-1;i++){p+=a[i];q+=b[i];d.push(p*B-q*A);}
 const z=d.filter(Boolean).map(Math.sign);
 return {d,close:z.includes(1)&&z.includes(-1),first:z[0]||0};
}
function audit(){
 let n=4,g=words(n),h={},hist={},example={},balanceCross={};
 for(let a of g)for(let b of g){
   const f=signCross(a.w,b.w);if(!f.close)continue;
   const keys=f.d.map(Math.sign).map(x=>x===1?'+':x===-1?'-':'0').join('');
   const z=f.d.filter(Boolean).map(Math.sign), flips=z.slice(1).filter((x,i)=>x!==z[i]).length;
   const end=f.d.findIndex(x=>Math.sign(x)===-f.first)+1;
   let w=a.weight*b.weight;h[keys]=(h[keys]||0)+w;hist[end]=(hist[end]||0)+w;balanceCross[flips]=(balanceCross[flips]||0)+w;
   example[keys]??=[a.w,b.w,f.d];
 }
 return {patterns:h,crossingRank:hist,flips:balanceCross,example};
}

console.log(JSON.stringify(audit(),null,2));
