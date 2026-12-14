const paths=(S,k)=>{
  const out=new Set();
  function visit(i,j,p,t,n,hit){
    if(i===S[0].length&&j===S[1].length){out.add(hit);return;}
    S.forEach((s,q)=>{
       const w=s[q?j:i];if(!w)return;
       const h=n+Number(p!==2&&p!==q);
       for(let u=Math.max(w[0],t+1);u<=w[1];u++)
          visit(i+(q===0),j+(q===1),q,u,h,n<k&&h>=k?u:hit);
    });
  }
  visit(0,0,2,0,0,Infinity);
  return [...out].sort((a,b)=>a-b);
};
function classify(xs,cut){
  if(!xs.length)return 'NO_ORDER';
  const n=xs.filter(x=>x<=cut).length;
  return n===0?'NO':n===xs.length?'YES':'POSSIBLE';
}
const demo=[[1,3],[1,3],[2,2]], control=[[1,3],[1,3],[4,4]];
function outcomes([a,b,c],cut){
 const pre=paths([[a],[b]],1),all=paths([[a,c],[b]],1);
 return [classify(pre,cut),classify(all,cut),pre,all];
}
const x=outcomes(demo,2),z=outcomes(control,2);
if(JSON.stringify(x)!=='["POSSIBLE","NO",[2,3],[3]]'||z[0]!==z[1])throw Error('witness');
const windows=Array.from({length:4},(_,i)=>Array.from({length:4-i},(_,j)=>[i+1,i+j+1])).flat();
let n=0, flips={};
for(const a of windows)for(const b of windows)for(const c of windows)for(let cutoff=1;cutoff<=4;cutoff++){
 const [p,f]=outcomes([a,b,c],cutoff);
 if(p==='NO_ORDER'||f==='NO_ORDER')continue;
 n++; if(p!==f)flips[p+'→'+f]=(flips[p+'→'+f]||0)+1;
}
console.log(JSON.stringify({n,flips,x,z}));
