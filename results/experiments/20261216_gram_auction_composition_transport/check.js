const comp=[];
for(let a=0;a<=8;a++)for(let b=0;b<=8;b++){
 const c=12-a-b;
 if(c>=0&&c<=8)comp.push([a,b,c]);
}
const vdiff=(a,b)=>a.map((v,j)=>b[j]-v);
function outcome(d){
 if(d.every(x=>x===0))return "stable";
 const lo=Math.min(...d),hi=Math.max(...d);
 return "g:"+d.map((x,j)=>x===hi?j:null).filter(j=>j!==null).join("")+"/l:"+d.map((x,j)=>x===lo?j:null).filter(j=>j!==null).join("");
}
function keys(a,b,s){
 const d=vdiff(a,b);
 const move=d.reduce((w,x)=>w+Math.abs(x),0)/2;
 const sign=d.map(Math.sign);
 return [String(24*s/(12*s)),String(sign[0]),sign[0]+":"+move/(12*s),sign.join(",")+":"+move/(12*s)];
}
const names=["ratio","dealer","dealer_move","all_signs_move"];
const rows=names.map(()=>new Map()), count=comp.length**2;
let ambiguity=null;
for(const a of comp)for(const b of comp){
 const d=vdiff(a,b), y=outcome(d), tags=keys(a,b,1);
 if(tags.join("|")!==keys(a.map(x=>2*x),b.map(x=>2*x),2).join("|"))throw Error("scale invariance");
 for(let j=0;j<names.length;j++){
  const m=rows[j];const k=tags[j];
  if(!m.has(k))m.set(k,{n:0,types:new Map()});
  const v=m.get(k);v.n++;
  if(!v.types.has(y))v.types.set(y,{a,b,d,out:y});
  if(j===3&&v.types.size>1&&!ambiguity)ambiguity={code:k,examples:[...v.types.values()]};
 }
}
const out={};
for(const [j,m] of rows.entries()){
 const groups=[...m.values()];
 out[names[j]]={classes:m.size,outcomes:new Set(groups.flatMap(g=>[...g.types.keys()])).size,certain_paths:groups.reduce((n,g)=>n+(g.types.size===1?g.n:0),0),max_alias:Math.max(...groups.map(g=>g.types.size))};
}
if(!ambiguity||out.ratio.certain_paths>0||out.all_signs_move.certain_paths<=out.dealer_move.certain_paths)throw Error("missing witness");
console.log(JSON.stringify({pairs:count,compositions:comp.length,out,ambiguity},null,2));
