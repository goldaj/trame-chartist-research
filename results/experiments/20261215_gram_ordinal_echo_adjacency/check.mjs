function run(){
 const perm=a=>a.length===0?[[]]:a.flatMap((x,i)=>perm(a.filter((_,k)=>k!==i)).map(y=>[x,...y]));
 const words=perm([0,1,2,3]).map(w=>w.flatMap((x,i)=>w.slice(i+1).map(y=>x<y)));
 const adj=new Set([0,3,5]), K=24;
 const join=words.map(w=>words.map(v=>w.reduce(([a,b],x,i)=>[a+(adj.has(i)&&x!==v[i]),b+(!adj.has(i)&&x!==v[i])],[0,0])));
 const stats=Array.from({length:3},()=>({ties:0,aliases_only:0,shift_donor:0,shift_word:0,recent:[0,0,0],split:[0,0,0]}));
 let n=0,exact=0;
 for(const d of join)for(let a=0;a<K;a++)for(let b=0;b<K;b++)for(let c=0;c<K;c++){
   const wordsHere=[a,b,c];
   const ds=wordsHere.map(j=>d[j]);
   const mins=Array.from({length:3},(_,k)=>{
     const ss=ds.map(([p,q])=>4*(p+q)+(k===1?p:k===2?q:0)); const m=Math.min(...ss);
     return ss.map((v,i)=>[v,i]).filter(([v])=>v===m).map(([,i])=>i);
   });
   const base=mins[0].at(-1); if(ds[base][0]+ds[base][1]===0)exact++;
   n++;
   for(let p=0;p<3;p++){
     const x=stats[p],m=mins[p],selected=m.at(-1),chg=wordsHere[selected]!==wordsHere[base];
     if(ds[selected][0]+ds[selected][1]!==ds[base][0]+ds[base][1])throw Error('changed the primary distance');
     x.ties+=m.length>1;
     x.aliases_only+=m.length>1&&m.every(i=>wordsHere[i]===wordsHere[selected]);
     x.shift_donor+=base!==selected;x.shift_word+=chg;x.recent[selected]++;
     for(const i of m)x.split[i]+=6/m.length;
   }
 }
 if(n!==24**4||exact!==39768||!stats.every(s=>s.split.every(k=>k===2*n)))throw Error('fixture');
 return {n,exact,tie_base:stats[0],adjacent:stats[1],nonadjacent:stats[2]};
}

console.log(JSON.stringify(run(),null,2));
