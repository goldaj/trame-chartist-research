const vals=[-1,0,1];
function vote(...v){return v.filter(x=>x===1).length>=2?1:v.filter(x=>x===-1).length>=2?-1:0;}
const eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
const sup=(a,b,c,d)=>[...new Set([vote(a,c,d),vote(b,c,d)])].sort();
const res={packs:0,ambiguous_source:0,ambiguous_quorum:0,necessarily_silent:0,directional_certified:0,unsafe_naive:0,abstention_misses_certificate:0,neither_positive_nor_negative:0};
for(const a of vals)for(const b of vals)for(const c of vals)for(const d of vals){
 const possible=sup(a,b,c,d);
 if(!eq(possible,sup(b,a,c,d))||!eq(possible,sup(a,b,d,c)))throw Error("permutation");
 if(a===b&&!eq(possible,[vote(a,c,d)]))throw Error("duplicate");
 const silent=vote(a===b?a:0,c,d);
 res.packs++;
 res.ambiguous_source+=+(a!==b);
 res.ambiguous_quorum+=+(possible.length>1);
 res.necessarily_silent+=+(possible.length===1&&possible[0]===0);
 res.directional_certified+=+(possible.length===1&&possible[0]!==0);
 res.unsafe_naive+=+(vote(a,c,d)!==vote(b,c,d));
 res.abstention_misses_certificate+=+(silent===0&&possible.length===1&&possible[0]!==0);
 res.neither_positive_nor_negative+=+(a!==b&&possible.length===1&&possible[0]===0);
 if(silent!==0&&(possible.length!==1||possible[0]!==silent))throw Error("abstention unsafe");
}
console.log(JSON.stringify(res,null,2));
