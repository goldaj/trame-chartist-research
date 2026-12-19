const assert = x=>{if(!x)throw Error('invariant')};
const possible = z=>z===4?[0,1,2,3]:[z];
const first=(f,m)=>f?[f]:m===3?[1,2]:[m];
function brute(x,parent,idx=0,mask=0,f=0){
 if(idx===x.length)return parent===null||parent===mask?1<<f:0;
 let out=0;
 for(const m of possible(x[idx]))for(const g of first(f,m))out|=brute(x,parent,idx+1,mask|m,g);
 return out;
}
function dp(x,parent,recv,origin){
 let tab=[1,0,0,0];
 for(const p of x){
  const next=[0,0,0,0];
  for(let m=0;m<4;m++)for(let f=0;f<3;f++)if(tab[m]&(1<<f)){
   for(const z of possible(p))for(const g of first(f,z))next[m|z]|=1<<g;
  }
  tab=next;
 }
 return parent===null||recv>=origin?tab.reduce((a,b)=>a|b,0):tab[parent];
}
const ambiguous = mask=>!!(mask&(mask-1));
const out={windows:0,pairs:0,impossible:0,compatible:0,resolved:0,ambiguity_remains:0,unchanged_unique:0,before_receipt_matches:0};
function run(){
 for(let n=0;n<125;n++){
  const x=[n%5,Math.floor(n/5)%5,Math.floor(n/25)];
  let union=0;const global=dp(x,null,0,0);assert(global===brute(x,null));
  out.windows++;
  for(let p=0;p<4;p++){
   out.pairs++;
   const r=dp(x,p,-1,0);
   assert(r===brute(x,p));union|=r;
   assert(dp(x,p,1,0)===global&&dp(x,p,0,0)===global);out.before_receipt_matches++;
   if(!r){out.impossible++;continue;}
   out.compatible++;
   if(ambiguous(r))out.ambiguity_remains++;
   else if(ambiguous(global))out.resolved++;
   else {assert(r===global);out.unchanged_unique++;}
  }
  assert(union===global);
 }
 return JSON.stringify(out);
}
const got=run(); for(const k of Object.keys(out))out[k]=0; assert(got===run());console.log(got);
