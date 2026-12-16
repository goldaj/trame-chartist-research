export function online(stream,limit) {
let latest=[-1,-1,-1], from=0, out=[];
for(let i=0;i<stream.length;i++){
latest[+stream[i]]=i;
let start=Math.min(...latest);
if(start>=from && i-start+1<=limit){out.push([start,i]);from=i+1;}
}
return out;
}
export function optimum(s,L) {
const f=Array(s.length+1).fill(0);
for(let i=1;i<=s.length;i++){
f[i]=f[i-1];
for(let j=Math.max(0,i-L);j<i;j++)
if(new Set(s.slice(j,i)).size===3)f[i]=Math.max(f[i],1+f[j]);
}
return f[s.length];
}
export function run(){
const assert=(a)=>{if(!a)throw Error("assertion failed")};
const result={lengths:[0,8],limits:{}};
assert(online("000122",4).length===1 && online("002201",4).length===1);
assert(JSON.stringify(online("000122",4))!==JSON.stringify(online("002201",4)));
for(let L=2;L<=5;L++){
let paths=0,tokens=0,checks=0,positions=0,fixed=0,better=0;
for(let n=0;n<=8;n++)for(let v=0;v<3**n;v++){
const s=n?v.toString(3).padStart(n,"0"):"";const g=online(s,L);paths++;tokens+=g.length;
assert(g.length===optimum(s,L));
let prev=-1;
for(const [a,b] of g){assert(a>prev&&b-a+1<=L&&new Set(s.slice(a,b+1)).size===3);assert(new Set(s.slice(a+1,b+1)).size<3);prev=b;positions+=b-a+1;}
for(let k=0;k<=n;k++){checks++;assert(JSON.stringify(online(s.slice(0,k),L))===JSON.stringify(g.filter(([a,b])=>b<k)));}
if(L===4){let z=0;for(let i=0;i+4<=n;i+=4)z+=new Set(s.slice(i,i+4)).size===3;fixed+=z;better+=g.length>z;}
}
result.limits[L]={paths,tokens,positions,prefix_checks:checks,fixed_four_tokens:L===4?fixed:null,paths_better_than_fixed:L===4?better:null};
}
return result;
}

console.log(JSON.stringify(run(),null,2));
