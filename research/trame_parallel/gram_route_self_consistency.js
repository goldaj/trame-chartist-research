const W=8,ALPH=[-2,-1,1,2];
function cut(w){
 let sum=w[0],x0=Math.sign(w[0]),end=[0,0],claims=[0,0];
 for(let i=1;i<w.length;i++){
  sum+=w[i];const r=+(Math.sign(w[i])!==Math.sign(w[i-1]));
  if(!end[r]&&Math.abs(w[i])===2){
    end[r]=i+1;claims[r]=Math.sign(sum)*x0;
  }
  if(end[0]&&end[1]){
    return {n:i+1,end,claims,none:claims[0]<0&&claims[1]>0,two:claims[0]>0&&claims[1]<0};
  }
 }
 return null;
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0,two=0,amb=0;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),z=w.map(x=>ALPH[x]),q=cut(z),b=q?.none?q.n:0;
   counts[b]++;const q2=cut(z.slice().reverse());rev+=+(b!==(q2?.none?q2.n:0));two+=+(q?.two??false);amb+=+(q!==null);
   const k=w.slice().sort((x,y)=>x-y).join('');
   const g=patterns.get(k)??[null,null];patterns.set(k,g);
   g[+(b!==0)]??={w:w.join(''),q};
   if(!witness&&g[0]&&g[1])witness={key:k,control:g[0],cut:g[1]};
 }
 return {counts,witness,rev,two,amb};}
const r=audit(); if(r.counts.join()!=='62046,0,0,0,1024,768,672,560,466'||r.rev!==6796||r.two!==2918)throw Error('fixture');console.log(JSON.stringify(r));
