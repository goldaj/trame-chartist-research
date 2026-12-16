const gcd=(a,b)=>b?gcd(b,a%b):a;
const encode=(a,targetSum)=>{
 const Q=a.reduce((s,x)=>s+x*x,0),den=targetSum**2,p=a[0],k=gcd(Q,den);
 const H=Q/k+'/'+den/k;
 const seq=[];let last=-1;
 for(const x of a){if(x===last)seq[seq.length-1]++;else{seq.push(1);last=x;}}
 const R=seq.join(':');
 const P=[20,30,40].filter(c=>p*100>targetSum*c).length;
 return {rank:R,HH:H,HH_rank:H+'|'+R,HH_peak:H+'|'+P};
};
function* parts(n,t,cap=t){
 if(n===0){if(t===0)yield [];return;}
 const from=Math.min(cap,t-n+1),to=Math.ceil(t/n);
 for(let x=from;x>=to;x--)for(const y of parts(n-1,t-x,x))yield [x,...y];
}
const sizes=[24,32], report={};
for(const t of sizes){
 const arms=Object.fromEntries(['rank','HH','HH_rank','HH_peak'].map(g=>[g,new Map()]));
 let n=0,labelcnt=[0,0,0,0];
 for(const a of parts(8,t)){
  n++;
  const label=2*+(100*a[0]>30*t)+ +(100*(a[0]+a[1]+a[2])>65*t);
  labelcnt[label]++;
  const codes=encode(a,t),change=encode(a.map(x=>7*x),7*t);
  for(const [name,code] of Object.entries(codes)){
   if(code!==change[name])throw Error('scale');
   const g=arms[name], row=g.get(code)??{cnt:[0,0,0,0],seen:[]};
   if(!row.cnt[label])row.seen.push({a,label});
   row.cnt[label]++;g.set(code,row);
  }
 }
 const out={};
 for(const [key,map] of Object.entries(arms)){
  const all=[...map.values()], bad=all.filter(x=>x.seen.length>1);
  out[key]={symbols:all.length,conflicting:bad.length,colliding:bad.reduce((s,x)=>s+x.cnt.reduce((a,b)=>a+b),0),correct_retro_max:all.reduce((a,x)=>a+Math.max(...x.cnt),0),example:bad[0]?.seen??null};
 }
 report[t]={n,labelcnt,constant_max:Math.max(...labelcnt),arms:out};
}
console.log(JSON.stringify(report,null,2));
