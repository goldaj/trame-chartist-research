function decide(v,limit=v.length,unsafe=false){
 let out=[];
 for(let i=0;i<limit;i++){
  const usable=v.filter((x,j)=>j<i&&(unsafe||x.when<i)&&x.a!==null&&x.b!==null&&x.a!==x.b).sort((a,b)=>a.when-b.when||a.issue-b.issue).slice(-3);
  const c=usable.reduce((s,x)=>s+Number(x.b===x.y)-Number(x.a===x.y),0);
  let choose=c>0?'B':'A';const r=v[i];
  if(choose==='A'&&r.a===null&&r.b!==null)choose='B';
  if(choose==='B'&&r.b===null&&r.a!==null)choose='A';
  if(r.a===null&&r.b===null)choose='unknown';
  out.push({i,choose,seen:usable.map(u=>u.issue)})
 }
 return out;
}
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);let checks=0,unsafe=0,reorder=0,witness=null;
for(let z=0;z<4096;z++){
 const v=Array.from({length:6},(_,i)=>{const a=(z>>(2*i))&3;return {issue:i,when:i+1+2*(a>>1),y:a&1,a:i%5===4?null:0,b:1}});
 const d=decide(v);const q=decide(v,6,true);
 const wrong=d.some((x,j)=>x.choose!==q[j].choose);
 if(wrong){unsafe++;if(!witness)witness={v,d,q};}
 for(let i=0;i<6;i++)if(v.slice(0,i).some(x=>x.when>v[i].when))reorder++;
 for(let i=0;i<=6;i++){
  const altered=v.map(x=>x.when>=i?{...x,y:1-x.y}:x);
  if(!eq(decide(altered,i),d.slice(0,i))||!eq(decide(v.slice(0,i)),d.slice(0,i)))throw Error('causality');
  checks++;
 }
 for(const x of d)if(x.seen.some(j=>v[j].when>=x.i))throw Error('same-time');
}
console.log(JSON.stringify({checks,unsafe,reorder,witness}));

