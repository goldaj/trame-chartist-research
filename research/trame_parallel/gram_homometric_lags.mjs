function signature(w) {
  let s=[];
  for(let d=1;d<w.length;d++){
    let k=0;
    for(let i=0;i<w.length-d;i++)if(w[i]===1&&w[i+d]===1)k++;
    s.push(k);
  }
  return s.join(',');
}
function canon(w) {
 const a=w.join(''),b=w.slice().reverse().join('');return a<b?a:b;
}
function audit(){
 let result=[],examples=[],table=[];
 for(let n=4;n<=14;n++){
   let c=new Map();
   for(let p=0;p<2**(n-2);p++){
     const w=('1'+p.toString(2).padStart(n-2,'0')+'1').split('').map(Number);
     if(w.reduce((a,b)=>a+b,0)<4)continue;
     let k=signature(w);if(!c.has(k))c.set(k,new Set());c.get(k).add(canon(w));
   }
   const multi=[...c.entries()].filter(x=>x[1].size>1);
   const list=multi.flatMap(([k,g])=>[...g].map(a=>[a,k,g.size]));
   table.push(...list);result.push({n,ambiguous_signatures:multi.length,classes:list.length});
   if(multi.length&&!examples.length)examples=[...multi[0][1]];
 }
 const known=new Map();for(let [s,k,n] of table)for(let w of [s,s.split('').reverse().join('')])known.set(w,[k,n]);
 let first={};for(let p=0;p<8192;p++){
   const w='1'+p.toString(2).padStart(13,'0');let k=0;
   for(let n=4;n<=14;n++)if(known.has(w.slice(0,n))){k=n;break;}
   first[k]=(first[k]||0)+1;
 }
 return {result,examples,first};
}

console.log(JSON.stringify(audit(),null,2));
