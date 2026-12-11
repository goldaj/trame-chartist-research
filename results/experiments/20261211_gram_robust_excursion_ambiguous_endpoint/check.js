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
function audit(){
 let counts=Array(W+1).fill(0),reversal=0,force=0,end=0,raw=0,witness=null,seen=new Map();
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=route(w);
   counts[q.n]++;reversal+=+(q.n!==route(w.slice().reverse()).n);
   force+=+(q.n!==q.app);end+=+(q.n!==q.edge);raw+=+(q.n!==q.point);
   const k=w.slice().sort((x,y)=>x-y).join(''),p=seen.get(k)??[];
   p[+(q.n>0)]??={w:w.join(''),...q};seen.set(k,p);
   if(!witness&&p[0]&&p[1])witness=p;
 }return {counts,reversal,force,end,raw,witness};
}
console.log(JSON.stringify(audit(),null,2));
