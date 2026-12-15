// Node.js, sans dépendance
const run=()=>{
function permutations(xs){return xs.length===0?[[]]:xs.flatMap((v,i)=>permutations(xs.filter((_,j)=>i!==j)).map(p=>[v,...p]));}
function words(alphabet,n){return n===0?[[]]:words(alphabet,n-1).flatMap(w=>alphabet.map(a=>[...w,a]));}
function group(w,mask){let g=[[w[0]]];for(let i=1;i<w.length;i++){if(mask&(1<<(i-1)))g.push([]);g.at(-1).push(w[i]);}return g;}
function bits(g){
 let m=0,a=g[0],b=g.at(-1);
 for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)if(a!==b||i!==j)m|=1<<(1+Math.sign(b[j]-a[i]));
 return m;
}
function exact(g){const w=g.reduce((ls,arr)=>ls.flatMap(p=>permutations(arr).map(s=>p.concat(s))),[[]]);return w.reduce((r,x)=>r|(1<<(1+Math.sign(x.at(-1)-x[0]))),0);}
function interval(g){const a=g[0],b=g.at(-1),lo=Math.min(...b)-Math.max(...a),hi=Math.max(...b)-Math.min(...a);return (lo<0?1:0)|(lo<=0&&hi>=0?2:0)|(hi>0?4:0);}
const out={};
for(let n=2;n<=5;n++){const m=out[n]={fixtures:0,certified:0,exact_mismatch:0,naive_false_certification:0,interval_certified:0,interval_extra_zero:0,one_group:0};for(const w of words([0,2,5],n)){for(let i=0;i<1<<(n-1);i++){const g=group(w,i),E=exact(g),B=bits(g),I=interval(g);
if(B!==bits(g.map(a=>a.slice().reverse()))|| (E&I)!==E)throw Error("invariance or containment");
m.fixtures++;m.certified+=Number((B&(B-1))===0);m.exact_mismatch+=Number(B!==E);m.naive_false_certification+=Number((E&(E-1))!==0);m.interval_certified+=Number((I&(I-1))===0);m.interval_extra_zero+=Number((I&2)!==0&&(E&2)===0);m.one_group+=Number(g.length===1);}}if(m.exact_mismatch)throw Error("oracle mismatch");}
return out;
};
console.log(JSON.stringify(run(),null,2));
