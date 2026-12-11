const assert=(ok)=>{if(!ok)throw Error("origin guard");};
export function cutoff(targetClose,horizon,delay){
 assert(Number.isSafeInteger(targetClose)&&[3600,86400].includes(horizon));
 assert(Number.isSafeInteger(delay)&&delay>=0);
 const origin=targetClose-horizon;return {origin,cut:origin-delay};
}
export function admit(targetClose,horizon,delay,available,includeBoundary=false){
 if(available==null)return false;
 assert(Number.isSafeInteger(available)&&typeof includeBoundary==="boolean");
 const {cut}=cutoff(targetClose,horizon,delay);
 return includeBoundary?available<=cut:available<cut;
}
export function fixtures(){
 const t=1577836800;
 let n=0,future_in_legacy=0;
 for(const h of [3600,86400])for(const d of [0,5,300,10800])for(const closed of [false,true]){
  const {origin,cut}=cutoff(t,h,d);
  for(let k=-120;k<=120;k++){
   const a=cut+k;
   assert(admit(t,h,d,a,closed)===(closed?k<=0:k<0));n++;
  }
  assert(!admit(t,h,d,null,closed));
  for (const a of [origin+1,origin+Math.floor(h/2),t-1,t]){
   assert(!admit(t,h,d,a,closed));future_in_legacy+=closed?a<=t-d:a<t-d;
  }
 }
 for(const v of [-1,.3,NaN,Infinity]){
  let rejected=false;try{cutoff(t,3600,v)}catch{rejected=true;}
  assert(rejected);
 }
 return {checks_near_cut:n,legacy_would_admit_target_window:future_in_legacy,unknown_is_masked:true,boundary_strict_by_default:true};
}
console.log(JSON.stringify(fixtures(),null,2));