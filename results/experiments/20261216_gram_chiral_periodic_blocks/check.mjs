const assert=x=>{if(!x)throw Error("assertion failed")};
const rot=(s,i)=>s.slice(i)+s.slice(0,i);
const rev=s=>[...s].reverse().join("");
function canonical(s){let k=s;for(let i=1;i<s.length;i++){const q=rot(s,i);if(q<k)k=q;}return k;}
function symbol(s){const a=canonical(s),b=canonical(rev(s));return {p:a,k:a<b?a:b,sgn:a===b?0:a<b?1:-1};}
function stream(s,L){
 const out=[];for(let i=L;i<=s.length;i+=L)out.push([i,symbol(s.slice(i-L,i))]);return out;
}
function run(){
 let results={};const L=6;let prefix=0,phase=0;
 for(let n=4;n<=8;n++){
 const p=new Set(),k=new Set(),bag=new Set();let oriented=0;
 for(let m=0;m<3**n;m++){
 const s=m.toString(3).padStart(n,"0");let x=symbol(s),y=symbol(rev(s));
 assert(x.sgn===-y.sgn&&x.k===y.k);if(x.sgn)oriented++;
 p.add(x.p);k.add(x.k);bag.add([...s].sort().join(""));
 for(let i=0;i<n;i++){phase++;assert(JSON.stringify(x)===JSON.stringify(symbol(rot(s,i))));}
 let have=stream(s,L);
 for(let i=0;i<=n;i++){prefix++;assert(JSON.stringify(stream(s.slice(0,i),L))===JSON.stringify(have.filter(([e])=>e<=i)));}
 }
 results[n]={paths:3**n,bags:bag.size,necklaces:p.size,bracelets:k.size,chiral_paths:oriented,mirror_pairs:p.size-k.size};
 }
 const a="011202",b=rev(a);assert(symbol(a).sgn!==0&&symbol(a).sgn===-symbol(b).sgn);
 return {results,phase,prefix,fixture:{a,b,sa:symbol(a),sb:symbol(b)}};
}
console.log(JSON.stringify(run(),null,2));
