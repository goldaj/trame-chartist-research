function tables(n){
 const words=Array.from({length:1<<n},(_,bits)=>Array.from({length:n},(_,i)=>(bits>>i)&1));
 const fine=w=>w.filter((_,i)=>i%3===0).join("");
 const coarse=(w,glide)=>w.flatMap((_,i)=>i>=2&&(glide||i%3===2)?[+(w[i]+w[i-1]+w[i-2]>=2)]:[]).join("");
 const fuzzy=w=>w.filter((_,i)=>i%3===1).join("");
 const projection=w=>[fine(w),coarse(w,true),fine(w)+"/"+coarse(w,true),fine(w)+"/"+coarse(w,false),fuzzy(w)+"/"+coarse(w,true)];
 const freq=Array.from({length:5},()=>new Map()),keys=words.map(projection);
 keys.forEach(f=>f.forEach((v,i)=>freq[i].set(v,(freq[i].get(v)??0)+1)));
 return keys.map(f=>f.map((v,i)=>freq[i].get(v)));
}
function count(w,{fine=true,coarse=true,glide=true,shift=0}={}){
 let state=[1,0,0,0];
 for(let i=0;i<w.length;i++){
  const out=[0,0,0,0];
  const m=i>=2?+(w[i-2]+w[i-1]+w[i]>=2):-1;
  for(let prev=0;prev<4;prev++)for(let bit=0;bit<=1;bit++){
   if(fine&&i%3===shift&&bit!==w[i])continue;
   if(coarse&&m>=0&&(glide||i%3===2)&&+((prev>>1)+(prev&1)+bit>=2)!==m)continue;
   out[((prev&1)<<1)|bit]+=state[prev];
  }
  state=out;
 }
 return state.reduce((a,b)=>a+b,0);
}
function audit(){
 let checks=0,firstByPhase={},newExtraWest=0,oldAmbiguous=0,reopen=0,hole=0,first=0;
 for(let n=4;n<=10;n++){
  const table=tables(n);
  for(let word=0;word<1<<n;word++){
   const w=Array.from({length:n},(_,i)=>(word>>i)&1);
   const v=[count(w,{coarse:false}),count(w,{fine:false}),count(w),count(w,{glide:false}),count(w,{shift:1})];
   if(v.some((a,i)=>a!==table[word][i]))throw Error("DP mismatch");
   checks+=5;
   const joint=v[2]===1&&v[0]>1&&v[1]>1;
   let was=false;
   for(let p=4;p<n;p++){
    const s=w.slice(0,p);
    if(count(s)===1&&count(s,{coarse:false})>1&&count(s,{fine:false})>1){was=true;break;}
   }
   if(joint&&!was){
    first++;
    const phase=(n-1)%3;firstByPhase[phase]=(firstByPhase[phase]??0)+1;
    const prev=w.slice(0,-1);
    if(count(prev)>1)oldAmbiguous++;
    const hidden=count(w,{fine:true,coarse:false});
    if(hidden>1&&count(w,{fine:false})===1)hole++;
    if(n===10)newExtraWest++;
   }
   if(!joint&&count(w)>1&&was)reopen++;
  }
 }
 if(hole)throw Error("the ablations disagree");
 return{checks,first_distinct_prefixes:first,first_by_phase:firstByPhase,previous_combination_ambiguous:oldAmbiguous,reopens_on_later_prefixes:reopen,first_at_length10:newExtraWest};
}
console.log(JSON.stringify(audit(),null,2));