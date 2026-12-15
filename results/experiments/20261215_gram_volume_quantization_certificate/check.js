function run(){
 const main=[-1,0,1],witness=[-2,2];
 function score(center){
   let n=0, strict=0, signMatch=0, certified=0, errors=0;
   for(const z of center)for(const y of [-1,1])for(const e of [-1,0,1]){
     n++;const actual=[y,+(z+e>0)], naive=[y,+(z>0)];
     strict+=+(actual[1]!==naive[1]);signMatch+=+(actual[0]===naive[0]);
     const cert=+(z-1>0)===+(z+1>0);
     if(cert){certified++;errors+=+(actual[1]!==naive[1]);}
   }
   return {n,changes_with_naive_bit:strict,sign_matches:signMatch,certified,certification_errors:errors};
 }
 const a=score(main),b=score(witness);
 if(a.certification_errors||b.certification_errors||b.certified!==b.n)throw Error("fixture");
 return {threshold_neighborhood:a,outer_control:b};
}

console.log(JSON.stringify(run(),null,2));
