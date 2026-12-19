function first(x){for(const p of x){if(p>=2)return 1;if(p<=-2)return -1;}return 0;}
function bar(x){return [x[0],Math.max(...x),Math.min(...x),x.at(-1),x.length-1].join(",");}
function test(n){
 const tables=Array.from({length:4},()=>new Map());let total=0,witness=null;
 function visit(x){
  if(x.length!==n+1){for(const d of [-1,0,1])visit([...x,x.at(-1)+d]);return;}
  total++; const f=first(x);if(first(x.map(v=>-v))!==-f)throw Error('sign');
  const k=Math.floor(n/2),p=x.slice(0,k+1),q=x.slice(k),c=bar(p),d=bar(q),b=bar(x);
  const keys=[b,b+":"+p.join(","),c+":"+d,[c,d].sort().join(":")];
  for(let i=0;i<4;i++){const m=tables[i],key=keys[i];
    if(!m.has(key))m.set(key,new Map());
    const s=m.get(key);
    if(!s.has(f)){
      if(i===0&&s.size&&!witness)witness=[s.values().next().value.path,x];
      s.set(f,{count:0,path:x});
    }
    s.get(f).count++;
  }
 }
 visit([0]); if(total!==3**n)throw Error("coverage");
 return {n,total,witness,groups:tables.map(m=>({groups:m.size,ambiguous:[...m.values()].filter(s=>s.size>1).length,unknown:[...m.values()].filter(s=>s.size>1).reduce((a,s)=>a+[...s.values()].reduce((v,z)=>v+z.count,0),0)}))};
}
console.log(JSON.stringify([6,7,8].map(test),null,2));
