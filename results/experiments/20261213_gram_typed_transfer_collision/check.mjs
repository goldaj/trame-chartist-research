const train=["123","231","321","213"], test=["312","132"];
const declared=new Map([["123",1],["231",1],["312",1],["321",0],["213",0],["132",0]]);
function inversion(p){
  if(p.length!==3)return null;
  let v=0;
  for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)v+=p[i]>p[j];
  return v%2===0;
}
const type=w=>[...w].sort().join("");
const keys={surface:w=>w,type,oriented:w=>type(w)+inversion(w),phase:w=>type(w)+w[0]};
function run(key){
  const k=keys[key], counts=new Map();
  for(const w of train){
    const c=counts.get(k(w))??[0,0];
    c[declared.get(w)]++; counts.set(k(w),c);
  }
  let covered=0, correct=0;
  for(const w of test){
    const c=counts.get(k(w));covered+=!!c;
    const guess=c&&c[1]>c[0]?1:0;
    correct+=guess===declared.get(w);
  }
  return {covered,correct};
}
if(inversion("12")!==null||[...declared].some(([w,y])=>Number(inversion(w))!==y))throw Error("fixture");
if(inversion("123")===inversion("321"))throw Error("mirror vanished");
console.log(JSON.stringify(Object.fromEntries(Object.keys(keys).map(k=>[k,run(k)]))));
