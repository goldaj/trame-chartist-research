const price=[100,101,100,101,100,101], qty=[[1,1,1,1,1,1],[1,2,4,8,16,32]];
function key(a,q){
 const trade=a.slice(0,6);
 const b=trade.map((x,i)=>x*q[i]), s=z=>z.reduce((x,y)=>x+y,0);
 return [price[0],Math.max(...price),Math.min(...price),price.at(-1),s(q),s(q.map((x,i)=>x*price[i])),s(b),s(b.map((x,i)=>x*price[i])),6].join(',');
}
const count=(a)=>a.reduce((r,x,i)=>r+Number(x!==(i?a[i-1]:1)),0);
console.log(JSON.stringify(qty.map(q=>{
 const groups=new Map();
 for(let w=0;w<64;w++){
   const a=Array.from({length:6},(_,i)=>(w>>i)&1),h=key(a,q);
   if(key([...a,1,0,1],q)!==h)throw Error('suffix');
   groups.set(h,[...(groups.get(h)||[]),[a.join(''),count(a)]]);
 }
 const all=[...groups.values()];
 const diff=g=>new Set(g.map(x=>x[1])).size>1;
 const amb=g=>new Set(g.map(x=>x[1]>=2)).size>1;
 return {groups:all.length,colliding:all.filter(g=>g.length>1).length,differentCount:all.filter(diff).length,ambiguous2:all.filter(amb).length,example:all.find(amb)};
})));