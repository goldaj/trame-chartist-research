// node fixture.js
const rows=Array.from({length:256},(_,i)=>{
 const session=i&1,noise=(i>>1)&3,value=((i>>3)&1)?1:-1;
 return {session,y:noise===3?1-session:session,value:session?value:0};
});
function best(key){
 const counts=new Map();
 for(const x of rows){const k=key(x);if(!counts.has(k))counts.set(k,[0,0]);counts.get(k)[x.y]++;}
 return [...counts.values()].reduce((a,c)=>a+Math.max(...c),0);
}
const out={constant:best(()=>0),zeroFill:best(r=>r.value),mask:best(r=>r.value!==0),
 calendar:best(r=>r.session),calendarAndPrice:best(r=>[r.session,r.value].join("/")),
 invertedPrice:best(r=>-r.value),activeOnly:rows.filter(r=>r.value!==0).length};
if(out.constant!==128||out.activeOnly!==128||
 [out.zeroFill,out.mask,out.calendar,out.calendarAndPrice,out.invertedPrice].some(n=>n!==192)||
 rows.filter(r=>r.y===0).length!==128)throw Error("unexpected");
console.log(JSON.stringify(out));