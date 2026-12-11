
function inspect(){
 const arcs=[];
 for(let L=4;L<=5;L++)for(let i=0;i<8;i++){let m=0;for(let j=0;j<L;j++)m|=1<<((i+j)%8);arcs.push(m);}
 let families=0,pairs=0,common=0,empty=0;const by={},minimal={},witness={},quartets=[];
 for(let set=1;set<1<<16;set++){
  const family=arcs.filter((m,j)=>set&(1<<j));families++;
  if(!family.every((m,j)=>family.slice(0,j).every(q=>q&m)))continue;
  pairs++;
  if(family.reduce((a,b)=>a&b,255)){common++;continue;}
  empty++;
  let k=family.length;
  for(let subset=1;subset<1<<family.length;subset++){
    let n=0,v=255;
    for(let i=0;i<family.length;i++)if(subset&(1<<i)){n++;v&=family[i];}
    if(!v&&n<k)k=n;
  }
  by[k]=(by[k]??0)+1;
  if(k===4)quartets.push(arcs.map((a,i)=>family.includes(a)?[i%8,i<8?4:5]:null).filter(Boolean));if(k===family.length){minimal[k]=(minimal[k]??0)+1;witness[k]??=family;}
 }
 return {families,pairs,common,empty,by,minimal,witness,quartets};
}
const r=inspect();if(r.families!==65535||r.empty!==17667||r.by[3]!==17661||r.by[4]!==6||r.quartets.some(q=>q.some(x=>x[1]!==5||!q.some(y=>y[0]===(x[0]+4)%8))))throw Error('partition');if(typeof console!=='undefined')console.log(JSON.stringify(r));