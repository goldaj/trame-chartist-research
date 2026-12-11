const W=8,strong=k=>+(k===0||k===3);
function route(w,mode='main'){
 let p=w[0]>>1,n=1,m=[0,0],v=[0,0],bits=0,old=0;
 for(let i=1;i<w.length;i++){
  const t=i+1,c=strong(w[i-1]),a=w[i]>>1;
  const pu=(p+1)/(n+2),pc=(m[c]+1)/(v[c]+2);
  bits+=Math.log2((a?pc:1-pc)/(a?pu:1-pu));
  p+=a;n++;m[c]+=a;v[c]++;
  const cc=strong(w[i]),d0=2*p-n,d1=2*m[cc]-v[cc],opp=d0*d1<0;
  if(t>=3&&(mode==='no_prior'||old)&&(mode==='conflict_only'?opp:bits>1e-10&&(mode==='gain_only'||opp))){
   return [t,bits,Math.sign(d1),old?t-old:0];
  }
  if(bits< -1e-10)old=t;
 }
 return [0,0,0,0];
}
function exact(w,mode='main'){
 let p=w[0]>>1,n=1,m=[0,0],v=[0,0],a0=1n,b0=1n,old=0;
 for(let i=1;i<w.length;i++){
  const t=i+1,c=strong(w[i-1]),a=w[i]>>1;
  const u=(a?p:n-p)+1,j=(a?m[c]:v[c]-m[c])+1;
  a0*=BigInt(j*(n+2));b0*=BigInt(u*(v[c]+2));
  p+=a;n++;m[c]+=a;v[c]++;
  const cc=strong(w[i]),d0=2*p-n,d1=2*m[cc]-v[cc],opp=d0*d1<0;
  if(t>=3&&(mode==='no_prior'||old)&&(mode==='conflict_only'?opp:a0>b0&&(mode==='gain_only'||opp)))return [t,Math.sign(d1),old?t-old:0];
  if(a0<b0)old=t;
 }
 return [0,0,0];
}
function run(){
 let checked=0,closed=0,pureConflictSame=0,gainOnlySame=0,onlyConflict=0,shifted=0,ageOne=0,whoHist=Array(9).fill(0);
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3);
  for(const mode of ['main','no_prior','gain_only','conflict_only']){
   const a=route(w,mode),b=exact(w,mode);checked++;
   if(a[0]!==b[0]||a[2]!==b[1]||a[3]!==b[2])throw Error('comparison');
  }
  const a=exact(w),b=exact(w,'conflict_only'),c=exact(w,'gain_only');
  if(a[0]){closed++;pureConflictSame+=+(a[0]===b[0]);gainOnlySame+=+(a[0]===c[0]);ageOne+=+(a[2]===1);}
  if(b[0]&&!a[0]){onlyConflict++;whoHist[b[0]]++;}
  if(a[0]&&b[0]&&a[0]!==b[0])shifted++;
 }
 return {words:4**W,checked,closed,pureConflictSame,gainOnlySame,onlyConflict,shifted,ageOne,whoHist};
}
console.log(JSON.stringify(run(),null,2));
