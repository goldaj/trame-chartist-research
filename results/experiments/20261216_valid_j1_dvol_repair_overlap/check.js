const fs=require('node:fs');
const which=['spot_centered','dvol_centered','fusion_centered','delayed_centered'];
function confusion(x,key){
 const d=x.scores[key],u=x.truth_up,s=x.test-u;
 const C=Array.from({length:u+1},(_,tp)=>({tp,tn:s-d.pred_up+tp})).filter(({tp,tn})=>tn>=0&&tn<=s&&Math.abs(50*(tp/u+tn/s)-d.ba)<1e-10);
 if(C.length!==1)throw Error(key+' ambiguous');
 return C[0];
}
function cases(x){
 const z=confusion(x,'base'),cap=[x.truth_up-z.tp,x.test-x.truth_up-z.tn],true0=[z.tp,z.tn];
 const arm=which.map(k=>{
  const y=confusion(x,k), v=x.scores[k],d=[y.tp-z.tp,y.tn-z.tn];
  const options=[];
  for(let i=0;i<=v.repair;i++){
   const re=[i,v.repair-i],hr=re.map((q,j)=>q-d[j]);
   if(re.every((w,j)=>w<=cap[j])&&hr.every((w,j)=>w>=0&&w<=true0[j])&&hr[0]+hr[1]===v.harm)options.push(re);
  }
  if(!options.length)throw Error(k+' infeasible');
  return options;
 });
 const res=[];
 for(const a of arm[0])for(const b of arm[1])for(const c of arm[2])for(const d of arm[3]){
  const use=[a,b,c,d];
  res.push([cap.map((_,j)=>Math.max(...use.map(w=>w[j]))),cap.map((v,j)=>Math.min(v,use.reduce((s,w)=>s+w[j],0)))]);
 }
 return {cap,true0,res,range:arm};
}
function run(arr){
 const sets=arr.map(cases),total=arr.reduce((s,w)=>s+w.test,0),pos=arr.reduce((s,w)=>s+w.truth_up,0);
 const calc=(a,b)=>50*(a/pos+b/(total-pos));
 const base=calc(...sets[0].true0.map((v,j)=>v+sets[1].true0[j]));
 let lo={v:Infinity},hi={v:-Infinity};
 for(const a of sets[0].res)for(const b of sets[1].res){
  const first=a[0].map((v,i)=>v+b[0][i]),last=a[1].map((v,i)=>v+b[1][i]);
  const x=base+calc(...first),y=base+calc(...last);
  if(x<lo.v)lo={v:x,repairs:first};if(y>hi.v)hi={v:y,repairs:last};
 }
 return {total,pos,base,lo,hi,classes:sets.map(s=>({cap:s.cap,true0:s.true0,allocations:s.range}))};
}
console.log(JSON.stringify(run(process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')).D1)),null,2));
