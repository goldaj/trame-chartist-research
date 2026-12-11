function lab(x,d){
 let c=0,p=0,z=0;
 let e=[];
 for(let i=0;i<x.length;i++){
  c+=x[i];
  if(!z&&d*c<=0)z=i+1;
  if(p&&c*p<=0){e.push([i+1,p]);p=0;}
  else if(!p&&Math.abs(c)>=1)p=Math.sign(c);
 }
 return [z,e];
}
function collect(reverse){
 const m={n:0,first_disagreement:0,barrier_only:0,more_than_one:0};
 for(let a=0;a<3**8;a++){
  let b=reverse?3**8-1-a:a,x=[];
  for(let i=0;i<8;i++){x.push(b%3-1);b=Math.floor(b/3);}
  const [z,e]=lab(x,1),[zz,ee]=lab(x.map(v=>-v),-1);
  for(let i=0;i<9;i++){
   const [,y]=lab(x.slice(0,i),1);
   if(JSON.stringify(y)!==JSON.stringify(e.filter(v=>v[0]<=i)))throw Error("prefix");
  }
  if(zz!==z||JSON.stringify(ee)!==JSON.stringify(e.map(([k,d])=>[k,-d])))throw Error("symmetry");
  m.n++;m.first_disagreement+=z!==(e[0]?.[0]??0);m.barrier_only+=!z&&e.length>0;
  m.more_than_one+=e.length>1;
 }
 return m;
}
const a=collect(false);
if(JSON.stringify(a)!==JSON.stringify(collect(true)))throw Error('replay');
console.log(JSON.stringify(a));