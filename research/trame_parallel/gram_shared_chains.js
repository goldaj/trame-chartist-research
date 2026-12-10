function build(x,y,mode){
  return x.map((a,i)=>x.map((b,j)=>i<j&&(mode==="y"||a<=b)&&(mode==="x"||y[i]<=y[j])));
}
function width(p){
  let n=p.length,to=Array(n).fill(-1),matched=0;
  function extend(i,seen){
    for(let j=i+1;j<n;j++){
      if(!p[i][j]||seen[j])continue;
      seen[j]=true;
      if(to[j]<0||extend(to[j],seen)){to[j]=i;return true;}
    }
    return false;
  }
  for(let i=0;i<n;i++)if(extend(i,Array(n).fill(false)))matched++;
  return n-matched;
}
function brute(p){
  let n=p.length,best=0;
  for(let set=1;set<1<<n;set++){
    let xs=[];for(let i=0;i<n;i++)if((set>>i)&1)xs.push(i);
    if(xs.length<=best)continue;
    if(xs.every((i,j)=>xs.slice(j+1).every(k=>!p[i][k])))best=xs.length;
  }
  return best;
}
function close(x,y){
  let o=0,w=[];
  for(let k=1;k<=x.length;k++){
    const a=x.slice(0,k),b=y.slice(0,k);let z=["x","y","both"].map(m=>width(build(a,b,m)));
    if(!o&&z[2]>Math.max(z[0],z[1]))o=k;
    w.push(z);
  }
  return [o,w];
}
function audit(){
  const X=[1,0,0],Y=[0,1,0],Z=[1,0,0];
  const a=close(X,Y),b=close(X,Z);
  if(a[0]!==3||b[0]!==0||close([...X,1],[...Y,0])[0]!==3)throw Error("fixture");
  let o={total:0,closings:0,misses:0,first:{},terminal_gap:{}};
  const n=7;
  for(let i=0;i<4**n;i++){
    let x=[],y=[];for(let j=0;j<n;j++){let v=(i>>(2*j))&3;x.push(v&1);y.push(v>>1);}
    const [k,w]=close(x,y),z=w[n-1],g=z[2]-Math.max(z[0],z[1]);
    o.total++;o.closings+=Number(k>0);if(k)o.first[k]=(o.first[k]??0)+1;
    o.terminal_gap[g]=(o.terminal_gap[g]??0)+1;
    for(const [j,m] of ["x","y","both"].entries()){
      if(z[j]!==brute(build(x,y,m)))o.misses++;
    }
  }
  if(o.misses)throw Error("chain cover mismatch");
  return {fixtures:{A:a,B:b},audit:o};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
