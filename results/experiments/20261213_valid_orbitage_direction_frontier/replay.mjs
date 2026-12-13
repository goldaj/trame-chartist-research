import { readFileSync } from "node:fs";
const a=JSON.parse(readFileSync(process.argv[2],"utf-8"));
const [n0,n1]=a.n,den=2*n0*n1, num=Math.round(a.short*den);
const goal=Math.ceil(3*den/5);
const [g0,g1]=a.long_repairs,[b0,b1]=a.long_harms;
const bound=(tp,fp,c)=> (num+(c===0 ? tp*n1-fp*n0 : tp*n0-fp*n1))/den;
const frontier=Object.fromEntries([0,5,10,14,15].map(b=>[b,Math.max(0,Math.ceil((goal-num+b*n0)/n1))]));
if(Math.abs(a.short-num/den)>1e-14||Math.abs(a.headroom_two-(num+g0*n1+g1*n0)/den)>1e-14) throw Error("fraction replay");
const out={n:a.n,baseline:num/den,principal_oracle:bound(g0,0,0),inverse_oracle:bound(g1,0,1),
  precision_of_main_disagreements:g0/(g0+b1), required_good_by_bad:frontier,
  max_bad_with_all_good:Math.floor((num+g0*n1-goal)/n0),
  minimum_precision_feasible_main:g0/(g0+Math.floor((num+g0*n1-goal)/n0))};
console.log(JSON.stringify(out,null,2));
