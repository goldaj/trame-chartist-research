console.log(JSON.stringify((()=>{
const family=[0,0,0,1,1,2], values=[-1,0,1];
const sig=x=>x>=1/3-1e-12?1:x<=-1/3+1e-12?-1:0;
const mean=a=>a.reduce((x,y)=>x+y,0)/a.length;
const flat=a=>sig(mean(a.map(o=>o.v)));
const balanced=a=>sig(mean([0,1,2].map(j=>mean(a.filter(o=>o.g===j).map(o=>o.v)))));
const byValue=a=>balanced(a.filter((o,i)=>a.findIndex(p=>o.g===p.g&&o.v===p.v)===i));
const byId=a=>{
 let m=new Map();
 for(let o of a){
  let key=o.g+':'+o.id;let old=m.get(key);
  if(old&&old.v!==o.v)return 'CONFLIT';
  m.set(key,o);
 }
 return balanced([...m.values()]);
};
const methods={flat,balanced,byValue,byId},counts={flat:0,balanced:0,byValue:0,byId:0};
let cases=0,distorted=0,newIndependent=0,conflict=0;
for(let w=0;w<729;w++){
 let a=family.map((g,id)=>({g,id,v:values[Math.floor(w/3**id)%3]}));
 distorted+=byValue(a)!==byId(a);
 for(let i=0;i<6;i++){
  const copy={...a[i],route:'mirror'};
  for(let tag of Object.keys(methods)){
   let f=methods[tag];const next=f([...a,copy]);counts[tag]+=next!==f(a);
   if(next!==f([copy,...a].reverse()))throw Error('ordre');
  }
  const b=[...a,{...copy,id:6}];
  if(byId(b)!==balanced(b))throw Error('capteur indépendant perdu');
  newIndependent+=byId(b)!==byId(a);
  const c=[...a,{...copy,v:copy.v===1?-1:1}];
  if(byId(c)!=='CONFLIT'||byId(c.reverse())!=='CONFLIT')throw Error('conflit silencieux');
  conflict++;cases++;
 }
}
if(counts.byId!==0)throw Error('idempotence');
return {cases,duplicateChanges:counts,distortedValueDedupOnOriginal:distorted,newIndependentCanChangeLabel:newIndependent,detectedConflicts:conflict};
})(),null,2));
