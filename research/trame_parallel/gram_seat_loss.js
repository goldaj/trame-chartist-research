function cmp(a,b){return a-b}
function seats(m,h){let s=m.reduce((a,b)=>a+b);let q=m.map(x=>Math.floor(h*x/s));const p=[0,1,2].sort((a,b)=>((h*m[b])%s)-((h*m[a])%s)||a-b);for(let n=h-q.reduce((a,b)=>a+b),i=0;i<n;++i)q[p[i]]++;return q;}
function divisor(m,h){const q=[0,0,0];for(let i=0;i<h;i++){let b=0;for(let j=1;j<3;j++)if(m[j]*(q[b]+1)>m[b]*(q[j]+1))b=j;q[b]++;}return q;}
function decode(w){let m=[0,0,0];for(let i=0;i<w.length;i++){m[i%3]+=w[i];if(i<4)continue;const a=seats(m,4),b=seats(m,5);const lost=a.findIndex((v,j)=>v>b[j]);if(lost>=0)return [i+1,lost,m.slice()];}return null;}
function audit(){const counts={},mass={},witness={};let no=0,dchecks=0,constant=0;for(let n=0;n<65536;n++){const w=Array.from({length:8},(_,j)=>1+((n>>(2*j))&3));let m=[0,0,0];for(let i=0;i<8;i++){m[i%3]+=w[i];if(i>=4){const a=divisor(m,4),b=divisor(m,5);if(a.some((v,j)=>v>b[j]))throw Error('divisor lost');dchecks++;}}
const t=decode(w);if(JSON.stringify(t?.slice(0,2))!==JSON.stringify(decode(w.map(x=>3*x))?.slice(0,2)))throw Error('scale');if(w.every(x=>x===w[0])){if(t)throw Error('constant');constant++;}
if(t){counts[t[0]]=(counts[t[0]]??0)+1;mass[t[1]]=(mass[t[1]]??0)+1;}else no++;
const k=w.slice().sort(cmp).join('');witness[k]??={};const sk=t?.[0]??0;witness[k][sk]??=w;
}const collision=Object.values(witness).find(x=>x[0]&&Object.keys(x).length>1);return {total:65536,counts,mass,no,dchecks,constant,collision,collision_result:Object.values(collision).map(decode)};}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));