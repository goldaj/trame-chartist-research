const OUT=null,UNK='?';
const sum=v=>v.reduce((a,b)=>a+b,0);
function bridge(a,b){
 if(a.includes(UNK)||b.includes(UNK))return null;
 let prior=0,common=0,entrant=0,exit=0,kept=0;
 for(let i=0;i<a.length;i++){
    const [x,y]=[a[i],b[i]];
    if(x===OUT&&y===OUT)continue;
    if(x===OUT)entrant+=y;
    else if(y===OUT)exit+=x;
    else{prior+=x;common+=y-x;kept++;}
 }
 const A=sum(a.filter(x=>x!==OUT)),B=sum(b.filter(x=>x!==OUT));
 if(B-A!==common+entrant-exit)throw Error('identity');
 return {prior,common,entrant,exit,kept,total:B-A,before:A};
}
function parse(s,witness=false){
 const out=[];let pending=0;
 for(let i=1;i<s.length;i++){
   const f=bridge(s[i-1],s[i]);
   const ok=f&&(witness?f.before>0:f.prior>0&&f.kept>0);
   const v=ok?Math.sign(witness?f.total:f.common):0;
   if(v&&pending===v){out.push([i,v]);pending=0;}
   else pending=v;
 }
 return out;
}
function eq(a,b){if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify([a,b]));}
const A=[[100,OUT],[90,20],[80,40]],B=[[100,OUT],[105,5],[110,10]];
eq(parse(A),[]);eq(parse(B),[[2,1]]);eq(parse(A,true),parse(B,true));
eq(parse([[OUT,1],[1,OUT],[2,OUT]]),[]);
eq(parse([[1,1],[UNK,2],[2,3]]),[]);
const alphabet=[OUT,UNK,0,1,2],panels=alphabet.flatMap(x=>alphabet.map(y=>[x,y]));
let prefix=0,verified=0,stable=0,raw=0,different=0;
for(const a of panels)for(const b of panels)for(const c of panels){
 const s=[a,b,c];
 for(let i=1;i<s.length;i++)verified+=Number(bridge(s[i-1],s[i])!==null);
 const x=parse(s),y=parse(s,true);
 stable+=Number(x.length>0);raw+=Number(y.length>0);different+=Number(JSON.stringify(x)!==JSON.stringify(y));
 for(let k=0;k<=s.length;k++){
   eq(parse(s.slice(0,k)),x.filter(f=>f[0]<k));prefix++;
 }
}
console.log(JSON.stringify({streams:25**3,prefix,verified,stable,raw,different}));
