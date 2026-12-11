const a=[0,1], b=[0,0,1,1,0];
function costs(w){let u=[0,0],v=[0,0],old=[false,false],prev=0,age=4,hit=null;
for(let i=0;i<w.length;i++){let wrong=[w[i]!==a[i%a.length],w[i]!==b[i%b.length]];
for(let j=0;j<2;j++){u[j]+=Number(wrong[j]);v[j]+=Number(wrong[j]&&!old[j]);}
const h=Math.sign(u[0]-u[1]),r=Math.sign(v[0]-v[1]);
if(i>=4 && prev&&age<=2&&h===-r&&h!==0&&!hit)hit={prefix:i+1,h,r,u:u.slice(),v:v.slice(),age};
if(h&&h===r){prev=h;age=0;}else if(h&&r){prev=0;age=4;}else age++;
old=wrong;
}return {u,v,hit};}
function audit(){let closes={},neutral={},witness={},collision=null;
for(let n=5;n<=10;n++)for(let i=0;i<(1<<n);i++){
const w=Array.from({length:n},(_,k)=>(i>>k)&1), {u,v,hit:x}=costs(w);
if(x&&x.prefix===n){closes[n]=(closes[n]??0)+1;neutral[x.age]=(neutral[x.age]??0)+1;if(JSON.stringify(x)!==JSON.stringify(costs(w.concat([0,1])).hit))throw Error('causal');}
const key=[n,...u,w.reduce((a,b)=>a+b)].join(':');const closed=x?.prefix===n;
witness[key]??={};witness[key][closed]??={w,u,v,x};if(witness[key].true&&witness[key].false&&!collision)collision=witness[key];
}
return {total_at_length10:1024,closes,neutral,collision,template:[a,b]};
}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));