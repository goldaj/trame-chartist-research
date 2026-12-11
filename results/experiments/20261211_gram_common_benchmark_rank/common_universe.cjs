// node common_universe.cjs
const assert=require("node:assert/strict");const bit=(x,i)=>(x>>i)&1;
const count=m=>[0,1,2,3].filter(i=>bit(m,i)).length;
const masks=Array.from({length:16},(_,i)=>i).filter(m=>count(m)>=2);
const rank=(values,mask)=>{
 if(!mask)return 0;
 if((values&mask)===mask)return -1;
 if((values&mask)===0)return 1;
 return 0;
};
const stats={cases:0,naive:0,naive_without_common_2:0,naive_disjoint:0,certified:0,certified_missed_by_naive:0};
for(let a=0;a<16;a++)for(let b=0;b<16;b++)for(const ma of masks)for(const mb of masks){
 const m=ma&mb, n=count(m);
 const naive=rank(a,ma)*rank(b,mb)===-1;
 const ok=n>=2&&rank(a,m)*rank(b,m)===-1;
 stats.cases++;stats.naive+=Number(naive);stats.certified+=Number(ok);
 stats.naive_without_common_2+=Number(naive&&n<2);
 stats.naive_disjoint+=Number(naive&&!n);
 stats.certified_missed_by_naive+=Number(ok&&!naive);
 if(naive&&n>=2)assert.ok(ok);
 if(ok)assert.equal((a^b)&m,m);
 assert.equal(naive,rank(a^15,ma)*rank(b^15,mb)===-1);
}
console.log(JSON.stringify(stats,null,2));
