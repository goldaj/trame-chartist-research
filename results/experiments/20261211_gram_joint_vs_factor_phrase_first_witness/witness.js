// Paired LZ78 boundary clocks, all seven letters of a four-letter alphabet.
function parse(xs) {
 const D=new Set(),ends=[];let u="";
 for(const x of xs){u+=x;const close=!D.has(u);ends.push(close);if(close){D.add(u);u="";}}
 return ends;
}
function compare(w){
 const A=parse(w.map(x=>x>>1)),B=parse(w.map(x=>x&1)),J=parse(w);
 let last=0;
 for(let j=0;j<w.length;j++){
  const type=J[j]&&!A[j]&&!B[j]?1:!J[j]&&A[j]&&B[j]?-1:0;
  if(type){if(last===-type)return [j+1,type];last=type;}
 }
 return [0,0];
}
const counts={}, first={}, classes=new Map();let contrast=null, nonsymmetric=0;
for(let i=0;i<4**7;i++){
 const w=i.toString(4).padStart(7,"0").split("").map(Number),a=compare(w),s=w.join("");
 if(compare(w.map(x=>x^1)).join()!==a.join() || compare(w.map(x=>(x>>1)*3))[0])throw Error("alias");
 if(a[0]&&compare(w.slice(0,a[0])).join()!==a.join())throw Error("extension");
 const k=a.join(":"); counts[k]=(counts[k]||0)+1;first[k]??=s;
 const hist=[0,0,0,0];for(const d of w)hist[d]++;
 const u=hist.join(","),old=classes.get(u);
 if(old&&!!old.result[0]!==!!a[0])contrast??={hist,words:[old.word,s],results:[old.result,a]};
 classes.set(u,{word:s,result:a});
}
if(!contrast||!Object.keys(counts).some(k=>k.endsWith(":1"))||!Object.keys(counts).some(k=>k.endsWith(":-1")))throw Error("coverage");
console.log(JSON.stringify({counts,first,contrast,histogram_classes:classes.size},null,2));
