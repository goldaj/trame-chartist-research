const A=[-2,-1,1,2],R=n=>Array.from({length:n},(_,i)=>i);
function bound(G){
 let C=0,U=0,B=0,S=0,local=[];
 for(let g of G){
   let b=g.reduce((a,x)=>a+Math.max(0,x),0),s=g.reduce((a,x)=>a+Math.max(0,-x),0);
   C+=B*s-S*b;U+=b*s;B+=b;S+=s;local.push(b*s);
 }
 return {lo:C-U,hi:C+U,C,U,local};
}
const check=(x,s)=>{if(!x)throw Error(s)};
const sign=x=>x.lo>0?1:x.hi<0?-1:0;
let count={words:0,tests:0,initially_ambiguous:0,possible_with_one_refinement:0,greatest_mass_can_certify:0,greatest_cannot_but_other_can:0},fixture=null;
for(let i=0;i<4**6;i++){
 let n=i,w=R(6).map(()=>{let x=A[n%4];n=Math.floor(n/4);return x});
 let G=[w.slice(0,2),w.slice(2,4),w.slice(4,6)],a=bound(G);
 let Q=G.map((_,j)=>bound(G.flatMap((g,k)=>j===k?g.map(x=>[x]):[g])));
 count.words++;count.tests+=Q.length;
 Q.forEach((v,j)=>check(v.lo>=a.lo&&v.hi<=a.hi&&v.U===a.U-a.local[j],"nested and exact"));
 if(sign(a))continue;
 count.initially_ambiguous++;
 let max=Math.max(...a.local),yes=Q.some(sign),best=Q.some((v,j)=>a.local[j]===max&&!!sign(v));
 count.possible_with_one_refinement+=+yes;count.greatest_mass_can_certify+=+best;
 if(yes&&!best){count.greatest_cannot_but_other_can++;if(!fixture)fixture={G,coarse:a,refined:Q};}
}
check(fixture,"counterexample");
console.log(JSON.stringify({count,fixture},null,2));
