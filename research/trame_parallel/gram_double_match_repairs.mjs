function masks(){
 const out=[];function go(i,used,m){if(i===4){out.push(m);return;}for(let j=0;j<4;j++)if(!(used>>j&1))go(i+1,used|(1<<j),m|(1<<(i*4+j)));}go(0,0,0);return out;
}
const ms=masks(),ds=[...new Set(ms.flatMap(x=>ms.filter(y=>!(x&y)).map(y=>x|y)))];
const contains=(g,s)=>s.some(m=>(g&m)===m);
const size=g=>g.toString(2).split('1').length-1;
function audit(){
 let masks=0,routes={},edges={},forced={},example={};
 for(let g=0;g<2**16;g++){
   const f=ms.filter(m=>(g&m)===m);if(!f.length||contains(g,ds))continue;
   let r=[];for(let j=0;j<16;j++)if(!(g>>j&1)&&contains(g|(1<<j),ds))r.push(j);
   if(r.length<2)continue;
   const k=f.reduce((a,b)=>a&b),s=size(g);
   masks++;routes[r.length]=(routes[r.length]||0)+1;edges[s]=(edges[s]||0)+1;forced[size(k)]=(forced[size(k)]||0)+1;
   example[s]??={g,n:f.length,r,k};
 }
 return {masks,routes,edges,forced,example};
}

console.log(JSON.stringify(audit(),null,2));
