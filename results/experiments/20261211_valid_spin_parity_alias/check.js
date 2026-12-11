const W=8,LET=[-2,-1,1,2], I=[0,1,0,0],J=[0,0,1,0];
function mul(a,b){const [w,x,y,z]=a,[s,u,v,t]=b;
 return [w*s-x*u-y*v-z*t,w*u+x*s+y*t-z*v,w*v-x*t+y*s+z*u,w*t+x*v-y*u+z*s];
}
function route(w,reorder=false){
 let q=[1,0,0,0],seen=0,n=0,ung=0,project=0,comm=0,par=[0,0,0,0],agree=0;
 for(let i=0;i<w.length;i++){
   const k=i+1,x=LET[w[i]];q=mul(q,(Math.abs(x)==1?I:J).map(y=>y*Math.sign(x)));par[w[i]]++;
   if(!q[0])continue;
   if(!project)project=k;
   let grouped=[1,0,0,0];
   for(let c=0;c<4;c++)for(let r=0;r<par[c];r++){const t=LET[c];grouped=mul(grouped,(Math.abs(t)===1?I:J).map(y=>y*Math.sign(t)));}
   if(grouped[0]===1&&q[0]===1&&!seen)seen=k;
   if(q[0]===-1&&!ung)ung=k;
   if(seen&&q[0]===-1&&grouped[0]===1&&!n){n=k;agree=seen;}
   if(grouped[0]===-1&&!comm)comm=k;
 }
 return {n,ung,project,comm,agree};
}
function parity(w){
 let ni=0,nj=0,neg=0,cross=0,first=0,ung=0,seen=0,noSign=0;
 for(let k=0;k<w.length;k++){
  const t=w[k];neg+=+(t<=1);if(t===1||t===2){cross^=nj&1;ni++;}else nj++;
  if((ni|nj)&1)continue;
  const grouped=(neg+(ni+nj)/2)&1;const l=k+1;
  if(grouped===0&&cross===0&&!seen)seen=l;
  if(cross&&!noSign)noSign=l;
  if(grouped===0&&cross){if(!ung)ung=l;if(seen&&!first)first=l;}
 }
 return {first,ung,noSign};
}
function audit(){
 let dif=0,g=0,dropSign=0,shortens=0,regular=0,counts=Array(W+1).fill(0),witness=null;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3), q=route(w), p=parity(w);
   dif+=+(q.n!==p.first);g+=+(p.first!==p.ung);dropSign+=+(p.first!==p.noSign);
   regular+=+(p.noSign>0); shortens+=+(p.first>0 && p.noSign<p.first);
   counts[p.first]++; if(!witness&&p.first!==p.ung)witness={word:w.join(''),...p};
 }
 return {words:4**W,dif,g,dropSign,shortens,regular,counts,witness};
}
console.log(JSON.stringify(audit(),null,2));
