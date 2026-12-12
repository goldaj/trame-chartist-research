const cells=[0,1,null];
const states=cells.flatMap(a=>cells.map(b=>[a,b]));
const observed=states.filter(x=>x.every(v=>v!==null));
function encode(path){
  const tape=[], prev=path[0].map((x,j)=>({x,t:0}));
  for(let t=1;t<path.length;t++){
    const slot=path[t], z=[];
    for(let j=0;j<2;j++){
      const v=slot[j], a=prev[j], el=t-a.t;
      if(v===null){z.push({mask:false,age:el,kind:el===1?'absent':'still_absent',signed:0,carry:0});continue}
      const sign=Math.sign(v-a.x);
      z.push({mask:true,age:0,kind:el>1?'resume':'regular',signed:sign,carry:sign});
      prev[j]={x:v,t};
    }
    tape.push(z);
  }
  return tape;
}
const stats={paths:0,prefixes:0,absentStarts:0,returns:0,signedReturn:0,carrySigns:0,ordinarySigns:0};
for(const a of observed)for(const b of states)for(const c of states)for(const d of states){
  const p=[a,b,c,d], y=encode(p);stats.paths++;
  for(let k=1;k<=4;k++){
    if(JSON.stringify(encode(p.slice(0,k)))!==JSON.stringify(y.slice(0,k-1)))throw Error('suffix leak');
    stats.prefixes++;
  }
  for(let t=1;t<=3;t++)for(let j=0;j<2;j++){
    const z=y[t-1][j];
    const visible=p.slice(0,t+1).map((w,k)=>w[j]===null?-1:k).filter(k=>k>=0);
    if(z.age!==t-visible.at(-1))throw Error('cross-axis rejuvenation');
    stats.absentStarts+=Number(z.kind==='absent');stats.returns+=Number(z.kind==='resume');
    stats.signedReturn+=Number(z.kind==='resume'&&z.signed!==0);
    stats.carrySigns+=Number(z.carry!==0);stats.ordinarySigns+=Number(z.kind==='regular'&&z.signed!==0);
  }
}
const p=[[0,0],[null,1],[null,0],[1,1]];
const x=[0,0,0,1],w=[0,1,0,1];
if(![x,w].every(h=>h.every((v,i)=>p[i][0]===null||p[i][0]===v)))throw Error('bad fixture');
console.log(JSON.stringify({stats,witness:{observed:p,masked:encode(p),compatiblePaths:[x,w]}},null,2));