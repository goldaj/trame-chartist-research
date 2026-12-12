const mass=(k,n0,n1)=>[Math.max(0,k-n1),Math.min(k,n0)].map(i=>.5*(i/n0+(k-i)/n1)).sort((a,b)=>a-b);
for(let [k,n0,n1,e] of [[1,2,8,[.0625,.25]],[10,2,8,[1,1]],[0,2,8,[0,0]]])
  if(JSON.stringify(mass(k,n0,n1))!==JSON.stringify(e))throw Error("fixture");
const b=.5452056249238236;
const rows=[8,124].map(k=>[k,...mass(k,843,983),b+mass(k,843,983)[1]]);
const min=[1,0].map(i=>Array.from({length:1827},(_,k)=>k).find(k=>b+mass(k,843,983)[i]>=.6));
console.log(JSON.stringify({rows,min}));
