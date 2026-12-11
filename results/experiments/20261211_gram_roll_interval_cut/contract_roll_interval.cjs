// node contract_roll_interval.cjs
const assert=require("node:assert/strict");
const code=(g,c)=>(100*g>=102*c?1:100*g<=98*c?-1:0);
const w=[];
for(const u of [1,2,4]){
 let uncertain=0,unsafe_naive=0,certified=0,first_up=null,last_down=null;
 for(let r=-8;r<=8;r++){
  const g=(100+r)*100;
  const a=code(g,(100+u)*100),b=code(g,(100-u)*100);
  const c=a===b?a:null;
  const possible=new Set();
  for(let n=(100-u)*100;n<=(100+u)*100;n++)possible.add(code(g,n));
  assert.equal(possible.size===1,c!==null);
  if(c!==null)assert.ok(possible.has(c));
  if(c===null)uncertain++;
  if(c===1){if(first_up===null)first_up=r;certified++;}
  if(c===-1){last_down=r;certified++;}
  const naive=code(g,10000);
  if(naive!==0&&(c===null||c!==naive))unsafe_naive++;
 }
 w.push({uncertain,unsafe_naive,certified,first_up,last_down,assumed_carry_band:u});
}
console.log(JSON.stringify(w,null,2));
