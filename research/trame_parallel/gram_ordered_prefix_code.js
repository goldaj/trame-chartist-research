function depths(n){if(n===1)return [[0]];let out=[];for(let i=1;i<n;i++)for(let a of depths(i))for(let b of depths(n-i))out.push([...a,...b].map(x=>x+1));return out;}
const paths=depths(4);
function cost(h){const s=h.slice().sort((a,b)=>b-a),n=h.reduce((a,b)=>a+b,0);const free=Math.min(2*n,s[0]+2*s[1]+3*(s[2]+s[3]));const ordered=Math.min(...paths.map(p=>p.reduce((a,x,i)=>a+x*h[i],0)));return [ordered,free];}
function cuts(w){let h=[0,0,0,0],ever=false,cut=0,any=0,change=0;for(let j=1;j<=w.length;j++){h[+w[j-1]]++;if(!h.every(x=>x>0))continue;const [a,b]=cost(h);if(a<b)throw Error("cost");if(a===b)ever=true;if(a>b){if(!any)any=j;if(ever&&!change)change=j;if(ever&&!cut&&2*Math.max(...h)<=j)cut=j;}}
return [cut,change,any];}
function audit(){let n=0,s=0,q=0,a=0,witness=null;const m=new Map();for(let l=4;l<=8;l++)for(let i=0;i<4**l;i++){const w=i.toString(4).padStart(l,"0"),f=cuts(w);n++;s+=Boolean(f[0]);q+=Boolean(f[1]);a+=Boolean(f[2]);if(String(f)!==String(cuts(w.replace(/[0-3]/g,x=>3-x))))throw Error("reflect");for(let j=4;j<=l;j++)if(String(cuts(w.slice(0,j)))!==String(f.map(k=>k<=j?k:0)))throw Error("prefix");
const h=[0,1,2,3].map(x=>w.split(x).length-1);const key=[l,w[0],w.at(-1),h.slice().sort((a,b)=>b-a),cost(h)[1]].join(":");let p=m.get(key);if(!witness&&p&&p.f[0]!==f[0])witness={A:p,B:{w,f},key};if(!p)m.set(key,{w,f});}return {n,s,q,a,witness,paths};}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
