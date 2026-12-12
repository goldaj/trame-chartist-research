const L=[-1,0,1];
function tally(hist,last,runs,h){
  const before=hist.slice();before[last]--;
  if(before[last]<0)throw Error("endpoint");
  const sum=before[2]-before[0], memo=new Map;
  function walk(c,prev,left){
    if(left<0)return [0n,0n];
    const id=[...c,prev,left].join(":");
    if(memo.has(id))return memo.get(id);
    const v=sum-(c[2]-c[0]);
    if(!c[0]&&!c[1]&&!c[2]){
       if(left!==Number(last!==prev))return [0n,0n];
       return [1n,BigInt(Number(L[last]*(v+L[last])<=-h))];
    }
    let a=0n,b=0n;
    for(let j=0;j<3;j++){
       if(!c[j])continue;
       const next=c.slice();next[j]--;
       const [p,q]=walk(next,j,left-Number(j!==prev));
       a+=p;b+=L[j]*(v+L[j])<=-h?p:q;
    }
    const ans=[a,b];memo.set(id,ans);return ans;
  }
  return walk(before,-1,runs);
}
let groups=new Map;
for(let word=0;word<3**8;word++){
 let z=word,c=[0,0,0],v=0,runs=0,last=-1,closed=false;
 for(let i=0;i<8;i++){
   const j=z%3;z=Math.floor(z/3);
   runs+=Number(j!==last);last=j;c[j]++;v+=L[j];closed ||= L[j]*v<=-2;
 }
 const k=[...c,last,runs].join("/");
 if(!groups.has(k))groups.set(k,[c,last,runs,0n,0n]);
 const g=groups.get(k);g[3]++;g[4]+=BigInt(Number(closed));
}
for(const [c,last,runs,a,b] of groups.values()){
 const [p,q]=tally(c,last,runs,2);
 if(a!==p||b!==q)throw Error("enumeration mismatch");
}
const table=[2,6,12,18,24].map(runs=>{const [a,b]=tally([12,0,12],0,runs,6);return {runs,total:Number(a),closed:Number(b),fraction:Number(b)/Number(a)};});
const but=Array.from({length:24},(_,i)=>tally([12,0,12],0,i+1,6)).reduce(([a,b],[c,d])=>[a+c,b+d],[0n,0n]);
if(but[0]!==1352078n||but[1]!==42504n)throw Error("marginal mismatch");
console.log(JSON.stringify({exhaustive_words:3**8,exhaustive_groups:groups.size,table},null,2));
