function calc(w,p){const first=+w[0],last=+w.at(-1),n=w.length,h=[0,0,0],flux=[0,0,0];for(let j=0;j<n;j++){let v=+w[j];h[v]++;if(!j)continue;let u=+w[j-1];if((u+1)%3===v)flux[u]+=(j+1)**p;if((v+1)%3===u)flux[v]-=(j+1)**p;}
const div=p===1?h.map((x,j)=>x+(first===j)-(n+1)*(last===j)):[0,1,2].map(j=>{let s=4*(first===j)-n*n*(last===j);for(let pos=2;pos<n;pos++)s+=(2*pos+1)*(+w[pos-1]===j);return s;});
const rec=[flux[0],flux[0]+div[1],flux[0]+div[1]+div[2]];
if(n>=2&&String(rec)!==String(flux))throw Error(w);return {h,first,last,e:flux[0],f:flux};}
function audit(){let n=0,witness=null;const m=new Map();for(let l=2;l<=10;l++)for(let i=0;i<3**l;i++){const w=i.toString(3).padStart(l,"0"),a=calc(w,1),b=calc(w,2);n++;const key=[a.h,a.first,a.last,a.e,b.e].join(":");let p=m.get(key);if(!witness&&p&&String(p.b.f)!==String(b.f))witness={A:p,B:{w,a,b},key};if(!p)m.set(key,{w,a,b});}return {n,witness};}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
