function loss(s){const a=[...s].map(Number).sort((a,b)=>a-b);let med=a[a.length>>1];return [a.reduce((z,x)=>z+Math.abs(x-med),0),a.at(-1)-a[0]];}
function cuts(w){let d=0,u=0;for(let n=8;n<=w.length;n++){let p=[],q=[],m=1e9,k=1e9;for(let j=3;j<=n-3;j++){
const a=loss(w.slice(0,j)),b=loss(w.slice(j,n)),x=a[0]+b[0],y=Math.max(a[1],b[1]);
if(x<m)m=x,p=[];if(x===m)p.push(j);if(y<k)k=y,q=[];if(y===k)q.push(j);}
if(!d&&!p.some(x=>q.includes(x)))d=n;
if(!u&&p.length===1&&q.length===1&&p[0]!==q[0])u=n;}return [d,u];}
function audit(){let n=0,s=0,u=0,example=null;const m=new Map();for(let l=8;l<=10;l++)for(let i=0;i<3**l;i++){
let w=i.toString(3).padStart(l,"0"),f=cuts(w);n++;s+=Boolean(f[0]);u+=Boolean(f[1]);if(String(cuts(w.replace(/[012]/g,x=>2-x)))!==String(f))throw Error("reflect");
for(let j=8;j<=l;j++)if(String(cuts(w.slice(0,j)))!==String(f.map(k=>k<=j?k:0)))throw Error("prefix");
let key=[l,w[0],w.at(-1),...[0,1,2].map(x=>w.split(x).length-1)].join(":");let p=m.get(key);if(!example&&p&&p.f[0]!==f[0])example={A:p,B:{w,f},key};if(!p)m.set(key,{w,f});}return {n,s,u,example};}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
