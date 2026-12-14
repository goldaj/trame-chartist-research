const assert = x => {if(!x)throw Error('fixture');};
function kind(w){
  const [a,b]=['A','B'].map(x=>[w.indexOf(x),w.lastIndexOf(x)]);
  return a[1]<b[0]||b[1]<a[0]?0:(a[0]<b[0])===(a[1]>b[1])?1:2;
}
function cert(P){
  const az=[],bz=[];let a=0,b=0;
  P.forEach(([x,y],i)=>{if(x)az.push(i);if(y)bz.push(i);a+=x;b+=y;});
  if(a<2||b<2)return null;
  let m=0;
  for(const s of ['AABB','ABAB','ABBA','BAAB','BABA','BBAA']){
    const t=[...s].map((x,i)=>{
      const h=x==='A'?az:bz;
      return i===s.indexOf(x)?h[0]:h.at(-1);
    });
    if(t.every((v,i)=>!i||t[i-1]<=v))m|=1<<kind(s);
  }
  assert(m);
  return m;
}
function main(){
  assert(cert([[1,1],[1,1]])===6);
  assert(cert([[1,0],[0,2],[1,0]])===2);
  assert(cert([[2,2]])===7);
  assert(cert([[1,1]])===null);
  const stats={};
  for(let n=2;n<=4;n++){
    const G=new Map();
    function words(s,a,b){
      if(a||b){if(a)words(s+'A',a-1,b);if(b)words(s+'B',a,b-1);return;}
      const k=kind(s);
      for(let bits=0;bits<1<<(s.length-1);bits++){
        const P=[];let a=0,b=0;
        for(let i=0;i<s.length;i++){
          if(s[i]==='A')a++;else b++;
          if(i===s.length-1||(bits>>>i)&1){P.push([a,b]);a=0;b=0;}
        }
        const u=P.map(z=>z.join('')).join('+');const D=G.get(u)||[P,0];
        D[1]|=1<<k;G.set(u,D);
      }
    }
    words('',n,n);
    const signatures=new Set();
    for(const [P,m] of G.values()){
      assert(cert(P)===m&&cert(P.map(([a,b])=>[b,a]))===m);
      const ix=P.map((_,i)=>i), a=ix.filter(i=>P[i][0]),b=ix.filter(i=>P[i][1]);
      signatures.add([a[0],a.at(-1),b[0],b.at(-1)].join(','));
    }
    stats[n]={word_packet_groups:G.size,endpoint_signatures:signatures.size,exact: G.size};
  }
  return stats;
}
console.log(JSON.stringify(main(),null,2));