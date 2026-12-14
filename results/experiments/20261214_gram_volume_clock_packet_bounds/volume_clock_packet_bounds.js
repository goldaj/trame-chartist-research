const assert = x => {if(!x)throw Error('fixture');};
function bound(P,k){
  let pending=0,lo=0,hi=0,out=[],offset=0;
  P.forEach(([a,b],i)=>{
    let n=a+b;
    while(n){
      const size=Math.min(n,k-pending);
      lo+=Math.max(0,size-b);
      hi+=Math.min(size,a);
      pending+=size; n-=size;offset+=size;
      if(pending===k){out.push([i,lo,hi]); pending=lo=hi=0;}
    }
  });
  assert(offset===P.reduce((s,[x,y])=>s+x+y,0)&&out.length*k+pending===offset);
  return out;
}
function perms(a,b){
  if(!a&&!b)return [''];
  return [...(a?perms(a-1,b).map(w=>'+'+w):[]),...(b?perms(a,b-1).map(w=>'-'+w):[])];
}
function main(){
  assert(JSON.stringify(bound([[2,2],[2,1]],3))===JSON.stringify([[0,1,2],[1,1,3]]));
  const types=[];
  for(let a=0;a<=2;a++)for(let b=0;b<=2;b++)if(a+b)types.push([a,b]);
  const out={};
  for(const k of [3,5,8]){
    const stat={groups:0,tokens:0,positive:0,negative:0,neutral:0,ambiguous:0,multiple_same_clock:0,uniform_agree_ambiguous:0,example:null};
    function scan(P){
      const B=bound(P,k);const D=B.map(()=>new Set());
      function enumerate(i,w){
        if(i<P.length){for(const p of perms(...P[i]))enumerate(i+1,w+p);return;}
        for(let j=0;j<B.length;j++)D[j].add([...w.slice(j*k,(j+1)*k)].filter(x=>x==='+').length);
      }
      enumerate(0,'');
      assert(JSON.stringify(bound(P.concat([[2,2]]),k).slice(0,B.length))===JSON.stringify(B));
      const mirror=bound(P.map(([a,b])=>[b,a]),k), L=P.map(([a,b])=>'+'.repeat(a)+'-'.repeat(b)).join(''), R=P.map(([a,b])=>'-'.repeat(b)+'+'.repeat(a)).join('');
      stat.groups++;
      B.forEach(([i,l,u],j)=>{
        const exact=new Set(Array.from({length:u-l+1},(_,x)=>x+l));
        assert([...D[j]].every(x=>exact.has(x))&&D[j].size===exact.size);
        assert(JSON.stringify(mirror[j])===JSON.stringify([i,k-u,k-l]));
        stat.tokens++;
        if(j>0&&i===B[j-1][0])stat.multiple_same_clock++;
        const signs=new Set([...exact].map(n=>Math.sign(2*n-k)));
        if(signs.size===1){const s=[...signs][0];stat[s===1?'positive':s===-1?'negative':'neutral']++;}
        else {
          stat.ambiguous++;
          const vote=w=>Math.sign([...w.slice(j*k,(j+1)*k)].reduce((s,c)=>s+(c==='+'?1:-1),0));
          if(vote(L)===vote(R)){
            stat.uniform_agree_ambiguous++;stat.example??={packets:P,token:j+1,range:[l,u],tieAB:L,tieBA:R};
          }
        }
      });
    }
    function gen(P){if(P.length)scan(P);if(P.length<3)for(const t of types)gen(P.concat([t]));}
    gen([]);out[k]=stat;
  }
  return out;
}
console.log(JSON.stringify(main(),null,2));