function token(a,b) {
 let x=0,y=0,leader=0,changes=0,gap=0; const path=[];
 for(let i=0;i<a.length;i++){
  x+=a[i]; y+=b[i];const s=Math.sign(x-y);path.push(s);
  if(!s){if(changes===1)gap++;continue;}
  if(leader&&s!==leader){changes++;if(changes===2)return [i+1,s,gap,path,x,y];}
  leader=s;
 }
 return null;
}
function all(values,len){
 if(!len)return [[]];return all(values,len-1).flatMap(a=>values.map(v=>[...a,v]));
}
function measure(values,n){
 const A=all(values,n), W=[new Map(),new Map(),new Map()]; let t=0,suf=0;const T={};
 for(const a of A)for(const b of A){
  const r=token(a,b);if(!r)continue;t++;
  const [d,s,g,path,x,y]=r; T[d]=(T[d]||0)+1;
  const hist=u=>values.map(v=>u.slice(0,d).filter(z=>z===v).length);
  const K=JSON.stringify([d,x,y]),L=K+JSON.stringify([hist(a),hist(b)]);
  const keys=[K,L,L+path.join(':')];
  for(let i=0;i<keys.length;i++){if(!W[i].has(keys[i]))W[i].set(keys[i],new Set());W[i].get(keys[i]).add(JSON.stringify([s,g]));}
  if(d<n){suf++;if(JSON.stringify(token(a.slice(0,d).concat(Array(n-d).fill(values[0])),b.slice(0,d).concat(Array(n-d).fill(values.at(-1)))))!==JSON.stringify(r))throw Error('suffix');}
 }
 return {n:A.length**2,emitted:t,T,suf,witnesses:W.map(w=>[w.size,[...w.values()].filter(z=>z.size>1).length])};
}
console.log(JSON.stringify({binary4:measure([-1,1],4),ternary4:measure([-1,0,1],4),binary6:measure([-1,1],6),ternary6:measure([-1,0,1],6)}));
