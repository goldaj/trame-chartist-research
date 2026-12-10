function greedy(w,rev){let s=0,n=0,d=[];for(let i=0;i<w.length;i++){s+=rev?w[w.length-1-i]:w[i];n++;if(Math.abs(s)===2){d.push(n);s=0;n=0;}}
if(n)d.push(n);if(rev)d.reverse();return {d,n};}
function uniq(a){return [...new Set(a)].sort((a,b)=>a-b);}
function del(a){return a.slice(1).map((x,i)=>x-a[i]);}
function lattice(w){let s=0,groups=[[0,0,0]];for(let j=1;j<=w.length;j++){s+=w[j-1];if(s%2)continue;const g=groups.at(-1);if(g[0]===s)g[2]=j;else groups.push([s,j,j]);}
const n=w.length;if(s%2)throw Error("odd");return {l:del(uniq([0,...groups.map(g=>g[1]),n])),r:del(uniq([0,...groups.map(g=>g[2]),n])),a:n-groups.at(-1)[1],b:groups[0][2],ng:groups.length};}
function audit(){let n=0,e=0,both=0,strict=0,atLeastThree=0;for(let l=1;l<=11;l++)for(let i=0;i<3**l;i++){
const w=[...i.toString(3).padStart(l,"0")].map(x=>Number(x)-1),a=greedy(w,false),b=greedy(w,true);n++;
if(w.reduce((s,x)=>s+x,0)%2){if(a.n===0||b.n===0)throw Error("odd remainder");continue;}
const x=lattice(w);e++;if(String(a.d)!==String(x.l)||String(b.d)!==String(x.r)||a.n!==x.a||b.n!==x.b)throw Error(w);
if(!a.n&&!b.n){both++;if(a.d.length>1&&String(a.d.slice().sort())===String(b.d.slice().sort())&&String(a.d)!==String(b.d)){strict++;atLeastThree+=a.d.length>=3;}}
}return {n,e,both,strict,atLeastThree};}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
