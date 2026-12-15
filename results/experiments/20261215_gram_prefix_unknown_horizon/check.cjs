function run(){
let paths=[[]];for(let i=0;i<6;i++)paths=paths.flatMap(p=>[-2,-1,0,1,2].map(x=>[...p,x]));
function limit(p){const a=p.filter(Boolean).slice(0,2);return a.length===2?(Math.sign(a[0])===Math.sign(a[1])?5:6):null;}
const seq=[...new Map(paths.map(q=>{const x=q.slice(0,limit(q.slice(0,5))??6);return [x.join(","),x];})).values()];
function st(p){let x=0,lo=0,hi=0,a=0,b=0;for(let i=0;i<p.length;i++){
 x+=p[i];if(x>hi){hi=x;a=i+1;}if(x<lo){lo=x;b=i+1;}
}return {x,lo,hi,order:Math.sign(a-b)};}
function cert(s,r){if(!s.order)return null;
 if(s.order<0&&s.x+2*r<=s.hi)return s.order;
 if(s.order>0&&s.x-2*r>=s.lo)return s.order;
 return null;
}
const stats={causal:{yes:0,false:0,depth:[0,0,0,0,0,0]},naive:{yes:0,false:0,depth:[0,0,0,0,0,0]},oracle:{yes:0,false:0,depth:[0,0,0,0,0,0]}};
const L={five:0,six:0};
for(const q of seq){
 const actual=st(q).order;
 L[q.length===5?"five":"six"]++;
 for(const name of Object.keys(stats)){
  for(let k=0;k<q.length;k++){
   let p=q.slice(0,k),T=name==="naive"?5:name==="causal"?(limit(p)??6):q.length;
   let y=cert(st(p),T-k);
   if(y!==null){let a=stats[name];a.yes++;a.false+=+(y!==actual);a.depth[k]++;break;}
  }
 }
}
if(!stats.naive.false||stats.causal.false||stats.oracle.false)throw Error("witness invariant");
return {total:seq.length,lengths:L,stats};
}
console.log(JSON.stringify(run(),null,2));
