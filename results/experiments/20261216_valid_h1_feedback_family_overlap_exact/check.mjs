import {readFileSync} from "node:fs";
export function run(raw){
const s=x=>x.reduce((a,b)=>a+b,0), f=["m1","m5","displacement"],tol=1e-8,r={};
for(const [year,a] of Object.entries(raw.years)){
 const U=a.only_immediate.map((x,i)=>x+a.common[i]);
 const cur=a.menus.immediate[2],base=a.menus.delay[2];
 const fit=[];for(let i=1;i<a.n;i++){
 const w=[50/i,50/(a.n-i)], v=c=>c[0]*w[0]+c[1]*w[1];
 if(Math.abs(v(U)-(cur-base))<tol&&Math.abs(v(a.repaired_A)-(base-a.cut))<tol)fit.push([i,a.n-i]);
 }
 if(fit.length!==1)throw Error(year+" class denominators "+fit.length);const cls=fit[0], w=cls.map(n=>50/n),v=c=>c[0]*w[0]+c[1]*w[1];
 const candidates=Object.fromEntries(f.map(k=>{
 const e=[],gap=cur-a.equal_size_pairs[k].oracle,m=a.by_family[k];
 for(let i=0;i<=m[0];i++)for(let j=0;j<=m[1];j++)if(Math.abs(v([i,j])-gap)<tol)e.push([i,j]);
 return [k,e];
 }));
 const sols=[];
 for(const a0 of candidates[f[0]])for(const a1 of candidates[f[1]])for(const a2 of candidates[f[2]]){
 const E=[a0,a1,a2], duo=[[0,1],[0,2],[1,2]];
 const both=duo.map(([i,j])=>U.map((u,c)=>u-a.by_family[f[3-i-j]][c]-E[i][c]-E[j][c]));
 const t=U.map((u,c)=>s(f.map(k=>a.by_family[k][c]))-2*u+s(E.map(x=>x[c])));
 if([...both.flat(),...t].some(x=>x<0))continue;
 for(let c=0;c<2;c++)if(s(E.map(z=>z[c]))+s(both.map(z=>z[c]))+t[c]!==U[c])throw Error("union");
 sols.push({unique:Object.fromEntries(f.map((k,i)=>[k,E[i]])),pair_only:Object.fromEntries(duo.map(([i,j],z)=>[f[i]+"+"+f[j],both[z]])),triple:t});
 }
 if(sols.length!==1)throw Error(year+" overlap "+sols.length);
 r[year]={classes:cls,active:a.active,added_union:U,coverage_points:v(U),unfixable_menu_pct:100-cur,omit_loss_points:Object.fromEntries(f.map(k=>[k,cur-a.equal_size_pairs[k].oracle])),...sols[0]};
}
return r;
}
if(process.argv.length===3)console.log(JSON.stringify(run(JSON.parse(readFileSync(process.argv[2],"utf8"))),null,2));