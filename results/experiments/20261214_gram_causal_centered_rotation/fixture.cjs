function parse(q){
  let n=[0,0],a=[0,0],p=0,start=0;const out=[];
  for(let i=0;i<q.length;i++){
    const j=q[i]>0?1:0; n[j]++; a[j]+=i-start+1;
    const s=n[0]>=2&&n[1]>=2?Math.sign(a[1]*n[0]-a[0]*n[1]):0;
    if(s&&p&&s!==p){out.push([i+1,s]);n=[0,0];a=[0,0];p=0;start=i+1;}
    else if(s)p=s;
  }
  return out;
}
function witness(q){
 const pos=q.reduce((n,x)=>n+(x>0),0),neg=q.length-pos,i=(q.length+1)/2;
 return pos>=2&&neg>=2?Math.sign(i-i):0;
}
const groups=new Map();let changed=0,comparisons=0,emitted=0,maxEmit=0;
for(let k=0;k<4096;k++){
   const q=Array.from({length:12},(_,i)=>(k>>i)&1?1:-1);
   const p=parse(q);
   const m=parse(q.map(x=>-x)).map(([i,v])=>[i,-v]);
   if(JSON.stringify(m)!==JSON.stringify(p))throw Error('mirror');
   for(let j=0;j<=q.length;j++){
     comparisons++;
     if(JSON.stringify(parse(q.slice(0,j)))!==JSON.stringify(p.filter(([t])=>t<=j)))throw Error('prefix');
   }
   if(witness(q)!==0)throw Error('orderless');
   emitted+=p.length;changed+=Number(p.length!==0);maxEmit=Math.max(maxEmit,p.length);
   const id=[q.filter(x=>x>0).length,q.slice(1).filter((x,i)=>x!==q[i]).length].join(',');
   const d=groups.get(id)??new Map();
   const e=p[0]?.[0]??0;if(!d.has(e))d.set(e,q.join(','));
   groups.set(id,d);
}
const differing=[...groups].filter(([k,d])=>d.size>1);
console.log(JSON.stringify({emitted,changed,maxEmit,comparisons,groups:groups.size,differing:differing.length,witness:[differing[0][0],[...differing[0][1]].slice(0,3)]}));
