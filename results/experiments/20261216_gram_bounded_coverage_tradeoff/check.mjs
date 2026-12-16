function online(s,L,wide) {
let latest=[-1,-1,-1], from=0, out=[];
for(let i=0;i<s.length;i++){
latest[+s[i]]=i;let start=Math.min(...latest);
if(start>=from && i-start+1<=L){out.push([wide?Math.max(from,i-L+1):start,i]);from=i+1;}
}
return out;
}
function best(s,L) {
const f=Array.from({length:s.length+1},()=>[]);
const c=x=>x.reduce((z,[a,b])=>z+b-a+1,0);
for(let i=1;i<=s.length;i++){
f[i]=f[i-1];
for(let j=Math.max(0,i-L);j<i;j++){
if(new Set(s.slice(j,i)).size!==3)continue;
const u=[...f[j],[j,i-1]];
if(u.length>f[i].length||(u.length===f[i].length&&c(u)>c(f[i])))f[i]=u;
}
}
return f[s.length];
}
function run(){
const assert=x=>{if(!x)throw Error("assertion failed")}, c=x=>x.reduce((z,[a,b])=>z+b-a+1,0);
let r={paths:0,prefix_checks:0,total:[0,0,0],strictly_better_than_min:0,offline_better_than_both:0,max_offline_gap:0,fixture:null};
for(let n=0;n<=8;n++)for(let v=0;v<3**n;v++){
const s=n?v.toString(3).padStart(n,"0"):"",a=online(s,4,false),b=online(s,4,true),o=best(s,4);
assert(a.length===b.length&&b.length===o.length);
assert(a.every(([,end],i)=>end===b[i][1]));r.paths++;
for(let k=0;k<=n;k++){r.prefix_checks++;assert(JSON.stringify(b.filter(([,end])=>end<k))===JSON.stringify(online(s.slice(0,k),4,true)));}
let A=c(a), B=c(b), C=c(o);assert(A<=B&&B<=C);r.total[0]+=A;r.total[1]+=B;r.total[2]+=C;
r.strictly_better_than_min+=B>A;r.offline_better_than_both+=C>B;r.max_offline_gap=Math.max(r.max_offline_gap,C-B);
if(C>B&&!r.fixture)r.fixture={s,short:a,long:b,offline:o};
}
assert(r.fixture);return r;
}
console.log(JSON.stringify(run(),null,2));
