// Run with Node.js. State = last closed label, dictionary, pending symbol.
const start=[-1,0,0],D=[["0","10","11"],["1","00","01"]];
function next([k,p,o],b) {
  if(!o&&b!==p)return [k,p,1];
  const w=o?1+b:0;
  return [w,+(w===k),0];
}
function literal(word) {
  let prev=-1,p=0,z="";
  for(const b of word){
    z+=b;
    const k=D[p].indexOf(z);
    if(k>=0){p=+(prev===k);prev=k;z="";}
  }
  return [prev,p,+!!z];
}
const states=[start];
for(const state of states)for(const b of [0,1]){
  const n=next(state,b);
  if(!states.some(s=>String(s)===String(n)))states.push(n);
}
const table=states.map(s=>[0,1].map(b=>states.findIndex(q=>String(q)===String(next(s,b)))));
const one=s=>(s&(s-1))===0, init=(1<<states.length)-1;
const step=(s,b)=>table.reduce((n,t,i)=>n|((s&(1<<i))?(1<<t[b]):0),0);
const q=[init], path={[init]:""};
for(const s of q)if(!one(s))for(const b of [0,1]){
  const z=step(s,b);
  if(!(z in path)){q.push(z);path[z]=path[s]+b;}
}
let nSync=0;
for(let n=0;n<=12;n++){
  for(let m=0;m<2**n;m++){
    const w=n?m.toString(2).padStart(n,"0"):"";
    let x=0, z=init;
    for(const c of w){x=table[x][+c];if(!one(z))z=step(z,+c);}
    if(n<=8&&String(literal(w))!==String(states[x]))throw Error("literal disagreement");
    if(n===12&&one(z))nSync++;
  }
}
const xs=q.filter(one).map(z=>({state:states[31-Math.clz32(z)],w:path[z]}));
console.log(JSON.stringify({states,reachableBeforeOrAtReset:q.length,firstResetStates:xs,nSync,denominator:4096},null,2));
