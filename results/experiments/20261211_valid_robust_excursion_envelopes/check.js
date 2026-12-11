const W=8,ALPH=[-2,-1,1,2], TH=3;
function route(w){
 let lo=0,hi=0,s=0,h=0,n=0,app=0,edge=0,point=0,last=null;let v=[[0,0]];
 for(let i=0;i<w.length;i++){
   const k=i+1,x=ALPH[w[i]],strong=Math.abs(x)===2,alts=strong?[x]:[-1,1],p=[];
   for(const [z,g] of v)for(const d of alts){const q=z+d;p.push([q,g||(Math.abs(q)>=TH?Math.sign(q):0)]);}
   v=p;lo+=alts[0];hi+=alts.at(-1);s+=x;if(!h&&Math.abs(s)>=TH){h=Math.sign(s);point=k;}
   const force=v[0][1]&&v.every(a=>a[1]===v[0][1]);
   if(force&&!app)app=k;
   if(k>=3&&lo<0&&hi>0&&!edge)edge=k;
   if(k>=3&&lo<0&&hi>0&&force&&!n){n=k;last={lo,hi,first:v[0][1],app};}
 }
 return {n,app,edge,point,last};
}
function envelope(w){
 let lo=0,hi=0,fl=0,fu=0,n=0,app=0,edge=0,last=null;
 for(let i=0;i<w.length;i++){
  const t=i+1,x=ALPH[w[i]],strong=Math.abs(x)===2;
  lo+=strong?x:-1;hi+=strong?x:1;
  fl||=Math.abs(lo)>=TH?Math.sign(lo):0;fu||=Math.abs(hi)>=TH?Math.sign(hi):0;
  const first=fl===1?1:fu===-1?-1:0;
  if(first&&!app)app=t;
  if(t>=3&&lo<0&&hi>0&&!edge)edge=t;
  if(t>=3&&lo<0&&hi>0&&first&&!n){n=t;last={lo,hi,first,app};}
 }
 return {n,app,edge,last};
}
function audit(){
 let n=0,early=0,alias=0,hist=Array(9).fill(0);
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3);
   const {point,...a}=route(w),b=envelope(w),c=envelope(w.map(x=>x===1?2:x===2?1:x));
   if(JSON.stringify(a)!==JSON.stringify(b))throw Error('mismatch '+id);
   if(JSON.stringify(b)!==JSON.stringify(c))throw Error('alias '+id);
   alias++;hist[b.n]++;if(b.n){n++;early+=+(b.app<b.n);}
 }
 return {words:4**W,closures:n,certificationBeforeClosure:early,hist,weakSignSwapIdentical:alias};
}

console.log(JSON.stringify(audit()));
