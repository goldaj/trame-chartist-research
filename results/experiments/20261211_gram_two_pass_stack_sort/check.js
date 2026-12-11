const W=8;
function pass(w){const s=[],o=[];for(const x of w){while(s.length&&s.at(-1)<x)o.push(s.pop());s.push(x);}while(s.length)o.push(s.pop());return o;}
function sorted(w){return w.every((x,i)=>!i||w[i-1]<x);}
function cut(w){let n=0,f=0,all=0,gap=0,g=0;const r=w.map((x,i)=>W*x+i);
 for(let i=3;i<=W;i++){
  const p=pass(r.slice(0,i));if(sorted(p))continue;
  if(!f)f=i;
  if(!sorted(pass(p))){if(!g)g=i;continue;}
  if(!n){n=i;gap=i-f;all=p.reduce((a,x,j)=>a+p.slice(0,j).filter(y=>y>x).length,0);}
 }return {n,f,g,gap,all};
}
function audit(){
 let counts=Array(W+1).fill(0),d=0,r=0,alias=0,witness=null,seen=new Map();
 for(let id=0;id<4**W;id++){const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=cut(w);
   counts[q.n]++;d+=+(q.n!==q.f);r+=+(q.n!==cut(w.slice().reverse()).n);alias+=+(q.n>0&&q.all===1);
   const k=w.slice().sort((x,y)=>x-y).join(''),p=seen.get(k)??[];
   p[+(q.n>0)]??={w:w.join(''),...q};seen.set(k,p);
   if(!witness&&p[0]&&p[1])witness=p;
 }return {counts,frontiers_vs_one_failure:d,frontiers_vs_reverse:r,closed_one_inversion:alias,witness};
}console.log(JSON.stringify(audit(),null,2));
