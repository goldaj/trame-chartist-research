function run(){
const A=(x,m)=>{if(!x)throw Error(m)};
const start=[-1,0,0,0],k=x=>x.join(",");
function trans(s,x,mode){let [q,a,L,r]=s;a++;let hit=mode==="FIX2"?a===2:mode==="FIX4"?a===4:a===4||(a>=2&&(r===0?q===x:q!==x));return hit?{s:[x,0,a,mode==="SWAP"?1-x:x],o:[1,a,r]}:{s:[x,a,L,r],o:[0,0,-1]}}
function bfs(init,input,step){let states=[init],ids=new Map([[k(init),0]]),ts=[];for(let i=0;i<states.length;i++){ts.push(input.map(x=>{let e=step(states[i],x),kk=k(e.s);if(!ids.has(kk)){ids.set(kk,states.length);states.push(e.s)}return {i:ids.get(kk),o:k(e.o)}}))}A(ts.length===states.length&&ts.every(t=>t.length===input.length&&t.every(e=>e.i>=0&&e.i<states.length)),"closed");return {states,ts}}
function refine(ts){let cls=ts.map(()=>0),rounds=0;while(true){let m=new Map();let next=ts.map((t,i)=>{let key=JSON.stringify(t.map(e=>[e.o,cls[e.i]]));if(!m.has(key))m.set(key,m.size);return m.get(key)});rounds++;if(next.every((v,i)=>v===cls[i]))break;cls=next}let reps=new Map();ts.forEach((t,i)=>{let key=JSON.stringify(t.map(e=>[e.o,cls[e.i]]));A(!reps.has(cls[i])||reps.get(cls[i])===key,"congruence");reps.set(cls[i],key)});return {classes:reps.size,rounds}}
let singles={};for(let m of ["DYN","SWAP","FIX2","FIX4"]){let z=bfs(start,[0,1],(s,x)=>trans(s,x,m));singles[m]={n:z.states.length,stable:z.states.filter(s=>s[2]>0).length,...refine(z.ts)}}
let results=[];
for(let b of ["DYN","SWAP","FIX2","FIX4"])for(let mode of ["common","independent"]){
let input=mode==="common"?[[0,0],[1,1]]:[[0,0],[0,1],[1,0],[1,1]],z=bfs([...start,...start],input,(s,[x,y])=>{let t=trans(s.slice(0,4),x,"DYN"),u=trans(s.slice(4),y,b);return {s:[...t.s,...u.s],o:[...t.o,...u.o]}});
let stable=z.states.map((s,i)=>s[2]>0&&s[6]>0?i:-1).filter(i=>i>=0),pairs=new Set();
for(let i of stable)for(let e of z.ts[i]){let o=e.o.split(",").map(Number);pairs.add(o[0]+","+o[3])}
let r=refine(z.ts);if(b==="DYN"&&mode==="common"){A(z.states.length===singles.DYN.n&&r.classes===singles.DYN.classes,"duplicate states");A(z.ts.every(t=>t.every(e=>e.o.split(",").slice(0,3).join(",")===e.o.split(",").slice(3).join(","))),"duplicate outputs")}
results.push({pair:"DYN+"+b,mode,states:z.states.length,stable:stable.length,nominal_product:singles.DYN.n*singles[b].n,stable_product:singles.DYN.stable*singles[b].stable,transitions:z.states.length*input.length,closurePairs:[...pairs].sort(),...r})}
return {fixtures:"PASS",singles,results}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
