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
  const words=Array.from({length:256},(_,j)=>Array.from({length:8},(_,k)=>(j>>k)&1)), all=words.map(bounds);
  let o={total:0,touch:0,gap:0,savedByYRotation:0,types:{},orientationViolations:0};
  for(let i=0;i<256;i++)for(let j=0;j<256;j++){
    const A=all[i],B=all[j];const [f,k]=first(A,B);if(!k)continue;
    const [la,ha]=A[k-1],[lb,hb]=B[k-1];
    const dist=Math.max(la,lb)-Math.min(ha,hb),side=la>=hb?1:-1;
    const W=words[j].slice(0,k);
    let rescue=false;
    for(let r=1;r<k;r++){
      const [l,h]=bounds([...W.slice(r),...W.slice(0,r)])[k-1];
      if(Math.max(la,l)<Math.min(ha,h)){rescue=true;break;}
    }
    const name=(dist===0?"touch":"gap")+(rescue?"_saved":"_rigid");
    o.total++;o[dist===0?"touch":"gap"]++;o.savedByYRotation+=Number(rescue);
    o.types[name]=(o.types[name]??0)+1;
    for(let p=k;p<8;p++){
      const [l,h]=A[p],[u,v]=B[p];if(l>=h||u>=v)break;
      if(side===1?l<v:u<h)o.orientationViolations++;
    }
  }
  if(o.orientationViolations)throw Error("orientation");
  return o;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
