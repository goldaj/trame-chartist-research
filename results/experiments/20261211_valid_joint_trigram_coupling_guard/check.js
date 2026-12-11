const C=24,W=8;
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
 let z=20261211, rnd=()=>{z^=z<<13;z^=z>>>17;z^=z<<5;return z>>>0;},n=25000;
 const modes=[[0,0,0],[0,1,0],[0,1,2],[.125,.125,0],[.125,.875,2],[.5,.5,0]];
 const out=modes.map(([past,future,delay])=>({past,future,delay,n,guarded:0,otherwise:0,jointNovel:0,contextDesync:0}));
 for(let i=0;i<n;i++){
   const x=Array.from({length:C+W},()=>rnd()>>>31),u=x.map(()=>rnd()/4294967296);
   for(let q of out){
      const w=x.map((v,j)=>2*v+(v^+(u[j]<(j<C+q.delay?q.past:q.future))));
      const a=route(w),b=route(w,true);
      q.guarded+=+(a.n>0);q.otherwise+=+(a.ung>0);q.jointNovel+=+(a.full>0);q.contextDesync+=+(a.n!==b.n);
   }
 }return out;
}
console.log(JSON.stringify(audit(),null,2));
