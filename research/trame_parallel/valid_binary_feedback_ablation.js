// GRAM: loss of a common minimum-error causal XOR law across two channels.
const W=9;
const parity=x=>((x^(x>>1)^(x>>2))&1);
const tables=Array.from({length:W+1},(_,n)=>Array.from({length:1<<n},(_,word)=>{
 const w=word.toString(2).padStart(n,'0').split('').map(Number),errors=new Uint8Array(16);
 for(let i=3;i<n;i++){
   const k=4*w[i-3]+2*w[i-2]+w[i-1];
   for(let c=0;c<16;c++)errors[c]+=(parity(c&k)^(c>>3))!==w[i];
 }
 const loss=Math.min(...errors),mask=errors.reduce((b,e,i)=>b|(e===loss?(1<<i):0),0);
 return {loss,mask,errors,mixed:w.slice(3).some(x=>x===0)&&w.slice(3).some(x=>x===1)};
}));
function cut(a,b){
 for(let n=7;n<=W;n++){
    const u=a>>(W-n),v=b>>(W-n),A=tables[n][u],B=tables[n][v];
    if(A.mixed&&B.mixed&&A.loss<=1&&B.loss<=1&&(tables[n-1][u>>1].mask&tables[n-1][v>>1].mask)&&!(A.mask&B.mask)){
      const shared=Math.min(...A.errors.map((e,i)=>e+B.errors[i]));
      if(shared<=A.loss+B.loss)throw Error('not disjoint optima');
      return [n,shared-A.loss-B.loss];
    }
 }
 return [0,0]
}

const ORD2=0x0f0f;
const short=tables.map(row=>row.map(({errors,mixed})=>{
 let loss=255,mask=0;
 for(let c=0;c<16;c++)if(!(c&4)){
  if(errors[c]<loss){loss=errors[c];mask=1<<c;}
  else if(errors[c]===loss)mask|=1<<c;
 }
 return {loss,mask,mixed}
}));
function shorter(a,b){
 for(let n=7;n<=W;n++){
    const u=a>>(W-n),v=b>>(W-n),A=short[n][u],B=short[n][v];
    if(A.mixed&&B.mixed&&A.loss<=1&&B.loss<=1&&(short[n-1][u>>1].mask&short[n-1][v>>1].mask)&&!(A.mask&B.mask))return n;
 }
 return 0
}
function auditDepth(){
 let n=0,c2=0,reuse=0,early=0,late=0,unsupported=0,counts={},gapProfiles={},oldDepth={};
 for(let a=0;a<1<<W;a++)for(let b=0;b<1<<W;b++){
   const [k,d]=cut(a,b),l=shorter(a,b);if(l)c2++;
   if(!k)continue;
   n++;
   if(l===k)reuse++;else if(!l)unsupported++;else if(l<k)early++;else late++;
   const u=a>>(W-k),v=b>>(W-k),A=tables[k][u],B=tables[k][v],P=tables[k-1][u>>1],Q=tables[k-1][v>>1];
   const bumps=A.loss+B.loss-P.loss-Q.loss;
   if(d+bumps>2||bumps<0)throw Error('loss bound');
   const key=d+','+bumps;counts[bumps]=(counts[bumps]??0)+1;gapProfiles[key]=(gapProfiles[key]??0)+1;
   const need=Number(!(A.mask&ORD2))+Number(!(B.mask&ORD2));oldDepth[need]=(oldDepth[need]??0)+1;
 }
 if(n!==93756)throw Error('baseline closure count');
 return {fixtures:1<<(2*W),closures_3:n,closures_2:c2,reuse,early,late,unsupported,counts,gapProfiles,oldDepth};
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(auditDepth(),null,2));
