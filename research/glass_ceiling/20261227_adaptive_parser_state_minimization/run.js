function run(){
const A=(x,m)=>{if(!x)throw Error(m)};
const start=[-1,0,0,0],k=x=>x.join(","),proj=x=>[x[0],x[1],x[3]].join(",");
function trans(s,x,swap){let [q,a,L,r]=s;a++;let hit=a===4||(a>=2&&(r===0?q===x:q!==x));return hit?{s:[x,0,a,swap?1-x:x],o:[1,a,r]}:{s:[x,a,L,r],o:[0,0,-1]}}
let result=[];
for(let swap of [0,1]){
let states=[start],ids=new Map([[k(start),0]]),ts=[];for(let i=0;i<states.length;i++){ts.push([0,1].map(x=>{let e=trans(states[i],x,swap),kk=k(e.s);if(!ids.has(kk)){ids.set(kk,states.length);states.push(e.s)}return {i:ids.get(kk),o:k(e.o)}}))}
let visited=new Set([0]),words=0;for(let n=0;n<=12;n++)for(let id=0;id<2**n;id++){let a=0;for(let j=n-1;j>=0;j--)a=ts[a][(id>>j)&1].i;visited.add(a);words++}A(visited.size===states.length,"enumerative reach");
let classes=states.map(()=>0),rounds=0;
while(true){let m=new Map();let next=states.map((_,i)=>{let key=JSON.stringify(ts[i].map(e=>[e.o,classes[e.i]]));if(!m.has(key))m.set(key,m.size);return m.get(key)});rounds++;if(next.every((v,i)=>v===classes[i]))break;classes=next}
let groups=classes.map((_,i)=>i).reduce((a,i)=>{(a[classes[i]]??=[]).push(i);return a},[]);
let projection=new Map();states.forEach((s,i)=>{let p=proj(s),v=JSON.stringify(ts[i].map(e=>[e.o,proj(states[e.i])]));A(!projection.has(p)||projection.get(p)===v,"projection congruence");projection.set(p,v)});
for(let g of groups){let a=g[0];for(let b of g)A(JSON.stringify(ts[a].map(e=>[e.o,classes[e.i]]))===JSON.stringify(ts[b].map(e=>[e.o,classes[e.i]])),"class congruence")}
function distinguish(a,b){let q=[[a,b,""]],seen=new Set();for(let j=0;j<q.length;j++){let [u,v,w]=q[j],id=u+","+v;if(seen.has(id))continue;seen.add(id);for(let x of [0,1]){let t=ts[u][x],s=ts[v][x],next=w+x;if(t.o!==s.o)return next;q.push([t.i,s.i,next])}}throw Error("not distinguishable")}
let pairs=0,maxLength=0,examples={};for(let a=0;a<groups.length;a++)for(let b=a+1;b<groups.length;b++){let w=distinguish(groups[a][0],groups[b][0]);pairs++;if(w.length>maxLength){maxLength=w.length;examples={a:states[groups[a][0]],b:states[groups[b][0]],w}}}
let noninitial=states.slice(1),transient=noninitial.filter(s=>s[2]===0),stable=noninitial.filter(s=>s[2]>0);result.push({mode:swap?"SWAP":"DYN",states:states.length,noninitial:noninitial.length,L0:transient.length,stable:stable.length,projectionStates:projection.size,minStates:groups.length,rounds,words,pairs,maxLength,example:examples,sizes:groups.map(g=>g.length).sort((a,b)=>a-b),reachableStableByL:[1,2,3,4].map(L=>stable.filter(s=>s[2]===L).length),reachableStableByAge:[0,1,2,3].map(a=>stable.filter(s=>s[1]===a).length)})}
return {fixtures:"PASS",result}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
