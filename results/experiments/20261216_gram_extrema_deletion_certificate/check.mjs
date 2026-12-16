const assert=x=>{if(!x)throw Error("assertion failed")};
function pressure(a,tol=0){
 let lo=a[0],hi=a[0],up=0,down=0;
 for(const x of a){lo=Math.min(lo,x);hi=Math.max(hi,x);up=Math.max(up,x-lo);down=Math.max(down,hi-x);}
 return up-down>tol?1:down-up>tol?-1:0;
}
const del=(a,i)=>a.filter((_,j)=>j!==i);
function picks(a){
 const m=Math.min(...a),M=Math.max(...a);
 return [...new Set([a.indexOf(m),a.lastIndexOf(m),a.indexOf(M),a.lastIndexOf(M)])].filter(i=>i>0&&i<a.length-1);
}
function run(){
 let paths=0,checks=0,short=0,fragile=0,discard=0;
 for(let n=3;n<=8;n++)for(let v=0;v<4**n;v++){
 const a=v.toString(4).padStart(n,"0").split("").map(Number), side=pressure(a),idx=picks(a),b=[];
 for(let i=1;i<n-1;i++){
 checks++;const s=pressure(del(a,i));b.push(s);if(!idx.includes(i))assert(s===side);
 }
 paths++;short+=idx.length;fragile+=b.some(s=>s!==side);
 if(!idx.length)discard++;
 assert(b.some(s=>s!==side)===idx.some(i=>pressure(del(a,i))!==side));
 }
 const a=[0,1,1e-13,.5];
 assert(!picks(a).includes(2)&&pressure(a,1e-12)===0&&pressure(del(a,2),1e-12)===1);
 return {paths,checks,short,avoided:checks-short,fragile,none_to_test:discard,near_equal_fixture:{a,tolerance:1e-12,omit:2,before:pressure(a,1e-12),after:pressure(del(a,2),1e-12)}};
}
console.log(JSON.stringify(run(),null,2));
