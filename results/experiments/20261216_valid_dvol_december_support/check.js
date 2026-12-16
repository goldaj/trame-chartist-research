const H=3600000, day=24*H,epoch=s=>Date.parse(s), iso=t=>new Date(t).toISOString();
const lo=epoch('2021-12-15T00:00:00Z'),hi=epoch('2021-12-22T00:00:00Z'),end=epoch('2022-01-01T00:00:00Z');
const rows=new Set(Array.from({length:1+(hi-lo)/H},(_,i)=>lo+i*H));
const arms={'h24':[25,73],'h48':[49,97],'paired':[25,97]};
const counts={};
for(const [k,[a,b]] of Object.entries(arms))for(const [name,q] of [['H1',H],['J1',day]]){
 const picked=[];for(let t=epoch('2021-12-01T00:00:00Z');t+q<end;t+=q){
  let ok=true;for(let j=a;j<=b;j++)if(!rows.has(t-j*H))ok=false;
  if(ok)picked.push(t);
 }
 const blocks={};for(const t of picked){const group=Math.floor((new Date(t).getUTCDate()-1)/7)+1;blocks[group]=(blocks[group]??0)+1;}
 counts[k+'-'+name]={n:picked.length,first:iso(picked[0]),last:iso(picked.at(-1)),last_target:iso(picked.at(-1)+q),calendar_blocks:blocks};
}
console.log(JSON.stringify({n_source:rows.size,counts},null,2));
