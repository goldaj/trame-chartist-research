const B=[];
for(let l=0;l<=2;l++)for(let h=l;h<=2;h++)
 for(let o=l;o<=h;o++)for(let c=l;c<=h;c++)B.push([o,h,l,c]);
const gap=(a,b)=>Math.abs(a[3]-b[0]);
const bound=([o,h,l,c])=>2*(h-l)-Math.abs(c-o);
const merge=([o,h,l,c],[O,H,L,C])=>[o,Math.max(h,H),Math.min(l,L),C];
const delta=(a,b)=>bound(a)+gap(a,b)+bound(b)-bound(merge(a,b));
const tv=a=>a.slice(1).reduce((s,v,i)=>s+Math.abs(v-a[i]),0);
function oracle(units){
 let best=Infinity;
 for(let k=0;k<8;k++){
   let x=units.flatMap(([o,h,l,c],i)=> k>>i&1 ? [o,h,l,c] : [o,l,h,c]);
   best=Math.min(best,tv(x));
 }
 return best;
}
const groups=new Map();
let n=0,positive=0,withGap=0;
for(let a of B)for(let b of B)for(let c of B){
 const ab=merge(a,b),bc=merge(b,c),abc=merge(ab,c);
 const full=bound(a)+gap(a,b)+bound(b)+gap(b,c)+bound(c);
 const loss=full-bound(abc);
 if(full!==oracle([a,b,c])||loss<0||loss!==delta(a,b)+delta(ab,c)||loss!==delta(b,c)+delta(a,bc))throw Error("invariant");
 n++;positive+=+(loss>0);withGap+=+(gap(a,b)+gap(b,c)>0);
 const key=abc.join(","); if(!groups.has(key))groups.set(key,new Set());groups.get(key).add(loss);
}
if(tv([0,2,0])!==4||tv([0,2,0,2,0])!==8)throw Error("counterexample");
console.log(JSON.stringify({n,positive,withGap,groups:groups.size,ambiguous:[...groups.values()].filter(s=>s.size>1).length}));
