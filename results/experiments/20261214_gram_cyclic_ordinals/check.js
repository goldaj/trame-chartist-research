const P=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function parse(w){
 let cyc=null,full=0,borda=0,v=[0,0,0];
 for(let i=0;i<w.length;i++){
  const p=w[i],x=[p[0]<p[1]?1:-1,p[1]<p[2]?1:-1,p[2]<p[0]?1:-1];
  v=v.map((z,j)=>z+x[j]);
  const s=v.map(Math.sign);
  if(!full&&s.every(Boolean))full=i+1;
  if(i>=2&&!borda&&new Set(v).size===1)borda=i+1;
  if(!cyc&&s[0]&&s.every(j=>j===s[0]))cyc={front:i+1,s:s[0],last:x[0]};
 }
 let q=v.map(Math.sign);
 return {cyc,full,borda,final:q[0]!==0&&q.every(j=>j===q[0])};
}
const n=6**5,H=new Map();let c=0,at=[0,0,0,0,0],full=0,borda=0,miss=0,final=0,opp=0,prefix=0,collision=null;
for(let key=0;key<n;key++){
 let j=key;const ix=Array.from({length:5},()=>{const v=j%6;j=Math.floor(j/6);return v}), w=ix.map(i=>P[i]),z=parse(w),m=parse(w.map(p=>[p[1],p[0],p[2]]));
 if((z.cyc?.front??0)!==(m.cyc?.front??0)||z.cyc&&z.cyc.s!==-m.cyc.s)throw Error('relabel');
 full+=!!z.full;final+=z.final;borda+=!!z.borda;
 if(z.cyc){c++;at[z.cyc.front-1]++;opp+=z.cyc.s!==z.cyc.last;miss+=!z.final}
 for(let k=1;k<=5;k++){const a=parse(w.slice(0,k)).cyc;if(JSON.stringify(a)!==JSON.stringify(z.cyc&&z.cyc.front<=k?z.cyc:null))throw Error('prefix');prefix++}
 const code=ix.slice().sort().join('');
 if(!H.has(code))H.set(code,{ix,z});
 else if(!collision){const prev=H.get(code);if(!!prev.z.cyc!==!!z.cyc)collision={prev,cur:{ix,z}}}
}
console.log(JSON.stringify({n,c,at,full,borda,final,miss,opp,prefix,collision}));