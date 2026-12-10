const parts=[[1,11],[2,7],[3,6]]; // key = 4*min + max
function scan(w){
  const first=new Int32Array(16),dir=new Int32Array(16),complete=new Int32Array(16);
  const out=[0,0,0];
  for(let k=1;k<w.length;k++){
    const a=w[k-1],b=w[k];
    if(a===b)continue;
    const key=4*Math.min(a,b)+Math.max(a,b), s=(a<b?1:-1);
    if(!first[key]){first[key]=k+1;dir[key]=s;}
    else if(!complete[key]&&dir[key]!==s)complete[key]=k+1;
    for(const [x,y] of parts){
      if(!complete[x]||!complete[y])continue;
      let [i,j]=first[x]<first[y]?[x,y]:[y,x];
      const cls=complete[i]<first[j]?0:complete[j]<complete[i]?1:2;
      if(!out[cls])out[cls]=k+1;
    }
  }
  return out;
}
function audit(){
  const fixtures=[[0,1,0,2,3,2],[0,1,2,3,2,1,0],[0,1,2,3,1,0,3,2]];
  const n=9,record=Array.from({length:3},()=>({n:0,late:0,first:0,histo:Array(n+1).fill(0)}));
  for(let i=0;i<3;i++)if(scan(fixtures[i])[i]!==fixtures[i].length)throw Error('fixture');
  let base=0,passed=0;
  for(let v=0;v<4**n;v++){
    let u=v;const w=Array.from({length:n},()=>{let x=u%4;u=Math.floor(u/4);return x});
    const z=scan(w),r=Math.min(...z.map(x=>x||Infinity));
    if(r<Infinity)base++;
    for(let i=0;i<3;i++){
      const p=record[i],t=z[i];
      p.histo[t]++;
      if(t){p.n++;if(t>r)p.late++;if(!p.first||t<p.first)p.first=t;}
    }
    if(v%59===0)for(let k=1;k<=n;k++){if(scan(w.slice(0,k)).some((x,i)=>x!==(z[i]<=k?z[i]:0)))throw Error('prefix');passed++;}
  }
  return {words:4**n,base,record,passed,fixtures};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
