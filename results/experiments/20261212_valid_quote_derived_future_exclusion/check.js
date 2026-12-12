function vol(r,n,causal){
  let a=0,b=0;
  for(let i=0;i<r.length;i++){
    if(causal&&i>n)continue;
    const w=Math.exp(-.5*(i-n)**2);a+=w*r[i]**2;b+=w;
  }
  return Math.sqrt(a/b);
}
const old=[0,1,0], changed=[0,1,3],at=1;
const first=[{minute:0,spread:1},{minute:30,spread:1},{minute:59,spread:1}];
const later=first.map(x=>x.minute===59?{...x,spread:4}:x);
const mean=x=>x.reduce((s,v)=>s+v.spread,0)/x.length;
const start=x=>x.filter(q=>q.minute>0&&q.minute<=59); // body finishes after label at minute zero
const out={centered:[vol(old,at,false),vol(changed,at,false)],
           oneSided:[vol(old,at,true),vol(changed,at,true)],hourStart:[mean(first),mean(later)]};
if(out.centered[0]===out.centered[1]||out.oneSided[0]!==out.oneSided[1]||out.hourStart[0]===out.hourStart[1]||start(later).length!==2)throw Error('fixture');
console.log(JSON.stringify(out));