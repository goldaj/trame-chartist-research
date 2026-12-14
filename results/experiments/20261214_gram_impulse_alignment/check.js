const letters=[-3,-2,-1,1,2,3], abs=Math.abs, sign=Math.sign;
function parse(w){
 const p=[],m=[],out={strict:null,inv:null,count:null};
 for(let i=0;i<w.length;i++){
  const a=w[i]; (a>0?p:m).push(abs(a));const k=p.length;
  if(k!==m.length||(k!==2&&k!==3))continue;
  const delta=p.map((v,j)=>v-m[j]);
  const s=[...p].sort((a,b)=>a-b).map((v,j)=>v-[...m].sort((a,b)=>a-b)[j]);
  const cost=x=>x.reduce((t,v)=>t+abs(v),0);
  const tilt=x=>sign(x.at(-1)-x[0]);const base=sign(delta.reduce((t,v)=>t+v,0));
  const f={front:i+1,k,cost:cost(delta),inventoryCost:cost(s),base,tilt:tilt(delta),sortedTilt:tilt(s),delta,p:[...p],m:[...m]};
  if(f.inventoryCost>f.cost)throw Error('optimal matching');
  out.count??=f;if(f.inventoryCost<=1)out.inv??=f;if(f.cost<=1)out.strict??=f;
 }
 return out;
}
const totals={n:0,inventory:0,calendar:0,strict:0,early:0,strictLater:0,inventoryOnly:0,noTilt:0,oppNet:0,oppInventory:0,mismatchFirst:0,mismatchLast:0,mismatchMiddle:0,mismatchNone:0};
const fixtures={};
const simp=v=>v&&[v.front,v.tilt||0,v.cost];
function run(w){
 if(w.length<7){for(const x of letters)run([...w,x]);return;}
 totals.n++;const {strict:s,inv:i,count:c}=parse(w);
 if(c)totals.calendar++;if(i)totals.inventory++;if(i&&!s){totals.inventoryOnly++;fixtures.inventoryOnly??={w,inv:i};}
 if(!s)return;
 totals.strict++;if(s.front<7)totals.early++;
 if(s.front>i.front){totals.strictLater++;fixtures.strictLater??={w,strict:s,inv:i};}
 if(s.tilt===0)totals.noTilt++;
 if(s.tilt*s.base<0){totals.oppNet++;fixtures.oppNet??={w,s};}
 if(s.tilt*s.sortedTilt<0){totals.oppInventory++;fixtures.oppInventory??={w,s};}
 if(JSON.stringify(simp(s))!==JSON.stringify(simp(parse(w.slice(0,s.front)).strict)))throw Error('retroactive');
 const inv=parse(w.map(x=>-x)).strict;
 if(inv.front!==s.front||inv.cost!==s.cost||inv.tilt!==-s.tilt)throw Error('sign reflection');
 const j=s.delta.findIndex(x=>x!==0);
 totals[j<0?'mismatchNone':j===0?'mismatchFirst':j===s.k-1?'mismatchLast':'mismatchMiddle']++;
 const reconstruction=j===0?-s.base:j===s.k-1?s.base:0;
 if(reconstruction!==s.tilt)throw Error('sparse mismatch factorization');
}
run([]);console.log(JSON.stringify({totals,fixtures},null,2));