function parse(q,vector) {
 const out=[];let a=[0,0],seen=[false,false];
 for(let i=0;i<q.length;i++){
    const z=q[i],k=z>>1,s=z%2===0?1:-1;
    a[k]+=s;seen[k]=true;
    if(seen[0]&&seen[1]&&(vector?a[0]===0&&a[1]===0:a[0]+a[1]===0)){
       out.push(i+1);a=[0,0];seen=[false,false];
    }
 }
 return out;
}
const groups=new Map();
let outcomes=[0,0],tokens=[0,0],comp=0;
for(let k=0;k<4096;k++){
  const q=Array.from({length:6},(_,i)=>(k>>(2*i))&3);
  const a=parse(q,false),b=parse(q,true);
  outcomes[0]+=Number(a.length>0);tokens[0]+=a.length;
  outcomes[1]+=Number(b.length>0);tokens[1]+=b.length;
  const s=JSON.stringify(b);
  if(s!==JSON.stringify(parse(q.map(x=>x^1),true))||s!==JSON.stringify(parse(q.map(x=>x^2),true)))throw Error('symmetry');
  for(let i=0;i<=6;i++){
      if(JSON.stringify(b.filter(x=>x<=i))!==JSON.stringify(parse(q.slice(0,i),true)))throw Error('prefix');
      comp++;
  }
  const key=[...Array.from({length:4},(_,i)=>q.filter(x=>x===i).length),a.join(',')].join('|');
  const g=groups.get(key)??new Map();
  if(!g.has(s))g.set(s,q.map(x=>['A+','A-','B+','B-'][x]).join(' '));
  groups.set(key,g);
}
const collisions=[...groups].filter(([k,g])=>g.size>1);
console.log(JSON.stringify({outcomes,tokens,comp,groups:groups.size,collisions:collisions.length,ex:[collisions[0][0],[...collisions[0][1]].slice(0,2)]}));
