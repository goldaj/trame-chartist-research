function run(){
 const systems={overlap:{agree:0,dot:0,map:{}},disjoint:{agree:0,dot:0,map:{}}};
 for(let i=0;i<512;i++){
  const a=Array.from({length:9},(_,j)=>(i>>j)&1?1:-1);
  const old=a.slice(0,6).reduce((s,z)=>s+z,0), early=a[6],day=a[7],future=a[8];
  for(const [name,w] of Object.entries({overlap:Math.sign(old+day),disjoint:Math.sign(old+early)})){
   const h=systems[name];h.agree+=+(day===w);h.dot+=day*w;
   const key=String([day,w]);h.map[key]??=[0,0];h.map[key][+(future>0)]++;
  }
 }
 for(const s of Object.values(systems)){
   s.oracle=Object.values(s.map).reduce((z,x)=>z+Math.max(...x),0);
   if(!Object.values(s.map).every(([a,b])=>a===b))throw Error("future leaked");
 }
 return {n:512,systems};
}

console.log(JSON.stringify(run(),null,2));
