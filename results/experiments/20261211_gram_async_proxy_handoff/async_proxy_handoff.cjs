// node async_proxy_handoff.cjs
const assert=require("node:assert/strict");
function closes(seq){
 let ever=0,last=0;
 const t=[0,0,0];
 seq.forEach((v,j)=>{
  // Bit set = current leader differs from this reading's initial leader.
  ever|=v;
  if(ever===7&&!t[0])t[0]=j+1;
  if(v===7&&!t[1])t[1]=j+1;
  if((v^last)===7&&!t[2])t[2]=j+1;
  last=v;
 });
 return t;
}
const r={n:0,memory:0,all_still_changed:0,all_simultaneous:0,memory_only:0,prefix_checks:0};let witness=null;
for(let a=0;a<8;a++)for(let b=0;b<8;b++)for(let c=0;c<8;c++){
 const seq=[a,b,c],x=closes(seq);r.n++;
 for(let i=0;i<=3;i++){assert.deepEqual(closes(seq.slice(0,i)),x.map(v=>v<=i?v:0));r.prefix_checks++}
 if(x[0])r.memory++;
 if(x[1]){r.all_still_changed++;assert.ok(x[0]&&x[0]<=x[1])}
 if(x[2])r.all_simultaneous++;
 if(x[0]&&!x[1]&&!x[2]){r.memory_only++;if(!witness)witness=seq}
}
console.log(JSON.stringify({r,witness},null,2));
