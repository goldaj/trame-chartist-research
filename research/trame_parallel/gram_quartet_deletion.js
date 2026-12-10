const P=[[0,1,2,3],[0,2,1,3],[0,3,1,2]];
function weights(col,q){
  return P.map(([a,b,c,d])=>{let m=0;for(let r=1;r<q;r++){
    const s=col.map(x=>x>=r); if(s[a]===s[b]&&s[c]===s[d]&&s[a]!==s[c])m++;
  }return m;});
}
function arg(a){
  const v=Math.min(...a),i=a.indexOf(v);return a.lastIndexOf(v)===i?i:-1;
}
function classify(cols){
  const m=[0,0,0],hi=[0,0,0];
  for(const a of cols)for(let i=0;i<3;i++){m[i]+=a[i];hi[i]=Math.max(hi[i],a[i]);}
  const i=arg(m);if(i<0)return [0,0,0,0];
  let strict=true,loose=true;
  for(const a of cols){const j=arg(m.map((x,l)=>x-a[l]));strict&&=i===j;loose&&=j>=0;}
  const allow=m.every((v,j)=>j===i||v-hi[j]>m[i]);
  return [1,Number(loose),Number(strict),Number(allow!==strict)];
}
function enumeration(q,k){
  const n=q**4, opts=Array.from({length:n},(_,i)=>weights(Array.from({length:4},(_,j)=>Math.floor(i/q**j)%q),q));
  let counts=[0,0,0,0];
  for(let i=0;i<n**k;i++){
    let j=i;const a=[];for(let b=0;b<k;b++){a.push(opts[j%n]);j=Math.floor(j/n);}
    const c=classify(a);for(let b=0;b<4;b++)counts[b]+=c[b];
  }
  if(counts[3])throw Error("counterexample");
  return {q,k,total:n**k,closure:counts[0],loose:counts[1],strict:counts[2],mismatches:counts[3]};
}
function audit(){
  const columns=s=>Array.from({length:s[0].length},(_,i)=>s.map(row=>+row[i]));
  const A=classify(columns(["000","102","022","120"]).map(c=>weights(c,3)));
  const B=classify(columns(["0000","0011","1100","1111"]).map(c=>weights(c,2)));
  if(A.join()!=="1,1,0,0"||B.join()!=="1,1,1,0")throw Error("fixture");
  return [enumeration(2,4),enumeration(3,3)];
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
