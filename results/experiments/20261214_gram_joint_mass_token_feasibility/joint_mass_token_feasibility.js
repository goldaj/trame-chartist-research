const assert=x=>{if(!x)throw Error('fixture');};
function perms(a,b){if(!a&&!b)return [''];return [...(a?perms(a-1,b).map(w=>'+'+w):[]),...(b?perms(a,b-1).map(w=>'-'+w):[])];}
function overlap(a,b,c,d){return Math.max(0,Math.min(b,d)-Math.max(a,c));}
function maxflow(P,Q,M){
  const n=2+P.length+Q.length,A=Array.from({length:n},()=>Array(n).fill(0));
  for(let i=0;i<P.length;i++){
    A[0][i+1]=P[i][0];
    for(let j=0;j<Q.length;j++)A[i+1][P.length+1+j]=M[i][j];
  }
  for(let j=0;j<Q.length;j++)A[P.length+1+j][n-1]=Q[j];
  let delivered=0;
  while(true){
    const from=Array(n).fill(-1),q=[0];from[0]=0;
    for(let i=0;i<q.length&&from[n-1]<0;i++){
      const u=q[i];for(let v=1;v<n;v++)if(from[v]<0&&A[u][v]>0){q.push(v);from[v]=u;}
    }
    if(from[n-1]<0)break;
    let x=Infinity;
    for(let r=n-1;r;r=from[r])x=Math.min(x,A[from[r]][r]);
    for(let r=n-1;r;r=from[r]){A[from[r]][r]-=x;A[r][from[r]]+=x;}
    delivered+=x;
  }
  return delivered;
}
function main(){
  const types=[];
  for(let a=0;a<=2;a++)for(let b=0;b<=2;b++)if(a+b)types.push([a,b]);
  const out={};
  for(const k of [2,3,4]){
    const stat={groups:0,exact_vectors:0,marginal_false:0,total_false:0,interval_false:0,example:null,total_example:null};
    function scan(P){
      let t=0, sum=P.reduce((s,[x,y])=>s+x,0);
      const H=P.map(([x,y])=>{const r=[t,t+x+y];t=r[1];return r;});
      const J=[];
      for(let i=0;i<t;i+=k)J.push([i,Math.min(i+k,t)]);
      const M=H.map(([a,b])=>J.map(([c,d])=>overlap(a,b,c,d)));
      function bound(l,r){
        return H.reduce(([a,b],[x,y],i)=>{
          const z=overlap(x,y,J[l][0],J[r][1]);
          return [a+Math.max(0,z-P[i][1]),b+Math.min(z,P[i][0])];
        },[0,0]);
      }
      const exact=new Set(), ranges=[];
      function enumerate(i,w){
        if(i<P.length){for(const p of perms(...P[i]))enumerate(i+1,w+p);return;}
        exact.add(J.map(([s,t])=>[...w.slice(s,t)].filter(x=>x==='+').length).join(','));
      }
      enumerate(0,'');
      for(let l=0;l<J.length;l++)for(let r=l;r<J.length;r++)ranges.push([l,r,...bound(l,r)]);
      const seen=new Set(),mirror=new Set();
      function check(i,v){
        if(i<J.length){const [l,u]=bound(i,i);for(let z=l;z<=u;z++)check(i+1,[...v,z]);return;}
        const real=exact.has(v.join(','));
        const full=v.reduce((r,a)=>r+a,0)===sum;
        const contiguous=ranges.every(([l,r,a,b])=>{const x=v.slice(l,r+1).reduce((s,u)=>s+u,0);return a<=x&&x<=b;});
        const flow=full&&maxflow(P,v,M)===sum;
        assert(flow===real);
        if(!real){stat.marginal_false++;stat.example??={packets:P,vector:v};}
        if(full&&!real){stat.total_false++;stat.total_example??={packets:P,vector:v};}
        if(contiguous&&!real)stat.interval_false++;
        if(real){
          seen.add(v.join(','));
          mirror.add(v.map((a,j)=>J[j][1]-J[j][0]-a).join(','));
          assert(contiguous);
        }
      }
      check(0,[]);assert(seen.size===exact.size&&mirror.size===exact.size);
      function mirrored(i,w){
        if(i<P.length){for(const p of perms(P[i][1],P[i][0]))mirrored(i+1,w+p);return;}
        const key=J.map(([s,t])=>[...w.slice(s,t)].filter(x=>x==='+').length).join(',');
        assert(mirror.has(key));
      }mirrored(0,'');
      stat.groups++;stat.exact_vectors+=exact.size;
    }
    function gen(P){if(P.length)scan(P);if(P.length<3)for(const t of types)gen(P.concat([t]));}
    gen([]);out[k]=stat;
  }
  return out;
}
console.log(JSON.stringify(main(),null,2));