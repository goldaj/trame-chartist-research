const a=[0,1], b=[0,0,1,1,0];
function cuts(w){let u=[0,0],v=[0,0],old=[false,false],prev=0;let hit=null;
for(let i=0;i<w.length;i++){let wrong=[w[i]!==a[i%a.length],w[i]!==b[i%b.length]];
for(let j=0;j<2;j++){u[j]+=Number(wrong[j]);v[j]+=Number(wrong[j]&&!old[j]);}
const h=Math.sign(u[0]-u[1]),r=Math.sign(v[0]-v[1]);
if(i>=4 && prev&&h===-r&&h!==0&&!hit)hit={prefix:i+1,h,r,u:u.slice(),v:v.slice()};
prev=h===r?h:0;old=wrong;
}return hit;}
function audit(){let closes={},witness={},collision=null,small=0;for(let i=0;i<1024;i++){let w=Array.from({length:10},(_,k)=>(i>>k)&1);let x=cuts(w);if(!x)continue;
closes[x.prefix]=(closes[x.prefix]??0)+1;let p=w.slice(0,x.prefix);let key=[x.prefix,...x.u,p.reduce((a,b)=>a+b)].join(':');let seen=witness[key];
if(seen && seen.x.r!==x.r && !collision) collision=[seen,{w,x}];
witness[key]={w,x};
if(JSON.stringify(x)!==JSON.stringify(cuts(p)))throw Error('causal');
for(let j=0;j<x.prefix-1;j++) if(cuts(p.slice(0,j+1)))throw Error('first');
if(Math.abs(x.v[0]-x.v[1])===1)small++;
}return {n:1024,closes,small,collision,template:[a,b]};}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));