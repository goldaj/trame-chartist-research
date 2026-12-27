function run(){
const A=(x,m)=>{if(!x)throw Error(m)};const fact=n=>n<2?1:n*fact(n-1);
const groups=[];let enumerated=0,projections=0,counts3;
for(let n=1;n<=6;n++){let M=4**n,map=new Map();
for(let id=0;id<M;id++){let t=id,q=[0,0,0,0];for(let j=0;j<n;j++){q[t%4]++;t=Math.floor(t/4)}let k=q.join(","),v=map.get(k)||{q,m:0,x:[0,0],num:[0,0]};v.m++;for(let c=0;c<2;c++){let a=id%7*(c+1);v.x[c]+=a;v.num[c]+=a*M+20}map.set(k,v);enumerated++}
let K=(n+3)*(n+2)*(n+1)/6;A(map.size===K&&[...map.values()].reduce((s,q)=>s+q.m,0)===M,"sum");
let min=M,max=0;for(let v of map.values()){A(v.m===fact(n)/v.q.reduce((a,b)=>a*fact(b),1),"multinomial");min=Math.min(min,v.m);max=Math.max(max,v.m);
for(let c=0;c<2;c++){A(v.num[c]===v.x[c]*M+20*v.m,"projection");projections++}}
groups.push({n,M,K,min,max});if(n===3)counts3=[...map.values()].sort((a,b)=>a.q.join(",").localeCompare(b.q.join(",")))}
let totals=[],first=null,total=0,different=0;
function sign(x0,x1,N0,N1,num,den){let a=(x1*den+num)*(N0+20)-(x0*den+num)*(N1+20);return Math.sign(a)}
for(let N0 of [8,16,32])for(let N1 of [8,16,32]){let pairs=0,delta=0,zeroBoth=0;for(let q of counts3)for(let x0=0;x0<=N0;x0++)for(let x1=0;x1<=N1;x1++){let a=sign(x0,x1,N0,N1,20*q.m,64),b=sign(x0,x1,N0,N1,20,20);
A(sign(x1,x0,N1,N0,20*q.m,64)===-a&&sign(x1,x0,N1,N0,20,20)===-b,"antisymmetry");pairs++;if(a===0&&b===0)zeroBoth++;
if((a>0)!==(b>0)){delta++;A(N0!==N1,"same-size impossible");if(!first)first={q:q.q,m:q.m,N0,N1,x0,x1,projected:a,flat:b}}}
totals.push({N0,N1,pairs,different:delta,zeroBoth});total+=pairs;different+=delta}
A(different>0,"test should distinguish");return {fixtures:"PASS",enumerated,projections,groups,total,different,first,totals}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
