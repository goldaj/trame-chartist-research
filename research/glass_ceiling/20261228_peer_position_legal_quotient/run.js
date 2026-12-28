function run(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 // ordered positive ratios with three values on each side of the sign boundary.
 const r=[2,3,4,5,6,8], n=4, signs=v=>v.map(x=>+(x>4));
 function fields(v){const u=signs(v),S=u.reduce((a,b)=>a+b,0);return v.map((x,i)=>{const a=v.filter((_,j)=>j!==i);return [u[i],S-u[i],x<Math.min(...a)?0:x>Math.max(...a)?2:1]})}
 function legal(s,k,p){if(!s){if(k===0)return true;if(k===3)return p===0;return p!==2}if(k===3)return true;if(k===0)return p===2;return p!==0}
 function perm(a){return a.length===0?[[]]:a.flatMap((v,i)=>perm(a.filter((_,j)=>j!==i)).map(w=>[v,...w]))}
 const seen=new Set(),global=new Map(),perms=perm([0,1,2,3]),box=new Map();let fixtures=0,eq=0,perm_checks=0,unique_min=0,unique_max=0;
 for(const a of r)for(const b of r)for(const c of r)for(const d of r){const v=[a,b,c,d],f=fields(v),s=signs(v),p=f.map(x=>x[2]),key=s.join("")+"|"+p.join("");
  const lows=p.filter(x=>x===0).length,highs=p.filter(x=>x===2).length;
  assert(lows<=1&&highs<=1,"unique extrema");assert(lows===+(v.filter(x=>x===Math.min(...v)).length===1)&&highs===+(v.filter(x=>x===Math.max(...v)).length===1),"iff unique");
  if(lows)unique_min++;if(highs)unique_max++;
  for(const z of f){assert(legal(...z),"legal cell");seen.add(z.join(","));eq++}
  for(const q of perms){const ff=fields(q.map(i=>v[i]));assert(JSON.stringify(ff)===JSON.stringify(q.map(i=>f[i])),"permutation covariance");perm_checks++}
  if(!global.has(s.join("")))global.set(s.join(""),new Set());global.get(s.join("")).add(p.join(""));
  box.set(key,true);fixtures++;
 }
 const expected=[];for(let s=0;s<2;s++)for(let k=0;k<4;k++)for(let p=0;p<3;p++)if(legal(s,k,p))expected.push([s,k,p].join(","));
 assert(expected.every(x=>seen.has(x))&&seen.size===expected.length,"complete legal target alphabet");
 // Any ordered four numbers can be compressed into <=4 distinct levels, preserving weak ordering and sign classes.
 // More than three distinct levels on a single side can be reduced to min, max and all interior ties
 // since position only cares whether extrema are unique, not internal rankings.
 let by_breadth={};for(const [k,v] of global){let b=k.split("").reduce((a,c)=>a+ +c,0);(by_breadth[b]??=[]).push(v.size)}
 return {fixtures,target_state_checks:eq,permutation_checks:perm_checks,nominal_target:24,legal_target:seen.size,legal_cells:expected,nominal_joint_with_dispersion:48,legal_joint_upper:2*seen.size,unique_min,unique_max,global_sign_position_words:box.size,by_breadth:Object.fromEntries(Object.entries(by_breadth).map(([k,a])=>[k,{sign_words:a.length,position_counts:[...new Set(a)]}]))};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));