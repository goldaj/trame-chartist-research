// node fixture.cjs (no dependencies).
const assert=require("node:assert/strict");
function state(w){
 let j=1,k=0;
 while(j<w.length&&w[k]<=w[j]){
   if(w[k]<w[j])k=0;else k++;
   j++;
 }
 return {j,k,f:w.slice(0,j-k)};
}
function cert(w){
 const {j,k,f}=state(w);
 if(w[0]==="1"||j<w.length)return f;
 return null;
}
function counter(w){
 assert(!cert(w));
 const {j,k,f}=state(w);const d=j-k;
 let x=w,i=k;
 while(x[i]==="1"){x+="1";i++;}
 assert(x[i]==="0"&&x.length-w.length<d);
 x+="1";
 assert.notEqual(state(x).f,f);
 assert.equal(state(x).f,x);
 return x;
}
const t={prefixes:0,unbounded:0,unbounded_initial_zero:0,unbounded_initial_one:0,counterexamples:0,max_counterextension:0,extensions_checked:0,words_with_certificate_before8:0,words_with_certificate_at8:0,words_without_certificate_at8:0};
for(let l=1;l<8;l++)for(let i=0;i<2**l;i++){
 const w=i.toString(2).padStart(l,"0"),f=cert(w);t.prefixes++;
 if(f){
  t.unbounded++;if(w[0]==="1")t.unbounded_initial_one++;else t.unbounded_initial_zero++;
  for(let k=0;k<=5;k++)for(let j=0;j<2**k;j++){
   const x=w+(k?j.toString(2).padStart(k,"0"):"");
   assert.equal(state(x).f,f);assert.equal(cert(x),f);t.extensions_checked++;
  }
 }else{
  const c=counter(w);t.counterexamples++;t.max_counterextension=Math.max(t.max_counterextension,c.length-w.length);
 }
}
for(let i=0;i<256;i++){
 const w=i.toString(2).padStart(8,"0");
 const e=Array.from({length:8},(_,j)=>cert(w.slice(0,j+1))).findIndex(Boolean);
 if(e<0)t.words_without_certificate_at8++;else if(e===7)t.words_with_certificate_at8++;else t.words_with_certificate_before8++;
}
console.log(JSON.stringify({counts:t,example:{prefix:"01110",finite8:"0111",unboundedCounterexample:counter("01110")}},null,2));