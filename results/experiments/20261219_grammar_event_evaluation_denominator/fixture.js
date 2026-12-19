// node fixture.js
const rows=Array.from({length:256},(_,i)=>({y:i&1,p:(i>>1)&1,c:((i>>2)&1)===1}));
function score(mask, fallback){
 const correct=[0,0], n=[0,0];let active=0;
 for(const {y,p,c} of rows){
  const on=mask({y,p,c});active+=+on;
  if(!on&&!fallback)continue;
  n[y]++;correct[y]+=+((on?p:1-p)===y);
 }
 return [active,n,correct,50*(correct[0]/n[0]+correct[1]/n[1])];
}
const full=score(()=>true,false), blind=score(x=>x.c,false), illegally=score(x=>x.y===x.p,false);
const blind_full=score(x=>x.c,true),illegal_full=score(x=>x.y===x.p,true);
const out={full,blind,illegally,blind_full,illegal_full};
if([full[3],blind[3],illegally[3],blind_full[3],illegal_full[3]].join()!=="50,50,100,50,100"||blind[0]!==illegally[0])throw Error("unexpected");
console.log(JSON.stringify(out));