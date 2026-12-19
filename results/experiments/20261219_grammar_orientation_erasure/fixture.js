// node fixture.js
const maps={abs:new Map(),canonical:new Map(),oriented:new Map()};
let n=0;
for(let i=0;i<729;i++){
 const w=Array.from({length:6},(_,j)=>Math.floor(i/(3**j))%3-1);
 const first=w.find(x=>x!==0);
 if(first===undefined)continue;
 const polarity=first===1?1:-1, canon=w.map(x=>x*polarity), y=+(w.filter(x=>x!==0).at(-1)===1);
 const key={abs:w.map(Math.abs),canonical:canon,oriented:[polarity,...canon]};
 if(!canon.every((x,j)=>x*polarity===w[j]))throw Error("roundtrip");
 for(const [k,v] of Object.entries(key)){
  const s=v.join(",");if(!maps[k].has(s))maps[k].set(s,[0,0]);maps[k].get(s)[y]++;
 }
 n++;
}
const out={n};
for(const [k,m] of Object.entries(maps)){
 const rows=[...m.values()];
 if(rows.reduce((a,b)=>a+b[0],0)!==n/2||rows.reduce((a,b)=>a+b[1],0)!==n/2)throw Error("balance");
 if(k!=="oriented"&&rows.some(r=>r[0]!==r[1]))throw Error("pairing");
 out[k]=[m.size,rows.reduce((a,b)=>a+Math.max(...b),0)];
}
if(JSON.stringify(out)!=="{\"n\":728,\"abs\":[63,364],\"canonical\":[364,364],\"oriented\":[728,728]}")throw Error("count");
console.log(JSON.stringify(out));