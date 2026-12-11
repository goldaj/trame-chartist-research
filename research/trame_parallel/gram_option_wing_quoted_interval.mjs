// Supply already deduplicated current per-instrument quotes, not arbitrary history.
import assert from "node:assert/strict";
export function wing(input,expiry,t){
 const a=input.filter(q=>q.exp===expiry&&q.t<t&&t-q.t<=120&&q.bid>0&&q.ask>=q.bid);
 const exact=a.filter(q=>q.d===25).sort((a,b)=>b.t-a.t)[0];
 if(exact)return [exact.bid,exact.ask];
 const near=(dir)=>a.filter(q=>dir*(q.d-25)>0).sort((a,b)=>dir*(a.d-b.d)||b.t-a.t)[0];
 const l=near(-1),r=near(1);
 if(!l||!r)return null;
 const w=(25-l.d)/(r.d-l.d);
 return [(1-w)*l.bid+w*r.bid,(1-w)*l.ask+w*r.ask];
}
export function risk(c,p,expiry,t){
 const a=wing(c,expiry,t),b=wing(p,expiry,t);
 return a&&b?[a[0]-b[1],a[1]-b[0]]:null;
}
const tag=(r)=>r===null?"absent":r[0]>0?"positive":r[1]<0?"negative":r[0]===0&&r[1]===0?"zero":"ambiguous";
const Q=(bid,ask,d,t=59,exp="same")=>({bid,ask,d,t,exp});
const st={fixture_n:6561,ambiguous:0,definite:0,exact_zero:0,midpoint_nonzero_but_ambiguous:0};
for(let m=0;m<st.fixture_n;m++){
 let n=m;const v=Array.from({length:8},()=>{const j=n%3;n=Math.floor(n/3);return j;});
 const q=Array.from({length:4},(_,i)=>Q(1+v[2*i],1+v[2*i]+v[2*i+1],i%2===0?20:30));
 const a=q.slice(0,2),b=q.slice(2);
 const r=risk(a,b,"same",60);
 const corners=Array.from({length:16},(_,i)=>q.map((z,j)=>z[(i>>j)&1?"bid":"ask"]));
 const vdiff=corners.map(v=>.5*(v[0]+v[1]-v[2]-v[3]));
 assert.deepEqual(r,[Math.min(...vdiff),Math.max(...vdiff)]);
 assert.deepEqual(risk(b,a,"same",60),[-r[1]||0,-r[0]||0]);
 assert.deepEqual(risk([...a,Q(80,90,25,60)],b,"same",60),r);
 assert.equal(risk([a[0]],b,"same",60),null);
 assert.equal(risk(a,b.map(q=>({...q,exp:"different"})),"same",60),null);
 const state=tag(r);
 if(state==="positive"||state==="negative")st.definite++;
 else if(state==="zero")st.exact_zero++;
 else {st.ambiguous++;st.midpoint_nonzero_but_ambiguous+=r[0]+r[1]!==0;}
}
assert.deepEqual(wing([Q(5,9,24),Q(8,12,27)],"same",60),[6,10]);
console.log(JSON.stringify(st,null,2));
