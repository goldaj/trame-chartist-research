const U=840;
function bounds(w){
  let s=[0],lo=0,hi=U,o=[];
  for(let j=1;j<=w.length;j++){
    s.push(s[j-1]+w[j-1]);
    for(let i=0;i<j;i++){let d=s[j]-s[i],q=U/(j-i);lo=Math.max(lo,(d-1)*q);hi=Math.min(hi,(d+1)*q);}
    o.push([lo,hi,s[j]]);
  }
  return o;
}
function direct(w,a){
  let mx=0,mn=0,c=0;for(let i=0;i<w.length;i++){c+=w[i];const z=c*2*U-(i+1)*a;mx=Math.max(mx,z);mn=Math.min(mn,z);}
  return mx-mn<2*U;
}
function first(A,B){
  let free=0,exact=0;
  for(let i=0;i<A.length;i++){
    const [la,ha,sa]=A[i],[lb,hb,sb]=B[i];
    if(la>=ha||lb>=hb)break;
    if(Math.max(la,lb)>=Math.min(ha,hb)){
      if(!free)free=i+1;if(!exact&&sa===sb){exact=i+1;break;}
    }
  }
  return [free,exact];
}
function audit(){
  const X=[0,0,1,0,0,1,0,0],Y=[1,0,0,0,0,0,0,1],p=bounds(X),q=bounds(Y);
  if(first(p,q)[1]!==8)throw Error("fixture");
  if(first(p,bounds(X))[1]!==0)throw Error("control");
  const words=Array.from({length:256},(_,j)=>Array.from({length:8},(_,k)=>(j>>k)&1)), all=words.map(bounds);
  let sampleChecks=0,mismatches=0;
  for(let i=0;i<256;i++)for(let a=1;a<2*U;a+=2){const [lo,hi]=all[i][7];sampleChecks++;if(direct(words[i],a)!==(2*lo<a&&a<2*hi))mismatches++;}
  if(mismatches)throw Error("inequality");
  let o={total:0,free:0,equal:0,lengths:{}};
  for(let A of all)for(let B of all){
    let [f,e]=first(A,B);o.total++;o.free+=Number(f>0);o.equal+=Number(e>0);if(e)o.lengths[e]=(o.lengths[e]??0)+1;
  }
  return {sampleChecks,mismatches,fixture:{A:p[7],B:q[7],closures:first(p,q),scale:U},cohort:o};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
