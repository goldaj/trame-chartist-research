const fs=require("fs");
function run(input){
const wti=input.wti,brent=input.brent;
function moves(prices,scale){
 return prices.slice(1).map((b,j)=>{
  const a=prices[j];
  if(a===b)throw Error("equal fixture");
  return {crossing:a*b<0,log_valid:a>0&&b>0,ratio_bad:a===0||Math.sign(b/a-1)!==Math.sign(b-a),asinh:Math.asinh(b/scale)-Math.asinh(a/scale),direction:Math.sign(b-a)};
 });
}
const summarize=(p)=>{
 const original=moves(p,10),cents=moves(p.map(x=>100*x),1000);
 if(!original.every((v,i)=>Math.abs(v.asinh-cents[i].asinh)<1e-10&&Math.sign(v.asinh)===v.direction))throw Error("unit invariance");
 return {n:original.length,zero_crossings:original.filter(x=>x.crossing).length,log_undefined:original.filter(x=>!x.log_valid).length,ratio_wrong_direction:original.filter(x=>x.ratio_bad).length,unit_invariant:true,crossing_details:original.filter(x=>x.crossing).map(x=>[x.direction,x.asinh])};
};
return {WTI:summarize(wti),Brent:summarize(brent)};
}
console.log(JSON.stringify(run(JSON.parse(fs.readFileSync(0,"utf8"))),null,2));
