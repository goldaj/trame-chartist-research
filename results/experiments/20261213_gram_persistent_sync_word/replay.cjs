function run(){
 const initial="1,0,0";
 const move=(s,x)=>{
   const [q,n,last]=s.split(",").map(Number);
   return n===4||(n>=1&&(last===x)===(q===1))?[x,0,0].join(","):[q,n+1,x].join(",");
 };
 const chars=[-1,1], S=new Set([initial]);
 for(const s of S)for(const x of chars)S.add(move(s,x));
 const ids=[...S], all=(1<<ids.length)-1;
 const m=chars.map(x=>ids.map(s=>1<<ids.indexOf(move(s,x))));
 const step=(v,c)=>{let r=0;for(let i=0;i<ids.length;i++)if((v>>i)&1)r|=m[c][i];return r};
 const singleton=x=>x&&(x&(x-1))===0;
 const index=x=>Math.log2(x);
 const path=new Map([[all,[0,0]]]),q=[all];
 let firstAny=null,firstEmpty=null;
 function word(a){let w="";while(a!==all){const [p,c]=path.get(a);w=(c?"+":"-")+w;a=p;}return w;}
 for(let i=0;i<q.length;i++){
   const a=q[i];
   if(singleton(a)){
     if(firstAny===null)firstAny=word(a).length;
     if(firstEmpty===null&&ids[index(a)].split(",")[1]==="0")firstEmpty=word(a).length;
   }
   for(let c=0;c<2;c++){const b=step(a,c);if(!path.has(b)){path.set(b,[a,c]);q.push(b);}}
 }
 if(firstAny===null||firstEmpty===null||firstEmpty>19)throw Error("bound");
 function check(l,empty){
   const out=[];
   for(let x=0;x<(1<<l);x++){
     const w=Array.from({length:l},(_,i)=>(x>>i)&1);const v=w.reduce(step,all);
     if(!singleton(v))continue;
     if(new Set(ids.map(s=>w.reduce((t,c)=>move(t,chars[c]),s))).size!==1)throw Error("replay");
     const s=ids[index(v)];
     if(empty&&s.split(",")[1]!=="0")continue;
     out.push([w.map(c=>c?"+":"-").join(""),s]);
   }
   return out;
 }
 const any=check(firstAny,false),empty=check(firstEmpty,true);
 if(!any.length||!empty.length)throw Error("no anchors");
 const test=(arr)=>arr.reduce(step,all).toString(2).replaceAll("0","").length;
 return {reachable_sets:path.size,minimum_same_state:firstAny,words_any:any,minimum_empty_prefix:firstEmpty,words_empty:empty,
  controls:[12,24,48].map(n=>({n,constant_positive:test(Array(n).fill(1)),constant_negative:test(Array(n).fill(0)),alternating:test(Array.from({length:n},(_,i)=>i%2))}))};
}
console.log(JSON.stringify(run(),null,2));
