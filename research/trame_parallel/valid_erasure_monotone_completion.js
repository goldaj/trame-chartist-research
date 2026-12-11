function run(){
function one(x){let s=0;for(let i=0;i<x.length;i++){s+=x[i];if(Math.abs(s)>=3)return [i+1,Math.sign(s)];}return [0,0];}
function confirm(paths){
 const [a,d]=paths[0];
 return a&&paths.every(q=>q[0]>0&&q[1]===d)?[Math.min(...paths.map(p=>p[0])),Math.max(...paths.map(p=>p[0])),d]:[0,0,0];
}
function completions(x){const j=x.indexOf(null);return j<0?[x]:[-1,0,1].flatMap(a=>completions(x.map((v,k)=>k===j?a:v)));}
const eq=(a,b)=>a.every((v,i)=>v===b[i]);
const C={cases:0,confirmed:0,confirmed_after_gap:0,uncertain_time_confirmed:0,extremes_same:0,one_gap:0,two_gaps:0};
for(let n=0;n<3**6;n++){
 let k=n;const s=Array.from({length:6},()=>{const v=k%3;k=Math.floor(k/3);return v-1;});
 for(let j=0;j<s.length;j++)for(let q=j;q<s.length;q++){
   const x=s.map((v,i)=>i===j||i===q?null:v);
   const full=confirm(completions(x).map(one));
   const extreme=confirm([one(x.map(v=>v??-1)),one(x.map(v=>v??1))]);
   if(!eq(full,extreme))throw Error("extreme completions differ");
   C.cases++;C.extremes_same++;C.one_gap+=+(q===j);C.two_gaps+=+(q!==j);
   C.confirmed+=+(full[1]>0);C.confirmed_after_gap+=+(full[1]>j+1);
   C.uncertain_time_confirmed+=+(full[1]>full[0]);
   if(full[1]){
      const prefix=x.slice(0,full[1]);
      if(!eq(full,confirm(completions(prefix).map(one))))throw Error("future confirmation used");
   }
 }
}
return C;
}
console.log(JSON.stringify(run(), null, 2));
