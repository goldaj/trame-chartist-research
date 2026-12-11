// node contract_roll.cjs; exact integer arithmetic, synthetic.
const assert=require("node:assert/strict");const q={cases:0,different:0,false_close:0,masked_close:0,opposite:0,ambiguous_joined_codes:0};
const code=(v,d)=>100*v>=102*d?1:100*v<=98*d?-1:0;
const seen=new Map();
for(let old=-4;old<=4;old++)for(let carry=-4;carry<=4;carry++){
 const ag=100+old,cg=100+carry,joined=ag*cg,a=code(ag,100),b=code(joined,10000);
 const prev=10000,same=100*ag,newContract=joined;
 assert.equal(same*cg,newContract*100);
 assert.equal(newContract*prev,same*cg*100);
 q.cases++;q.different+=Number(a!==b);
 q.false_close+=Number(!a&&!!b);q.masked_close+=Number(!!a&&!b);q.opposite+=Number(a*b<0);
 if(!seen.has(b))seen.set(b,new Set());seen.get(b).add(a);
}
assert.equal(q.false_close+q.masked_close+q.opposite,q.different);
q.ambiguous_joined_codes=[...seen.values()].filter(x=>x.size>1).length;
console.log(JSON.stringify(q,null,2));
