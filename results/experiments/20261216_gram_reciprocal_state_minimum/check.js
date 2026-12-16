const alphabet=[0,1,2], states=[], idx=new Map(), transitions=[];
const add=(a,m)=>{
 const key=a+":"+m;
 if(!idx.has(key)){idx.set(key,states.length);states.push([a,m]);}
 return idx.get(key);
};
add(-1,0);
function step(a,m,b,short){
 if(a===b||a<0)return [b,m,0,0];
 const n=1<<(3*a+b),inv=1<<(3*b+a);
 const fire=(m&inv)!==0;
 return [b,fire?0:short?n:m|n,+fire,fire?1+3*Math.min(a,b)+Math.max(a,b):0];
}
for(let i=0;i<states.length;i++)transitions.push(alphabet.map(b=>{
 const [a,m,y,id]=step(...states[i],b,false);
 return [add(a,m),y,id];
}));
function refine(label){
 let classes=states.map(()=>0), rounds=0;
 while(true){
  const u=new Map();
  const next=transitions.map(t=>{
   const s=t.map(z=>[z[label],classes[z[0]]]).flat().join(":");
   if(!u.has(s))u.set(s,u.size);return u.get(s);
  });
  rounds++;
  if(next.every((x,j)=>x===classes[j]))return {classes,rounds,count:u.size};
  classes=next;
 }
}
function dist(a,b,label){
 const q=[[a,b,[]]], seen=new Set();
 for(let i=0;i<q.length;i++){
  const [x,y,w]=q[i];const k=x+":"+y;
  if(seen.has(k))continue;seen.add(k);
  for(const z of alphabet){
   const f=transitions[x][z],g=transitions[y][z];
   if(f[label]!==g[label])return [...w,z];
   q.push([f[0],g[0],[...w,z]]);
  }
 }
 return null;
}
const results={reachable:states.length};
for(const [tag,l] of [["binary",1],["pair",2]]){
 const r=refine(l);let pairs=0,len=0;
 for(let a=0;a<states.length;a++)for(let b=0;b<a;b++){
   const w=dist(a,b,l);
   if((r.classes[a]===r.classes[b])!==(w===null))throw Error("bad partition");
   if(w){pairs++;len=Math.max(len,w.length);}
 }
 results[tag]={minimum:r.count,rounds:r.rounds,pairs,max_shortest_witness:len};
}
let counter=null;
for(let n=1;n<=7&&!counter;n++)for(let k=0;k<3**n;k++){
 const w=Array.from({length:n},(_,j)=>Math.floor(k/3**j)%3);
 const replay=(short)=>{
  let state=[-1,0],out=[];
  for(const b of w){const [a,m,v]=step(...state,b,short);out.push(v);state=[a,m];}
  return out;
 };
 const exact=replay(false),abridged=replay(true);
 if(exact.some((v,i)=>v!==abridged[i])){counter={w,exact,abridged};break;}
}
function compare(k){
 const queue=[{a:-1,full:0,small:0,w:[]}], visited=new Set();
 for(let i=0;i<queue.length;i++){
  const {a,full,small,w}=queue[i],key=[a,full,small].join(":");
  if(visited.has(key))continue;visited.add(key);
  for(let b=0;b<k;b++){
   let f=full,g=small,o=0,p=0;
   if(a>=0&&a!==b){
    const x=1<<(k*a+b),inv=1<<(k*b+a);
    o=+(!!(full&inv));p=+(!!(small&inv));
    if(o!==p)return {visited:visited.size,shortest_witness:[...w,b],full_cuts:o,last_arc_cuts:p};
    f=o?0:full|x;g=p?0:x;
   }
   queue.push({a:b,full:f,small:g,w:[...w,b]});
  }
 }
 return {visited:visited.size,equivalent:true};
}
results.only_last_arc=counter;
results.product_ternary=compare(3);
results.product_quaternary=compare(4);
if(!results.product_ternary.equivalent||!results.product_quaternary.shortest_witness)throw Error("unexpected equivalence pattern");
console.log(JSON.stringify(results,null,2));
