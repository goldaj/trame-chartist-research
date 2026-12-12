const d=[[1,0],[0,1],[-1,0],[0,-1]];
const n=8, cnt={}, edges={};
function explore(w,p){
 if(w.length===n)return;
 for(let j=0;j<4;j++){
  const [x,y]=p.at(-1),q=[x+d[j][0],y+d[j][1]],next=w.concat(j);
  const k=p.findIndex(([a,b])=>a===q[0]&&b===q[1]);
  if(k>=0){
   if(k!==0)continue;
   let twice=0,turn=0;
   for(let i=0;i<next.length;i++){
    const [a,b]=p[i],[c,e]=p[(i+1)%p.length];
    twice+=a*e-b*c;
    const r=(next[(i+1)%next.length]-next[i]+4)%4;
    turn+=r===1?1:r===3?-1:0;
   }
   if(Math.sign(twice)!==Math.sign(turn))throw Error("orientation");
   const l=next.length,key=next.slice(-2).join("");
   (cnt[l]??={"-1":0,0:0,1:0})[Math.sign(twice)]++;
   ((edges[l]??={})[key]??={})[Math.sign(twice)]=next.join("");
  }else explore(next,p.concat([q]));
 }
}
explore([],[[0,0]]);
const amb=Object.fromEntries(Object.entries(edges).map(([k,v])=>[k,Object.values(v).filter(x=>Object.keys(x).length>1).length]));
const witness=Object.entries(edges[8]).find(([k,v])=>Object.keys(v).length>1);
console.log(JSON.stringify({cnt,amb,witness}));
