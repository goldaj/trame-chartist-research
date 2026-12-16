import {readFileSync} from "node:fs";
export function run(menu,router){
const r={};const sum=x=>x.reduce((a,b)=>a+b,0);const round=(x)=>Math.round(x*1e9)/1e9;
for(const k of ["2020","2021"]){
 let a=menu[k],b=router[k],n=a.n,base=a.individual[0], ceiling=a.oracles[2];
 if(b.n!==n||Math.abs(b.scores.twin.ba-base)>1e-8)throw Error(k+" support");
 const c=[0,1].map(i=>sum(a.corrections.map(x=>x[i])));
 const harm=[0,1].map(i=>sum(a.damage.slice(0,2).map(x=>x[i]))-a.damage[2][i]);
 const splits=[];
 for(let i=1;i<n;i++)if(Math.abs(50*(c[0]/i+c[1]/(n-i))-(ceiling-base))<1e-8)splits.push([i,n-i]);
 if(splits.length!==1)throw Error(k+" class identification "+JSON.stringify(splits));
 const cls=splits[0]; const w=c.map((_,i)=>50/cls[i]);const z=b.scores.online; 
 const exact=[];
 for(let i=0;i<=z.repair;i++)for(let j=0;j<=z.harm;j++){
 const rr=[i,z.repair-i],hh=[j,z.harm-j];
 if(rr.some((v,i)=>v>c[i])||hh.some((v,i)=>v>harm[i]))continue;
 const gain=rr.reduce((s,v,i)=>s+(v-hh[i])*w[i],0);
 if(Math.abs(base+gain-z.ba)>1e-8)continue;
 const made=sum(rr.map((v,i)=>v*w[i])), lost=sum(hh.map((v,i)=>v*w[i]));
 exact.push({repair:rr,harm:hh,points_repaired:round(made),points_lost:round(lost),points_missed:round(ceiling-base-made)});
 }
 if(!exact.length)throw Error(k+" router feasible split");
 const potential=c.flatMap((v,i)=>Array(v).fill(w[i])).sort((a,b)=>b-a);
 let at=0,steps=0;while(base+at<60&&steps<potential.length)at+=potential[steps++];
 const budget=z.repair+z.harm;
 r[k]={classes:cls,possible_repairs:c,possible_damage:harm,observed_budget:budget,feasible_router:exact,oracle_same_budget:round(base+sum(potential.slice(0,budget))),minimum_perfect_changes:steps,cut_reached_in_menu:base+at>=60};
}
return r;
}
if(process.argv.length===4)console.log(JSON.stringify(run(...process.argv.slice(2).map(f=>JSON.parse(readFileSync(f,"utf8")))),null,2));