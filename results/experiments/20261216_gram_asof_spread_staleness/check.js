const assert=require('node:assert/strict');
const out={total:{cases:0,carry:{cert:0,errors:0,opposite:0},age:{cert:0,errors:0},mid:{cert:0,errors:0},added:0},byAge:{}};
const sign=Math.sign;
function certify(L,U){return sign(L)===sign(U)?sign(L):null;}
for (let age=1;age<=3;age++) {
 const out1={cases:0,carry:{cert:0,errors:0,opposite:0},age:{cert:0,errors:0},mid:{cert:0,errors:0},added:0};
 for(let slow=-3;slow<=3;slow++)for(let fast=-3;fast<=3;fast++)for(let i=0;i<3**age;i++){
  const path=Array.from({length:age},(_,j)=>Math.floor(i/3**j)%3-1);
  const target=sign(fast-slow-path.reduce((p,x)=>p+x,0));
  const carried=sign(fast-slow);
  const L=fast-slow-age,U=fast-slow+age;
  const known=age>=2?path[0]:0,remaining=age-(age>=2?1:0);
  const l=fast-slow-known-remaining,u=fast-slow-known+remaining;
  assert(l>=L&&u<=U);
  const z=certify(L,U),w=certify(l,u);
  if(z!==null){assert.equal(z,w);assert.equal(z,target);}
  if(w!==null)assert.equal(w,target);
  for(const a of [out1,out.total]){
   a.cases++;
   a.carry.cert++;a.carry.errors+=Number(carried!==target);a.carry.opposite+=Number(carried*target===-1);
   if(z!==null){a.age.cert++;a.age.errors+=Number(z!==target);}
   if(w!==null){a.mid.cert++;a.mid.errors+=Number(w!==target);}
   a.added+=Number(z===null&&w!==null);
  }
 }
 out.byAge[age]=out1;
}
assert.equal(out.total.cases,1911);
console.log(JSON.stringify(out,null,2));
