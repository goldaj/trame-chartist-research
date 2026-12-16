const step=[-3,-1,1,3],out={};
for(const mode of ["fixed_budget","dynamic_budget"])out[mode]={n:0,without_first:0,no_one_step:0,open_next:0,common:0,hist:{},outcomes:{},right:0,one_step:0,one_step_match:0};
function parse(v,adapt){
 let emit=[],B=4,s=0,net=0,old=0;
 for(let j=0;j<v.length;j++){
  const z=v[j];s+=Math.abs(z);net+=z;
  if(s>=B){emit.push({tap:j+1,net,elapsed:j+1-old});old=j+1;B=adapt&&2*Math.abs(net)<=s?3:(adapt?5:4);s=0;net=0;}
 }
 return emit;
}
const trial=v=>{
 for(const [mode,o] of Object.entries(out)){
  o.n++;
  const [a,b]=parse(v,mode==="dynamic_budget");
  if(!a){o.without_first++;continue;}
  if(a.tap>=v.length){o.no_one_step++;continue;}
  if(!b){o.open_next++;continue;}
  o.common++;
  const act=Math.sign(v[a.tap]),ev=Math.sign(b.net),d=b.elapsed;
  o.hist[d]=(o.hist[d]??0)+1;
  const key=act+'/'+ev;o.outcomes[key]=(o.outcomes[key]??0)+1;
  o.right+= +(act===ev);
  if(d===1){o.one_step++;o.one_step_match+=+(act===ev);}
 }
};
const walk=(v=[])=>v.length===6?trial(v):step.forEach(z=>walk([...v,z]));walk();
for(const o of Object.values(out)){
 if(o.n!==o.without_first+o.no_one_step+o.open_next+o.common||o.one_step!==o.one_step_match)throw Error('partition');
 const hist=Object.entries(o.hist);
 let total=0;o.median_delay=hist.find(([k,n])=>(total+=n)>=o.common/2)[0];
 o.zero_event=Object.entries(o.outcomes).filter(([k])=>k.endsWith('/0')).reduce((s,[_,n])=>s+n,0);
 o.sign_match=o.right/o.common;
}
console.log(JSON.stringify(out,null,2));
