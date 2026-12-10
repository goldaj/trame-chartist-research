const det=q=>q[0]*q[3]-q[1]*q[2];
function stats(a,b){return [det(a),det(b),det(a.map((x,i)=>x+b[i]))];}
function cuts(w){let h=[0,0,0,0,0,0,0,0],v=0,u=0;for(let j=1;j<=w.length;j++){h[+w[j-1]]++;const [a,b,p]=stats(h.slice(0,4),h.slice(4));const sig=Math.sign(p),rev=sig&&Math.sign(a)===-sig&&Math.sign(b)===-sig;if(!u&&rev)u=j;if(!v&&rev&&h.every(x=>x>0))v=j;}return [v,u];}
function audit(){let n=0,strict=0,min=null,example=null;function visit(h,left){if(h.length===8){if(left)return;n++;const [a,b,p]=stats(h.slice(0,4),h.slice(4));if(!(p&&Math.sign(a)===-Math.sign(p)&&Math.sign(b)===-Math.sign(p)))return;strict++;const size=h.reduce((a,b)=>a+b,0);if(min===null||size<min){min=size;example={h,d:[a,b,p]};}return;}for(let k=1;k<=left-(7-h.length);k++)visit([...h,k],left-k);}
for(let i=8;i<=22;i++)visit([],i);if(!example)throw Error("no closure");
const seq=example.h.map((x,i)=>String(i).repeat(x)).join("");const rng=()=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state;};let state=1067,variants={},witness=null;for(let i=0;i<2000;i++){
const s=[...seq];for(let j=s.length-1;j>0;j--){let k=rng()%(j+1);[s[j],s[k]]=[s[k],s[j]];}const w=s.join(""),f=cuts(w);variants[f[0]]=(variants[f[0]]||0)+1;
if(String(cuts(w.replace(/[0-7]/g,x=>String(+x^1))))!==String(f)||String(cuts(w.replace(/[0-7]/g,x=>String(+x^4))))!==String(f))throw Error("symmetry");
for(let j=1;j<=w.length;j++)if(String(cuts(w.slice(0,j)))!==String(f.map(k=>k<=j?k:0)))throw Error("prefix");
}
return {n,strict,min,example,variants};}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
