const init=[0,0,0],alphabet=[0,1,2],states=[init],id=new Map([[init.join(),0]]);
function step([a,x,y],b){
 a++;if(b===1)x=Math.min(2,x+1);if(b===2)y=Math.min(2,y+1);
 if(x===2&&y===2)return [init,"B"];
 if(a===6)return [init,"T"];
 return [[a,x,y],"-"];
}
const tr=[];
for(let i=0;i<states.length;i++)tr.push(alphabet.map(c=>{
 const [x,o]=step(states[i],c),k=x.join();
 if(!id.has(k)){id.set(k,states.length);states.push(x);}
 return [id.get(k),o];
}));
const outputs=(s,o,m)=>m===0?+(o!=="-"):m===1?o:o+":"+states[s][0];
const n=states.length,counts=[];
for(let m=0;m<3;m++){
 let p=Array(n).fill(0);
 for(;;){
   const f=new Map(),q=tr.map(row=>{
      const s=JSON.stringify(row.map(([i,o])=>[outputs(i,o,m),p[i]]));
      if(!f.has(s))f.set(s,f.size);
      return f.get(s);
   });
   if(p.every((x,i)=>x===q[i]))break;
   p=q;
 }
 const M=new Map();
 for(let i=0;i<n;i++){
   const k=p[i],q=tr[i].map(([s,o])=>[p[s],outputs(s,o,m)]);
   if(M.has(k)&&JSON.stringify(M.get(k))!==JSON.stringify(q))throw Error("bad quotient");
   M.set(k,q);
 }
 for(let v=0;v<3**8;v++){
   let x=0,y=p[x];
   for(let j=0;j<8;j++){
    const c=Math.floor(v/3**j)%3,[i,o]=tr[x][c],[u,l]=M.get(y)[c];
    if(p[i]!==u||outputs(i,o,m)!==l)throw Error("bad trace");
    x=i;y=u;
   }
 }
 counts.push({mode:m,states:M.size,groups:[...M.keys()].map(k=>states.filter((_,i)=>p[i]===k)).filter(x=>x.length>1).slice(0,4)});
}
console.log(JSON.stringify({n,words:3**8,counts}));
