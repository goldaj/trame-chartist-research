function part(w,rev){let s=0,n=0,done=[];for(let i=0;i<w.length;i++){s+=(rev?w[w.length-1-i]:w[i])==="1"?1:-1;n++;if(Math.abs(s)===2){done.push(n);s=0;n=0;}}
if(n)done.push(n);if(rev)done.reverse();return done;}
function eql(a,b){return a.toString()===b.toString();}
function one(w){const l=part(w,false),r=part(w,true);return [l.length>1&&eql([...l].sort((a,b)=>a-b),[...r].sort((a,b)=>a-b)),!eql(l,r)];}
function cuts(w){let k=0,j=0;for(let i=4;i<=w.length;i++){const [same,dis]=one(w.slice(0,i));if(same&&!k)k=i;if(same&&dis&&!j)j=i;}return [k,j];}
function audit(){let n=0,closures=0,all=0,example=null;const m=new Map();for(let l=4;l<=14;l++)for(let i=0;i<2**l;i++){const w=i.toString(2).padStart(l,"0"),g=cuts(w);n++;if(one(w).toString()!==one([...w].reverse().join("")).toString())throw Error("endpoint");
for(let j=4;j<=l;j++)if(!eql(cuts(w.slice(0,j)),g.map(x=>x<=j?x:0)))throw Error("prefix");
all+=Boolean(g[0]);closures+=Boolean(g[1]);const key=[l,w[0],w.at(-1),w.split("1").length-1,g[0],part(w,false).slice().sort((a,b)=>a-b).join("-")].join(":");let p=m.get(key);if(!example&&p&&p.g[1]!==g[1])example={a:p,b:{w,g},key};if(!p)m.set(key,{w,g});}return {n,all,closures,example};}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
