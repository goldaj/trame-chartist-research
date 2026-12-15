function run(){
 const x=Array.from({length:9},(_,i)=>i-4);
 function* fs(pool,n,start=0,p=[]){if(!n){yield p;return}for(let j=start;j<pool.length;j++)yield* fs(pool,n-1,j,p.concat(pool[j]));}
 const mid=(a,v)=>(a.filter(x=>x<v).length+a.filter(x=>x<=v).length)/(2*a.length);
 const bin=(a,v,n)=>Math.min(n-1,Math.floor(n*mid(a,v)));
 const signed=(a,v,k)=>v===0?0:Math.sign(v)*(1+bin(a.filter(t=>Math.sign(t)===Math.sign(v)).map(Math.abs),Math.abs(v),k));
 const blank=()=>({opposite:0,zero:0,within:0,any_opposite:0,used:{}}); 
 const outs={};let samples=0;
 for(const a of fs(x,7)){
  if(a[0]>=0||a.at(-1)<=0)continue;
  samples++;
  for(const n of [5,9])for(const kind of ['global','signed']){
   const key=n+'_'+kind,s=outs[key]??(outs[key]=blank()),K=(n-1)/2;
   const code=(a,v)=>kind==='global'?bin(a,v,n):signed(a,v,K);
   const v=x.map(t=>code(a,t));
   if(v.some((q,i)=>q!==code(a.map(t=>t*3),x[i]*3)))throw Error('scale');
   if(kind==='signed'&&v.some((q,i)=>Math.sign(q)!==Math.sign(x[i])))throw Error('sign');
   const used=new Set(v).size;if(used>n)throw Error('budget');
   s.used[used]=(s.used[used]||0)+1;
   let op=false;
   for(let i=0;i<x.length;i++)for(let j=i+1;j<x.length;j++)if(v[i]===v[j]){
    if(x[i]*x[j]<0){s.opposite++;op=true}
    else if(x[i]*x[j]===0)s.zero++;
    else s.within++;
   }
   if(op)s.any_opposite++;
  }
 }
 if(samples!==6435-2*330+1)throw Error('size');
 return {samples,pairs_per_sample:{opposite:16,zero:8,within:12},arms:outs};
}

console.log(JSON.stringify(run(),null,2));
