function run(){
const A=(x,m)=>{if(!x)throw Error(m)},alphabet=[-2,-1,1,2].flatMap(r=>[1,2].map(v=>[r,v])),states=[[0,0,0]],access=[[]],ids=new Map([["0,0,0",0]]),edges=[],emit=new Map();
for(let i=0;i<states.length;i++){let [a,b,n]=states[i];A(n<=7&&(n<2||Math.sign(a)*Math.sign(b)!==-1),"open");let row=[];
for(let j=0;j<alphabet.length;j++){let [r,v]=alphabet[j],x=a+r,y=b+Math.sign(r)*v,k=n+1,sx=Math.sign(x),sy=Math.sign(y),close=k===8||(k>=2&&sx*sy===-1),out=close?[sx,sy,k].join(","):"-";let next=close?[0,0,0]:[x,y,k],key=next.join(",");if(!ids.has(key)){ids.set(key,states.length);states.push(next);access.push([...access[i],j])}row.push([out,ids.get(key)]);if(close){A(k===8||sx*sy===-1,"closure implication");emit.set(out,(emit.get(out)||0)+1)}}edges.push(row)}
let cls=states.map(()=>0),history=[1],checks=0;
function refine(c){let ids=new Map;return edges.map(row=>{let key=JSON.stringify(row.map(([o,j])=>[o,c[j]]));if(!ids.has(key))ids.set(key,ids.size);return ids.get(key)})}
while(true){let d=refine(cls);history.push(new Set(d).size);if(d.every((x,i)=>x===cls[i]))break;A(history.at(-1)>=history.at(-2),"monotone refinement");cls=d}
let qsize=new Set(cls).size,rep=new Map;for(let i=0;i<states.length;i++)if(!rep.has(cls[i]))rep.set(cls[i],i);
for(let i=0;i<states.length;i++)for(let j=0;j<8;j++){let [o,k]=edges[i][j],[o2,k2]=edges[rep.get(cls[i])][j];A(o===o2&&cls[k]===cls[k2],"quotient");checks++}
let groups=new Map;for(let i=0;i<states.length;i++){let [a,b,n]=states[i],key=[n,Math.sign(a),Math.sign(b)].join(",");if(!groups.has(key))groups.set(key,[]);groups.get(key).push(i)}
let witness=null;outer:for(let g of groups.values())for(let i=0;i<g.length;i++)for(let j=i+1;j<g.length;j++){let u=g[i],v=g[j];if(cls[u]===cls[v])continue;for(let k=0;k<8;k++){if(edges[u][k][0]!==edges[v][k][0]){witness={stateA:states[u],stateB:states[v],accessA:access[u].map(k=>alphabet[k]),accessB:access[v].map(k=>alphabet[k]),suffix:[alphabet[k]],outputs:[edges[u][k][0],edges[v][k][0]]};break outer}}}
A(witness!==null&&witness.suffix.length===1,"one-letter separating witness is minimal");
let lengths=Array.from({length:8},(_,n)=>({n,states:states.filter(s=>s[2]===n).length,classes:new Set(states.flatMap((s,i)=>s[2]===n?[cls[i]]:[])).size,coarse:new Set(states.filter(s=>s[2]===n).map(([a,b])=>[Math.sign(a),Math.sign(b)].join(","))).size,emissions:[...emit.keys()].filter(e=>e.endsWith(","+n)).sort()}));
lengths.push({n:8,states:0,classes:0,coarse:0,emissions:[...emit.keys()].filter(e=>e.endsWith(",8")).sort()});
return {alphabet,states:states.length,transitions:edges.length*8,classes:qsize,coarse:groups.size,history,checks,lengths,witness};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
