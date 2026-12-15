function experiment(){
 const perm=a=>a.length===0?[[]]:a.flatMap((x,i)=>perm(a.filter((_,k)=>k!==i)).map(y=>[x,...y]));
 const words=perm([0,1,2,3]).map(w=>w.flatMap((x,i)=>w.slice(i+1).map(y=>x<y)));
 function distance(x,y){return x.reduce((s,a,i)=>s+(a!==y[i]),0)}
 const recent=[0,0,0],old=[0,0,0],split=[0,0,0];let exact=0,ties=0,N=0;
 for(const w of words){
   const ds=words.map(x=>distance(w,x));
   for(const a of ds)for(const b of ds)for(const c of ds){
     const x=[a,b,c],d=Math.min(...x),m=x.map((v,i)=>[v,i]).filter(([v])=>v===d).map(([,i])=>i);
     recent[m.at(-1)]++;old[m[0]]++;for(const j of m)split[j]+=6/m.length;
     exact+=d===0;ties+=m.length>1;N++;
   }
 }
 const frac=(a,b)=>a.map(x=>x/b);
 if(N!==24**4||exact!==24*(24**3-23**3)||!recent.every((x,j)=>x===old[2-j])||!split.every(x=>x===2*N))throw Error("fixture");
 return {n:N,recent_count:recent,old_count:old,split_ticks:split,recent:frac(recent,N),old:frac(old,N),split:frac(split,6*N),exact,exact_fraction:exact/N,ties,tie_fraction:ties/N};
}

console.log(JSON.stringify(experiment(),null,2));
