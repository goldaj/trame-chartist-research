function run(){
 const chars=[-1,1], st=new Set(["1,0,0"]);
 const move=(s,x)=>{const [q,n,last]=s.split(",").map(Number);return n===4||(n>=1&&(last===x)===(q===1))?[x,0,0].join(","):[q,n+1,x].join(",")};
 for(const s of st)for(const x of chars)st.add(move(s,x));
 const ids=[...st], all=(1<<ids.length)-1;
 const m=chars.map(x=>ids.map(s=>1<<ids.indexOf(move(s,x))));
 function image(a,c){let r=0;for(let i=0;i<ids.length;i++)if((a>>i)&1)r|=m[c][i];return r}
 function step([u,v],c){return [image(u,c),image(v,c)|image(u,1-c)]}
 const empty=a=>a!==0&&(a&(a-1))===0&&ids[Math.log2(a)].split(",")[1]==="0";
 const keys=([u,v])=>u+v*(all+1);
 const word=w=>Array.from(w,c=>c==="+"?1:0);
 const start=[all,0], q=[[start,""]], seen=new Set([keys(start)]);
 let best=null,solution=null,n=0,cap=false;
 for(;n<q.length;n++){
  const [a,w]=q[n];
  if(empty(a[0]|a[1])){best=w;solution=ids[Math.log2(a[0]|a[1])];break;}
  if(w.length===16)continue;
  for(let c=0;c<2;c++){const b=step(a,c),k=keys(b);if(!seen.has(k)&&q.length<150000){seen.add(k);q.push([b,w+(c?"+":"-")]);}else if(!seen.has(k))cap=true;}
 }
 const bits=a=>a.toString(2).replaceAll("0","").length;
 function direct(w,k){let states=new Set();for(const t of ids)
  for(let i=-1;i<w.length;i++){if(k===0&&i!==-1)continue;let s=t;for(let j=0;j<w.length;j++)s=move(s,chars[w[j]^(j===i)]);states.add(s);}return [...states].sort()}
 function check(w){const a=word(w).reduce(step,start), exact=direct(word(w),0), uncertain=direct(word(w),1);
   if(exact.length!==bits(a[0])||uncertain.length!==bits(a[0]|a[1]))throw Error("direct replay mismatch");
   return {word:w,length:w.length,exact:exact.length,with_inversion:uncertain.length,terminal_states:uncertain}}
 const obs=["+---+","+-".repeat(24),"+".repeat(48),"-".repeat(48),"+---+".repeat(3)].map(check);
 const selected=best!==null?check(best):null;
 if(selected&&(selected.with_inversion!==1||selected.terminal_states[0]!==solution))throw Error("terminal replay mismatch");
 return {states:ids.length,enumerated:n+(best!==null?1:0),enqueued:q.length,cap,depth_limit:16,selected,obs};
}
console.log(JSON.stringify(run(),null,2));