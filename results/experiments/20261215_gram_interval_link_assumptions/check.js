// Run with Node.js. Grid contains all vertices of the three support polygons.
const I=Array.from({length:5},(_,a)=>Array.from({length:4},(_,w)=>[a,w])).flat();
const keys=["independent","partial","perfect"], count=Object.fromEntries(keys.map(e=>[e,0]));
const overclaim={partial:0,perfect:0};let witness=null;
for(const [a,w] of I)for(const [b,z] of I){
 const sets=Object.fromEntries(keys.map(k=>[k,new Set()]));
 for(let u=0;u<=4;u++)for(let v=0;v<=4;v++){
  const diff=4*(b-a)+z*v-w*u,s=Math.sign(diff);
  sets.independent.add(s);
  if(Math.abs(u-v)<=2)sets.partial.add(s);
  if(u===v)sets.perfect.add(s);
 }
 for(const k of keys)count[k]+=+(sets[k].size===1);
 for(const k of ["partial","perfect"])if(sets[k].size===1&&sets.independent.size!==1)overclaim[k]++;
 if(witness===null&&sets.perfect.size===1&&sets.independent.has(-1)&&sets.independent.has(1)){
  witness={a,w,b,z,signs:Object.fromEntries(keys.map(k=>[k,[...sets[k]].sort()]))};
 }
}
const blsIndependent=[11.2-16.1,12.4-13.0].map(x=>Math.round(x*10)/10);
if(count.independent>count.partial||count.partial>count.perfect||blsIndependent[1]>=0)throw Error('fixture');
console.log(JSON.stringify({pairs:I.length**2,count,overclaim,witness,blsIndependent},null,2));
