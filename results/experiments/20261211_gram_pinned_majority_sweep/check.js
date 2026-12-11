const W=8;
function sweep(w,mode, unpin=false){
 const x=w.map(v=>v>=2?1:-1),y=x.slice(),n=x.length;
 for(let j=1;j<n-1;j++){
  const i=mode<0?n-1-j:j;
  if(!unpin&&(w[i]===0||w[i]===3))continue;
  const z=mode===0?x:y;y[i]=Math.sign(z[i-1]+z[i]+z[i+1]);
 }
 return y.reduce((a,b)=>a+b,0);
}
function route(w,unpin=false){
 let n=0,app=0,ung=0,sync=0,last=null;
 for(let k=3;k<=w.length;k++){
   const p=w.slice(0,k), f=sweep(p,1,unpin),r=sweep(p,-1,unpin),q=sweep(p,0,unpin),raw=p.reduce((a,b)=>a+(b>=2?1:-1),0);
   if(q*raw<0&&!sync)sync=k;
   if(f*r<0){if(!ung)ung=k;if(app&&!n){n=k;last={f,r,q,app};}}
   if(!app&&f*r>0)app=k;
 }
 return {n,app,ung,sync,last};
}
function audit(){
 let counts=Array(W+1).fill(0),reversal=0,ung=0,pins=0,sync=0,witness=null,seen=new Map();
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=route(w);
   counts[q.n]++;reversal+=+(q.n!==route(w.slice().reverse()).n);
   ung+=+(q.n!==q.ung);pins+=+(q.n!==route(w,true).n);sync+=+(q.n!==q.sync);
   const k=w.slice().sort((x,y)=>x-y).join(''),p=seen.get(k)??[];
   p[+(q.n>0)]??={w:w.join(''),...q};seen.set(k,p);
   if(!witness&&p[0]&&p[1])witness=p;
 }return {counts,reversal,ung,pins,sync,witness};
}
console.log(JSON.stringify(audit(),null,2));
