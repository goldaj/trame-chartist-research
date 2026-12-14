const rng=s=>()=>{s^=s<<13;s^=s>>>17;s^=s<<5;return (s>>>0)/4294967296};
function draw(n,seed,world){
 const r=rng(seed);
 const t=Array.from({length:2},()=>Array(8).fill(0));
 for(let j=0;j<n;j++){
  const a=+(r()>.5),b=+(r()>.5),c=+(r()>.5),u=r();
  let y=world==='single'?a:world==='xy'?a^b:world==='xyz'?a^b^c:+(u>.5);
  if(world!=='null'&&u<.25)y^=1;
  t[y][4*a+2*b+c]++;
 }
 return t;
}
function fit(t,kind){
 const marginal=t.map(row=>[4,2,1].map(bit=>[0,1].map(b=>(1+row.reduce((s,n,i)=>s+Number(Boolean(i&bit)===Boolean(b))*n,0))/(2+row.reduce((a,b)=>a+b,0)))));
 const pair=t.map(row=>[0,1,2,3].map(q=>(row[2*q]+row[2*q+1]+1)/(4+row.reduce((a,b)=>a+b,0))));
 const joint=t.map(row=>row.map(q=>(q+1)/(8+row.reduce((a,b)=>a+b,0))));
 return Array.from({length:8},(_,i)=>{
 const entries=[0,1].map(y=>{
   const f=marginal[y][0][i>>2]*marginal[y][1][i>>1&1]*marginal[y][2][i&1];
   if(kind==='fac')return f;
   if(kind==='pair')return pair[y][i>>1]*marginal[y][2][i&1];
   if(kind==='joint')return joint[y][i];
   return .5*(joint[y][i]+f);
 });
 return entries[1]/(entries[0]+entries[1]);
 });
}
const out={};
for(const world of ['single','xy','xyz','null'])for(const n of [32,128,512])for(let rep=0;rep<64;rep++){
 const tr=draw(n,173487+rep*8161,world),t=draw(20000,6724932+rep*10121,world);
 for(const kind of ['fac','pair','joint','shrink'])for(const flip of [0,1]){
 const q=fit(tr,kind), k=world+'_'+n+'_'+kind+'_'+flip;const v=out[k]??={BA:0,Brier:0};
 let score=0,brier=0;
 for(const y of [0,1]){
 const n=t[y].reduce((a,b)=>a+b,0);
 for(let i=0;i<8;i++){const p=q[i^flip];score+=.5*t[y][i]*Number(Number(p>.5)===y)/n;
 brier+=t[y][i]*(p-y)**2/20000;}
 }
 v.BA+=score/64;v.Brier+=brier/64;
 }}
console.log(JSON.stringify(out,null,2));