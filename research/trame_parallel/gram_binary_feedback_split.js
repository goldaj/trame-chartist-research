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
function audit(){
 const bins={},gaps={},seen={};let swapped=0,stability=0,witness=null;
 for(let a=0;a<1<<W;a++)for(let b=0;b<1<<W;b++){
   const [n,d]=cut(a,b);
   bins[n]=(bins[n]??0)+1;
   if(String(cut(b,a))!==String([n,d]))swapped++;
   if(n){gaps[d]=(gaps[d]??0)+1;let u=a>>(W-n)<<(W-n),v=b>>(W-n)<<(W-n);
     for(const m of [[0,0],[(1<<(W-n))-1,0],[0,(1<<(W-n))-1]])if(String(cut(u|m[0],v|m[1]))!==String([n,d]))stability++;
   }
   for(let k=7;k<=W&&!witness;k++){
    if(n&&n<k)break;
    const u=a>>(W-k),v=b>>(W-k),A=tables[k][u],B=tables[k][v];
    if(!A.mixed||!B.mixed||A.loss>1||B.loss>1)continue;
    const x=u.toString(2).padStart(k,'0'),y=v.toString(2).padStart(k,'0');
    let cells=[0,0,0,0];for(let j=0;j<k;j++)cells[2*(+x[j])+(+y[j])]++;
    const key=[k,...cells,u&1,v&1,A.loss,B.loss].join(',');
    let r={x,y,close:n===k,cells,loss:[A.loss,B.loss]};
    if(seen[key]&&seen[key].close!==r.close)witness=[seen[key],r];
    seen[key]=r;
   }
 }
 if(!witness||swapped||stability)throw Error('failed synthetic preconditions');
 return {fixtures:1<<(2*W),bins,gaps,witness,swapped,stability};
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));
