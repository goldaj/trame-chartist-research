const W=8,M=[[1,-2,0,1],[1,0,-2,1],[1,0,2,1],[1,2,0,1]];
function cut(w){
 let a=1,b=0,c=0,d=1,seen=0;
 for(let i=0;i<w.length;i++){
  const [p,q,r,z]=M[w[i]],n=i+1,S=2**n;
  [a,b,c,d]=[p*a+q*c,p*b+q*d,r*a+z*c,r*b+z*d];
  const lo=Math.abs(a)+Math.abs(c),hi=Math.abs(b)+Math.abs(d),N=Math.max(lo,hi),T=Math.abs(a+d);
  const stable=T*S<S*S+1;
  if(seen&&stable&&N>S)return {n,age:n-seen,trace:T,norm:N,lead:Math.sign(lo-hi)};
  if(!seen&&stable&&N<=S)seen=n;
 }
 return null;
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=cut(w);
   counts[q?.n??0]++;rev+=+(q?.n!==cut(w.slice().reverse())?.n);
   const k=w.slice().sort((x,y)=>x-y).join('');
   const g=patterns.get(k)??[null,null];patterns.set(k,g);
   g[+(q!==null)]??={w:w.join(''),q};
   if(!witness&&g[0]&&g[1])witness={key:k,control:g[0],cut:g[1]};
 }
 return {counts,witness,rev};}
function inspect(){
 let all=0,unguarded=0,freeEarlier=0,rowDiff=0,realRowDiff=0,disagree=0,prefixes=0,flat={};
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=cut(w);
   const transposeReverse=w.map(x=>[1,0,3,2][x]).reverse();
   rowDiff+=+((q?.n??0)!==(cut(w.map(x=>[1,0,3,2][x]))?.n??0));
   let a=1,b=0,c=0,d=1,seen=false,first=0,rowSeen=false,rowCut=0;
   for(let i=0;i<W;i++){
     let [p,t,r,z]=M[w[i]];[a,b,c,d]=[p*a+t*c,p*b+t*d,r*a+z*c,r*b+z*d];
     const S=2**(i+1),T=Math.abs(a+d),N=Math.max(Math.abs(a)+Math.abs(c),Math.abs(b)+Math.abs(d));
     if(a*d-b*c!==1)throw Error('wrong det');
     const rho=(T<=2?1:(T+Math.sqrt(T*T-4))/2)/S;
     const stable=T*S<S*S+1;
     if(stable!==(rho<1))disagree++;
     const R=Math.max(Math.abs(a)+Math.abs(b),Math.abs(c)+Math.abs(d));
     if(!rowCut&&rowSeen&&stable&&R>S)rowCut=i+1;
     if(stable&&R<=S)rowSeen=true;
     if(!first&&seen&&N>S)first=i+1;
     if(stable&&N<=S)seen=true;prefixes++;
   }
   realRowDiff+=+(rowCut!==(q?.n??0));unguarded+=+!!first;freeEarlier+=+(first>0&&(!q||first<q.n));
   if(q){all++;const S=2**q.n;const k=[q.n,q.age,Math.ceil(8*(q.norm-S)/S),q.lead].join(',');flat[k]=(flat[k]??0)+1;}
 }
 return {all,unguarded,freeEarlier,rowDiff,realRowDiff,disagree,prefixes,fields:Object.keys(flat).length};
}
const r=inspect();if(r.all!==4712||r.disagree!==0||r.realRowDiff!==6944||r.rowDiff!==0||r.freeEarlier!==44)throw Error('fixture');if(typeof console!=='undefined')console.log(JSON.stringify(r));