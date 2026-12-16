const Q=[[100,1,102,1],[100,2,102,1],[101,1,102,1],[101,2,102,1]];
const ofi=(a,b)=>(b[0]>=a[0]?b[1]:0)-(b[0]<=a[0]?a[1]:0)-(b[2]<=a[2]?b[3]:0)+(b[2]>=a[2]?a[3]:0);
const perms=x=>x.length<2?[x]:x.flatMap((v,i)=>perms(x.filter((_,j)=>j!==i)).map(y=>[v,...y]));
let total=0,ambiguous=0,opposite=0;for(const a of Q)for(const b of Q)for(let mask=1;mask<16;mask++){
 const g=Q.filter((_,i)=>mask>>i&1);if(g.length<2)continue;
 const values=perms(g).map(p=>{const x=[a,...p,b];return x.slice(1).reduce((s,z,i)=>s+ofi(x[i],z),0)});
 const lo=Math.min(...values),hi=Math.max(...values);
 total++;ambiguous+=+(lo!==hi);opposite+=+(lo<0&&hi>0);
}
console.log({total,ambiguous,opposite});
