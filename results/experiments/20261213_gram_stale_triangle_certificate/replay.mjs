const residual=([a,b,c])=>a+b-c;
function interval({x,b}){
 if(!b||b.some(v=>!Number.isFinite(v)||v<0))return {state:"unknown"};
 let v=[];for(const a of [-1,1])for(const d of [-1,1])for(const c of [-1,1])
   v.push(residual(x.map((w,i)=>w+b[i]*[a,d,c][i])));
 const r=residual(x),s=b.reduce((u,k)=>u+k,0),min=Math.min(...v),max=Math.max(...v);
 if(min!==r-s||max!==r+s)throw Error("corner enumeration");
 return {r,min,max,state:min>0?"positive":max<0?"negative":min===0&&max===0?"zero":"ambiguous"};
}
const stale={x:[10,5,12],b:[2,1,1]},fresh={x:[10,5,12],b:[1,0,1]},
 unknown={x:[10,5,12]},negative={x:[5,5,14],b:[1,1,1]};
const cut=xs=>xs.findIndex(x=>["positive","negative"].includes(interval(x).state))+1;
const derived=[];
for(const u of [8,12])for(const v of [3,7])derived.push(residual([u,v,u+v]));
if(cut([stale,unknown,fresh])!==3||cut([stale,unknown,fresh,negative])!==3||derived.some(Boolean))throw Error("fixture");
console.log(JSON.stringify({stale:interval(stale),fresh:interval(fresh),missing_bound:interval(unknown),
 negative:interval(negative),derived_residual_min:Math.min(...derived),derived_residual_max:Math.max(...derived)},null,2));
