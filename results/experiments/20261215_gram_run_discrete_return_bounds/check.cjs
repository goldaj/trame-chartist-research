function run(){
let P=[[]];for(let i=0;i<6;i++)P=P.flatMap(p=>[-2,-1,0,1,2].map(x=>[...p,x]));
function norm(p){const a=[];for(const x of p)if(x){
 const q=a.at(-1);if(q&&q[0]*x>0){q[0]+=x;q[1]++;}else a.push([x,1]);
}return a;}
function real(p){let x=0,back=0,cont=0;for(const d of p){const y=x+d;
 if(x!==0&&y===0)back=1;if(x!==0&&x*y<=0)cont=1;x=y;}
return [back,cont];}
function reach(t,u,k,skip){
 let cur=new Set([0]);
 for(let i=0;i<k;i++){let nx=new Set();for(const x of cur)for(const d of [1,2]){const v=x+d;if(v<=u&&v!==skip)nx.add(v);}
 cur=nx;}
 return cur.has(t);
}
function certificate(q){
 let x=0,possible=false,certain=false;
 for(const [w,k] of q){
  const y=x+w,u=Math.abs(w),t=Math.abs(x);
  if(x&&y===0){possible=true;certain=true;}
  if(x*y<0){
   for(let j=1;j<k;j++)if(j<=t&&t<=2*j&&k-j<=u-t&&u-t<=2*(k-j))possible=true;
   if(!reach(u,u,k,t))certain=true;
  }
  x=y;
 }
 return [possible,certain];
}
let all=new Map, coarse=new Map,nContOnly=0;
for(const p of P){
 const [b,c]=real(p),r=norm(p);nContOnly+=(c&&!b);
 for(const [H,key] of [[all,JSON.stringify(r)],[coarse,JSON.stringify(r.map(x=>x[0]))]]){
  const z=H.get(key)??{n:0,types:new Set(),r};z.n++;z.types.add(b);H.set(key,z);
 }
}
let err=0,unc=0,unt=0,yes=0;
for(const a of all.values()){
 const [p,c]=certificate(a.r);
 err+=+(p!==a.types.has(1)||c!==(!a.types.has(0)));
 unc+=p&&!c?a.n:0;unt+=!p?a.n:0;yes+=c?a.n:0;
}
if(err)throw Error("certificate");
return {total:P.length,classesWithCounts:all.size,classesWithout:coarse.size,ambiguousWithCounts:unc,ambiguousWithout:[...coarse.values()].reduce((s,z)=>s+(z.types.size===2?z.n:0),0),impossible:unt,certain:yes,continuousButNotObserved:nContOnly,violations:err};
}
console.log(JSON.stringify(run(),null,2));
