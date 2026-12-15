const run=()=>{
function* words(w=[]){if(w.length===6){yield w;return;}for(const x of [1,2,3])yield*words([...w,x]);}
function bounds(x){return x===2?[1,3]:[x,x];}
function* resolutions(w, j=0, prefix=[]){if(j===w.length){yield prefix;return;}for(const v of new Set(bounds(w[j])))yield*resolutions(w,j+1,[...prefix,v]);}
function concrete(w){
 const W=[2,2,...w], marks=[];let i=0;
 while(i<w.length){const b=W[i]+W[i+1];let n=0,j=i;while(j<w.length&&n<b)n+=w[j++];if(n<b)break;marks.push(j);i=j;}
 return marks;
}
function certificate(w){
 const u=[2,2,...w.map(x=>bounds(x)[0])],v=[2,2,...w.map(x=>bounds(x)[1])], marks=[];let i=0;
 while(i<w.length){const low=u[i]+u[i+1],high=v[i]+v[i+1];let a=0,b=0,j=i,k=i;
 while(j<w.length&&a<low)a+=v[2+j++];
 while(k<w.length&&b<high)b+=u[2+k++];
 if(a<low||b<high||j!==k)break;marks.push(j);i=j;}
 return marks;
}
const m={paths:0,resolutions:0,certain:0,nominal:0,nominal_not_common:0,nominal_impossible_at_index:0,errors:0,omissions:0};
for(const w of words()){
 const V=[...resolutions(w)].map(concrete), B=certificate(w), C=concrete(w.map(x=>bounds(x)[0]));
 const oracle=[];
 for(let i=0;i<V[0].length&&V.every(x=>x[i]===V[0][i]);i++)oracle.push(V[0][i]);
 m.paths++;m.resolutions+=V.length;m.certain+=B.length;m.nominal+=C.length;
 m.nominal_not_common+=C.length-oracle.length;
 m.nominal_impossible_at_index+=C.filter((v,i)=>!V.some(x=>x[i]===v)).length;
 m.errors+=B.filter((v,i)=>oracle[i]!==v).length;m.omissions+=Math.max(0,oracle.length-B.length);
}
if(m.errors||m.omissions)throw Error("interval not exact");
return m;
};
console.log(JSON.stringify(run(),null,2));
