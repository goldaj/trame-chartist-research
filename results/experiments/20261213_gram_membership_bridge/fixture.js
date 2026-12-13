console.log(JSON.stringify((()=>{
const states=[];
function visit(a){if(a.length===3){if(a.some(v=>v!==null))states.push(a);return}
 for(const s of [null,-1,0,1])visit([...a,s]);
}
visit([]);
const sign=Math.sign, mean=xs=>6/xs.length*xs.reduce((s,v)=>s+v,0);
const c={pairs:0,changed_support:0,no_overlap:0,comparable_on_overlap:0,flat_common_nonflat_total:0,opposite_total:0,flat_common_nonflat_zero_filled:0,zero_fill_reverses_common:0};
let witness;
for(const a of states)for(const b of states){
 c.pairs++;
 const aa=a.filter(v=>v!==null),bb=b.filter(v=>v!==null),change=a.some((v,i)=>(v===null)!==(b[i]===null));
 c.changed_support+=+change;
 const k=[0,1,2].filter(i=>a[i]!==null&&b[i]!==null);
 if(!k.length){c.no_overlap++;continue}
 c.comparable_on_overlap++;
 const ua=mean(k.map(i=>a[i])),ub=mean(k.map(i=>b[i])),inside=ub-ua;
 const ma=mean(aa),mb=mean(bb),total=mb-ma;
 const mix=(mb-ub)-(ma-ua);
 if(total!==inside+mix)throw Error('telescopes');
 if(!change&&mix!==0)throw Error('same universe');
 const zero=(b.reduce((s,v)=>s+(v??0),0)-a.reduce((s,v)=>s+(v??0),0))*2;
 if(!inside&&total){c.flat_common_nonflat_total++;witness??={a,b,inside,total}}
 if(inside&&sign(inside)===-sign(total))c.opposite_total++;
 if(!inside&&zero)c.flat_common_nonflat_zero_filled++;
 if(inside&&sign(zero)===-sign(inside))c.zero_fill_reverses_common++;
}
return {c,witness};
})(),null,2));
