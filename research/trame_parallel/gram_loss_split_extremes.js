function l1(s){let a=[...s].map(Number).sort((a,b)=>a-b);return a.reduce((q,x)=>q+Math.abs(x-a[a.length>>1]),0);}
function inspect(w){let p=[],q=[],m=1e9,k=1e9,dist=[];
const n=w.length,has=w.includes("0")&&w.includes("2"),a=w.lastIndexOf("0"),b=w.indexOf("2"),c=w.lastIndexOf("2"),d=w.indexOf("0");
for(let j=3;j<=n-3;j++){let l=w.slice(0,j),r=w.slice(j),x=l1(l)+l1(r),diam=s=>Math.max(...s)-Math.min(...s),y=Math.max(diam(l),diam(r));
if(x<m)m=x,p=[];if(x===m)p.push(j);if(y<k)k=y,q=[];if(y===k)q.push(j);if(has&&((a<j&&j<=b)||(c<j&&j<=d)))dist.push(j);}
if(k===1&&has&&String(dist)!==String(q))throw Error("separation");
const disagree=!p.some(x=>q.includes(x)),simpler=has&&k===1&&!p.some(x=>dist.includes(x));
if(disagree!==simpler)throw Error(w);return {k,disagree,has,dist,p,q};}
function audit(){let n=0,s=0,level=[0,0,0],sep=0,ex=null;for(let l=8;l<=10;l++)for(let i=0;i<3**l;i++){let w=i.toString(3).padStart(l,"0"),x=inspect(w);n++;level[x.k]++;sep+=x.has&&x.k===1;s+=x.disagree;if(x.disagree&&!ex)ex={w,...x};}return {n,s,level,sep,ex};}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
