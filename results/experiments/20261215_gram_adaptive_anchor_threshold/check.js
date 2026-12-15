"use strict";
function paths(X){let A=[[]];for(const V of X){const B=[];for(const q of A)for(const v of V)if(!q.length||Math.abs(q.at(-1)-v)<=2)B.push([...q,v]);A=B;}return A;}
const e=(i,d)=>i+":"+Math.sign(d);
function full(p){const a=p[1],k=2+Math.abs(p[1]-p[0]);for(let i=2;i<p.length;i++){const d=p[i]-a;if(Math.abs(d)>=k)return e(i+1,d);}return "open";}
function parse(X,mode){
 const pairs=paths(X.slice(0,2));let U=new Map();
 const ins=(U,z)=>U.set(z.join(","),z);
 if(mode==="mix"){
  const A=new Set(pairs.map(p=>p[1])),K=new Set(pairs.map(p=>2+Math.abs(p[1]-p[0])));
  for(const a of A)for(const k of K)ins(U,[a,k,a,"open"]);
 }else for(const [x,a] of pairs)ins(U,[a,mode==="fixed"?3:2+Math.abs(a-x),a,"open"]);
 for(let i=2;i<X.length;i++){
    const V=new Map();
    for(const [a,k,p,v] of U.values())for(const x of X[i]){
       if(Math.abs(x-p)>2)continue;
       if(v!=="open")ins(V,[0,0,x,v]);
       else{
          const d=x-a;if(Math.abs(d)>=k)ins(V,[0,0,x,e(i+1,d)]);
          else ins(V,[a,k,x,"open"]);
       }
    }
    U=V;
 }
 return new Set([...U.values()].map(q=>q[3]));
}
const neq=(a,b)=>a.size!==b.size||[...a].some(x=>!b.has(x));
const O={words:729,cases:{}};
for(let w=0;w<729;w++){
 let q=w;const a=[];for(let i=0;i<6;i++){a.push(3*(q%3-1));q=Math.floor(q/3);}
 for(const gap of [0,2,4]){
   const X=a.map(c=>[c-1,c,c+1]);if(gap)X[gap-1]=[-4,-3,-2,-1,0,1,2,3,4];
   const p=paths(X),T=new Set(p.map(full)),E=parse(X,"exact"),M=parse(X,"mix"),F=parse(X,"fixed");
   if(neq(T,E)||[...E].some(x=>!M.has(x)))throw Error("exact mismatch");
   const v=O.cases[gap]??={compatible:0,mix_wrong:0,mix_invented:0,fixed_diff:0,example:null};
   v.compatible+=p.length>0;
   v.mix_wrong+=neq(M,T);v.mix_invented+=M.size-T.size;v.fixed_diff+=neq(F,T);
   if(neq(M,T))v.example??={a,extra:[...M].filter(x=>!T.has(x)),truth:[...T]};
 }
}
console.log(JSON.stringify(O,null,2));
