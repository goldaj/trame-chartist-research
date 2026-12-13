function main(){
function* words(n,a=[]){
 if(!n){yield a;return;}
 for(let v=-4;v<=4;v++)yield* words(n-1,[...a,v]);
}
function* multis(n,a=[],lo=-4){
 if(!n){yield a;return;}
 for(let v=lo;v<=4;v++)yield* multis(n-1,[...a,v],v);
}
function* perms(g,w=[]){
 if(!g.length){yield w;return;}
 for(let i=0;i<g.length;i++){
   if(i&&g[i]===g[i-1])continue;
   yield* perms([...g.slice(0,i),...g.slice(i+1)],[...w,g[i]]);
 }
}
function analyse(b,g,details=false){
 const n=b.length,B=[];let s0=0;
 for(const x of b){s0+=x;B.push(s0);}
 const counts={},signs=new Set(),paths=[],cert=[];
 let open=0;
 function judge(x,z){return Math.sign(x*z)<0?Math.sign(z):0;}
 for(const p of perms(g)){
  let s=0,h=null;const Z=[];
  for(let i=0;i<n;i++){
   s+=p[i];const total=B[i]+s;Z.push(total);
   if(h===null&&judge(B[i],total))h=[i+1,Math.sign(total)];
  }
  if(h===null)open++;
  else{const k=h.join(":");counts[k]=(counts[k]||0)+1;signs.add(h[1]);}
  if(details)paths.push({p,total:Z,first:h});
 }
 const bounds=[];
 for(let i=1;i<=n;i++){
  const lo=B[i-1]+g.slice(0,i).reduce((a,b)=>a+b,0),hi=B[i-1]+g.slice(n-i).reduce((a,b)=>a+b,0);
  bounds.push([lo,hi]);if(judge(B[i-1],lo)&&judge(B[i-1],lo)===judge(B[i-1],hi))cert.push(i);
 }
 if(cert.length&&open)throw Error("broken implication");
 return {open,signs:[...signs].sort(),counts,cert,bounds,...(details?{paths}: {})};
}
const fixed=[1,-2,2,-1],fixture=analyse(fixed,[-4,1,1,1],true);
if(fixture.open||fixture.cert.length||fixture.signs.length!==2)throw Error("wrong fixture");
const series={};let earliest=null;
for(let n=1;n<=4;n++){
 const c={cases:0,inevitable:0,commonTime:0,inevitableOnly:0,noCommonWithSignCertain:0};
 for(const b of n===4?[fixed]:words(n)){
  for(const g of multis(n)){
   const r=analyse(b,g);
   c.cases++;
   if(!r.open)c.inevitable++;
   if(r.cert.length)c.commonTime++;
   if(!r.open&&!r.cert.length){c.inevitableOnly++;if(r.signs.length===1)c.noCommonWithSignCertain++;earliest??={length:n,b,g,counts:r.counts};}
  }
 }
 series[n]=c;
}
return {series,earliest,fixture};
}
console.log(JSON.stringify(main(),null,2));
