const C=6,W=3;
function t(w,i){const [x,y,z]=w.slice(i-2,i+1);return [16*x+4*y+z,4*(x>>1)+2*(y>>1)+(z>>1),4*(x&1)+2*(y&1)+(z&1)];}
function route(w,shift=false){
 const h=Array(64).fill(0),f=Array(8).fill(0),g=f.slice(), ctx=w.slice(0,C);
 const moved=ctx.map((x,j)=>(x&2)|(ctx[(j+C-1)%C]&1));
 for(let i=2;i<C;i++){const [x,y,z]=t(ctx,i);h[shift?t(moved,i)[0]:x]++;f[y]++;g[z]++;}
 let n=0,app=0,ung=0,full=0,margin=null;
 for(let i=C;i<C+W;i++){
   const k=i-C+1,[x,y,z]=t(w,i);
   if(h[x]&&!app)app=k;
   if(!h[x]&&!full)full=k;
   if(!h[x]&&f[y]&&g[z]){
      if(!ung)ung=k;
      if(app&&n===0){n=k;margin={f:f[y],g:g[z],prior:app};}
   }
 }
 return {n,app,ung,full,margin};
}
function audit(){
 let counts=Array(W+1).fill(0),reversal=0,ung=0,shift=0,complete=0,witness=null,seen=new Map();
 for(let id=0;id<4**(C+W);id++){
   const w=Array.from({length:C+W},(_,i)=>(id>>2*i)&3),q=route(w);
   counts[q.n]++;reversal+=+(q.n!==route(w.slice(0,C).concat(w.slice(C).reverse())).n);
   ung+=+(q.n!==q.ung);complete+=+(q.n!==q.full);shift+=+(q.n!==route(w,true).n);
   const k=w.slice(0,C).join('')+"|"+w.slice(C).sort((x,y)=>x-y).join(''),p=seen.get(k)??[];
   p[+(q.n>0)]??={w:w.join(''),...q};seen.set(k,p);
   if(!witness&&p[0]&&p[1])witness=p;
 }return {counts,reversal,ung,shift,complete,witness};
}
console.log(JSON.stringify(audit(),null,2));
