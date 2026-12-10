function close(w,v,q,mode){
  const pair=new Map();
  for(let t=2;t<w.length;t++){
    const a=w[t-2],b=w[t],e=v[t-1];
    if(a===b)continue;
    const k=q*Math.min(a,b)+Math.max(a,b);
    if(pair.has(k)&&pair.get(k)!==e)return -1;
    pair.set(k,e);
    let ok=true;
    if(mode==="enumerate"){
      ok=false;
      for(let x=0;x<2**q;x++){
        if([...pair].every(([k,s])=>(((x>>Math.floor(k/q))^(x>>(k%q)))&1)===s)){ok=true;break;}
      }
    }else if(q===3&&pair.size===3){
      ok=(pair.get(1)^pair.get(2)^pair.get(5))===0;
    }
    if(!ok)return t+1;
  }
  return 0;
}
function audit(){
  const w=[0,0,1,1,2,2,0],v=[0,0,0,0,0,1,0];
  if(close(w,v,3,"enumerate")!==7||close(w,v.map(()=>0),3,"shortcut")!==0||
     close(w,[0,1,0,0,0,0,0],3,"shortcut")!==-1)throw Error("fixture");
  if(close([...w,1,0],[...v,1,1],3,"enumerate")!==7)throw Error("future");
  let out=[];
  const n=7;
  for(const q of [2,3]){
    let total=0,closures=0,veto=0,earliest=null;
    for(let i=0;i<q**n;i++){
      const w=Array.from({length:n},(_,j)=>Math.floor(i/q**j)%q)
      for(let j=0;j<2**(n-2);j++){
        let v=Array.from({length:n},(_,l)=>(j>>Math.max(l-1,0))&1);
        let b=close(w,v,q,"enumerate"),c=close(w,v,q,"shortcut");
        if(b!==c)throw Error("equivalence");
        total++;closures+=Number(b>0);veto+=Number(b<0);
        if(b>0)earliest=earliest===null?b:Math.min(earliest,b);
      }
    }
    out.push({q,n,total,closures,veto,earliest});
  }
  return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
