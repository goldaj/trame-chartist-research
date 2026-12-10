// All signs in [0,1], only temporal recombination can make an odd triangle.
const E=(x,a,b)=>((x>>a)^(x>>b))&1;
function audit(){
 let cases=0,sim=0,three=0,two=[0,0,0],bad=[0,0,0],example=null,oddError=0;
 for(let a=0;a<8;a++)for(let b=0;b<8;b++)for(let c=0;c<8;c++){
  cases++;
  if(E(a,0,1)^E(a,1,2)^E(a,0,2))sim++;
  const live=E(a,0,1)^E(b,1,2)^E(c,0,2);
  three+=live;
  const v=[E(a,0,1)^E(a,1,2)^E(c,0,2),E(a,0,1)^E(b,1,2)^E(a,0,2),E(a,0,1)^E(b,1,2)^E(b,0,2)];
  const w=[E(a,0,2)^E(c,0,2),E(a,1,2)^E(b,1,2),E(a,0,1)^E(b,0,1)];
  for(let i=0;i<3;i++){two[i]+=v[i];bad[i]+=v[i]!==w[i];}
  oddError+=live!==(v[0]^v[1]);
  if(live && v[0] && !v[1] && !example)example={a,b,c};
 }
 if(sim||bad.some(Boolean)||!example||oddError)throw Error('identity or separation');
 return {cases,sim,three,two,bad,oddError,example};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
