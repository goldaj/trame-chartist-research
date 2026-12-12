const assert = (ok) => {if (!ok) throw Error("failed check")};
function state(k, n, u) {
  const total = k+n+u;
  if (!total) return "NO_RATION";
  if (2*k >= total) return "YES";
  if (2*(k+u) < total) return "NO";
  return "UNKNOWN";
}
let panels = 0, completions = 0, refined = 0, unknown = 0;
for(let k=0;k<=5;k++) for(let n=0;n<=5;n++) for(let u=0;u<=5;u++){
  if (!(k+n+u)) continue;
  const s=state(k,n,u);
  panels++;
  if(s==="UNKNOWN") unknown++;
  const possible = new Set();
  for(let i=0;i<=u;i++){
    possible.add(state(k+i,n+u-i,0)); completions++;
  }
  assert(s==="UNKNOWN" ? possible.size===2 : possible.size===1&&possible.has(s));
  if(u>0){
    for(const result of [state(k+1,n,u-1),state(k,n+1,u-1)]){
      assert(s==="UNKNOWN"||s===result); refined++;
    }
  }
}
assert(state(0,0,4)==="UNKNOWN" && state(0,4,0)==="NO");
function boundaries(stream, fixed) {
  let open=0;
  let closed=[];
  for(const [i,s] of stream.entries()){
    if(s==="NO_RATION") continue;
    open++;
    if(open===3||(!fixed&&s!=="UNKNOWN")){
      closed.push({event:i+1,word: fixed ? s : s==="UNKNOWN" ? "EXPIRED":s});
      open=0;
    }
  }
  return {closed,open};
}
const a=["UNKNOWN","UNKNOWN","YES","NO","UNKNOWN","UNKNOWN","UNKNOWN","YES","UNKNOWN"];
const b=["UNKNOWN","YES","NO","UNKNOWN","UNKNOWN","UNKNOWN","YES","UNKNOWN","UNKNOWN"];
const af=boundaries(a,false), bf=boundaries(b,false), fixed=boundaries(a,true);
assert(af.closed.map(x=>x.event).join()==="3,4,7,8");
assert(bf.closed.map(x=>x.event).join()==="2,3,6,7");
assert(fixed.closed.map(x=>x.event).join()==="3,6,9");
assert(af.open===1 && bf.open===2);
console.log(JSON.stringify({panels,completions,refined,unknown,af,bf,fixed},null,2));
