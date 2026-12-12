const ck=x=>{if(!x)throw Error("bad invariant")};
const g=(x,y)=>x>y?1:x<y?-1:0;
const reps=(x)=>{const [ti,to,ai,ao]=x;return {t:[ti,to],r:[ai*to,ao*ti],a:[ai,ao]}};
const cmp=(x,y)=>g(x[0]*y[1],x[1]*y[0]);
function response(u,v){
  const x=reps(u),y=reps(v);
  for(const z of [x,y])ck(z.a[0]*z.t[1]*z.r[1]===z.a[1]*z.t[0]*z.r[0]);
  const s=cmp(y.t,x.t),r=cmp(y.r,x.r),a=cmp(y.a,x.a);
  ck(a!==0 || s===-r);
  return a!==0?"X":s>0?"+":s<0?"-":"flat";
}
function parse(items){
 let active=null;const out=[];
 for(const [i,x] of items.entries()){
   if(active){
    if(x==="X"||x==="?"){out.push([i,x]);active=null;continue;}
    if((x==="+"||x==="-")&&x!==active.x){out.push([i,active.x+x]);active=null;continue;}
    if(i-active.i>=3){out.push([i,"EXP"]);active=null;continue;}
   }else if(x==="+"||x==="-"){active={i,x};}
 }
 return {out,active};
}
const array=[];
for(let ti=1n;ti<=6n;ti++) for(let to=1n;to<=6n;to++)
for(let ai=1n;ai<=ti;ai++) for(let ao=1n;ao<=to;ao++) array.push([ti,to,ai,ao]);
let hist={};
for(const u of array) for(const v of array){
  const x=response(u,v); hist[x]=(hist[x]??0)+1;
}
const a=[6n,6n,3n,3n],b=[7n,5n,3n,3n],c=[5n,7n,3n,3n];
for(const x of [a,b,c])ck(x[0]+x[1]===12n && x[2]+x[3]===6n);
const l=parse([response(a,b),response(b,a)]),r=parse([response(a,c),response(c,a)]);
ck(l.out[0][1]==="+-"&&r.out[0][1]==="-+");
const A=[42189499000n,119020000000n,31608234000n,17948847500n];
const B=[25173803000n,118560000000n,25073803000n,24512105000n];
const [n,m]=[reps(A),reps(B)];
console.log(JSON.stringify({panels:array.length,pairs:array.length**2,hist,l,r,
   observed:{letter:response(A,B),submitted:cmp(m.t,n.t),relativeFill:cmp(m.r,n.r),awarded:cmp(m.a,n.a)}},null,2));
