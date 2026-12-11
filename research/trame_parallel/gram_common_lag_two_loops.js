function masks(q,t,a,b){
 let A=0,B=0;
 for(let d=0;d<3;d++){const v=q[t-d];if(v===a)A|=1<<d;if(v===b)B|=1<<d;}
 return [A,B];
}
function sweep(){
 const counts={records:3**9,prior_joint:0,main:0,instant_break:0,any_missing:0,local_mismatch:0,main_when_current_matches_either:0};
 let example={};
 for(let a=0;a<3**9;a++){
  let b=a;const w=Array.from({length:9},()=>{const v=b%3-1;b=Math.floor(b/3);return v}),q=w.slice(0,5);
  const x=masks(q,2,w[5],w[6]),z=masks(q,4,w[7],w[8]);
  if(x[0]&x[1]){
   counts.prior_joint++;
   if(z[0]&&z[1]&&!(z[0]&z[1])){
    counts.main++;
    if((z[0]|z[1])&1)counts.main_when_current_matches_either++;
    example.main??=w;
   }
   if(!((z[0]&z[1])&1))counts.instant_break++;
   if(!z[0]||!z[1])counts.any_missing++;
   if(w[7]!==w[8])counts.local_mismatch++;
  }
 }
 return {counts,example};
}
console.log(JSON.stringify(sweep(),null,2));