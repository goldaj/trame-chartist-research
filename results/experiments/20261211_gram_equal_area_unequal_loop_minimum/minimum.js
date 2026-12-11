// Minimal witnesses for equal-area unequal-duration loops at one vertex.
const dx=[1,0,-1,0],dy=[0,1,0,-1];
function cut(s,same=false){
  const pos=[0],area=[0];let x=0,y=0;
  for(let j=1;j<=s.length;j++){
    const z=s[j-1];area[j]=area[j-1]+x*dy[z]-y*dx[z];
    x+=dx[z];y+=dy[z];pos[j]=x*32+y;
    let b=-1,c=-1;
    for(let i=j-1;i>=0;i--) if(pos[i]===pos[j]){if(b<0)b=i;else{c=i;break;}}
    if(c>=0){
      const A=area[b]-area[c],B=area[j]-area[b];
      if(A!==0&&A===B&&((b-c===j-b)===same))return [j,b-c,j-b,A];
    }
  }
  return null;
}
function scan(n,same){
  let count=0,first=null,earliest=Infinity,split={};
  for(let m=0;m<4**n;m++){
    const w=Array.from({length:n},(_,i)=>(m>>(2*(n-1-i)))&3),p=cut(w,same);
    if(!p)continue;
    count++;earliest=Math.min(earliest,p[0]); first??={w,p};
    split[p[1]+","+p[2]]=(split[p[1]+","+p[2]]||0)+1;
    if(Math.abs(p[3])!==2||cut(w.map(z=>(z+1)%4),same).join()!==p.join())throw Error("rotation");
    const q=cut(w.map(z=>(4-z)%4),same);
    if(!q||q[0]!==p[0]||q[3]!==-p[3]||cut([...w,1,0],same).join()!==p.join())throw Error("reflection/online extension");
  }
  return {n,total:4**n,count,earliest,split,first};
}
const a=scan(10,false),b=scan(8,true);
if(a.earliest!==10||b.earliest!==8||Object.keys(a.split).length!==2)throw Error("minimum");
console.log(JSON.stringify({unequal:a,equal:b},null,2));
