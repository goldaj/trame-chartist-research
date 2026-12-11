function tokenize(a){
 let last=null,out=[];
 for(let i=0;i<a.length;i++){
  const z=a[i];
  if(z===3){last=null;continue;}
  if(last&&i-last[0]>3)last=null;
  if(z===0)continue;
  if(last&&z!==last[1]){out.push([i,last[1],z]);last=null;}
  else last=[i,z];
 }
 return out;
}
function ctl(a){
 const c=Array(4).fill(0),d=Array(16).fill(0);
 for(let i=0;i<a.length;i++){c[a[i]]++;if(i)d[a[i-1]*4+a[i]]++;}
 return [c.join(','),[...c,...d].join(',')];
}
function decode(q){let a=[];for(let i=0;i<8;i++){a.push(q&3);q>>=2;}return a;}
function run(){
 const groups=[new Map(),new Map()];let emit=0;
 for(let i=0;i<4**8;i++){
  const x=decode(i),y=tokenize(x), key=y.map(e=>e[1]).join(',');
  if(y.length)emit++;
  const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const swap=j=>j===1?2:j===2?1:j;
  if(!eq(y.map(([j,r,s])=>[j,swap(r),swap(s)]),tokenize(x.map(swap))))throw Error('symmetry');
  for(let k=0;k<9;k++)if(!eq(y.filter(e=>e[0]<k),tokenize(x.slice(0,k))))throw Error('prefix');
  for(const [j,l] of ctl(x).entries()){
   const d=groups[j];if(!d.has(l))d.set(l,new Map());
   if(!d.get(l).has(key))d.get(l).set(key,i);
  }
 }
 return {words:4**8,emit,groups:groups.map(d=>{
   const enc=[...d.values()].filter(z=>z.size>1);
   const p=[...enc[0].values()].slice(0,2).map(i=>({x:decode(i),relay:tokenize(decode(i))}));
   return {classes:d.size,distinct_encodings:enc.length,example:p};
 })};
}
console.log(JSON.stringify(run(),null,2));