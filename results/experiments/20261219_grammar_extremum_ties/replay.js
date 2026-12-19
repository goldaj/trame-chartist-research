function classify(z){
 const lo=Math.min(...z),hi=Math.max(...z);
 const a=z.indexOf(lo), b=z.indexOf(hi), c=z.lastIndexOf(lo), d=z.lastIndexOf(hi);
 return {lo,hi,first:Math.sign(b-a),last:Math.sign(d-c),robust:c<b?1:d<a?-1:0};
}
function replay(){
 return [4,6].map(n=>{
   let paths=[[]];for(let j=0;j<n;j++)paths=paths.flatMap(q=>[-1,0,1].map(x=>q.concat(x)));
   const groups=new Map();
   let nonflat=0, flips=0, mixed=0;
   for(const p of paths){
     const z=[0];for(const x of p)z.push(z[z.length-1]+x);
     const c=classify(z);if(c.lo===c.hi)continue;
     nonflat++;flips+=c.first!==c.last;mixed+=c.robust===0;
     const rev=z.slice().reverse().map(x=>x-z[n]), r=classify(rev);
     if((c.first!==c.last&&c.robust!==0)||r.first!==-c.last||r.last!==-c.first||r.robust!==-c.robust)throw Error('invariant');
     const key=[z[n],c.lo,c.hi].join(',');
     if(!groups.has(key))groups.set(key,new Set());
     groups.get(key).add(c.first);
   }
   return {n,nonflat,flips,mixed,groups:groups.size,ambiguous:[...groups.values()].filter(x=>x.size>1).length};
 });
}
console.log(JSON.stringify(replay(),null,2));
