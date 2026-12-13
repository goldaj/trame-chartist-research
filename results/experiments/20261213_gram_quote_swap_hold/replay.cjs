function read(W,mode){
 let old;
 for(let i=0;i<W.length;i++){
  const [a,b]=W[i],d=Math.sign(a-b),c=Math.sign(a+b);
  if(!d)continue;
  if(old&&old[0]!==d&&(mode==="leader"||((mode==="hold"?old[1]:-old[1])===c&&c!==0)))return i+1;
  old=[d,c];
 }
 return 0;
}
const one=[[1,0],[0,1]],two=[[1,0],[-1,0],[0,-1]];
if(read(one,"hold")!==2||read(one,"reverse")!==0||read(two,"hold")!==3||read(two,"leader")!==2||read(two,"reverse")!==2)throw Error("fixtures");
const matrix={};const f={hold:0,leader:0,reverse:0,phase:0},diff={leader:0,reverse:0,phase:0};let prefix=0;
for(let w=0;w<9**5;w++){
 let q=w;const W=[];for(let i=0;i<5;i++){const m=q%9;q=Math.floor(q/9);W.push([m%3-1,Math.floor(m/3)-1]);}
 const shift=W.map(([a,b],i)=>[a,W[(i+1)%5][1]]);
 let A=-7,B=19;
 const reconstruct=W.map(([a,b])=>{const oa=A,ob=B;A+=a;B+=b;return [A-oa,B-ob]});
 const h=read(W,"hold"), controls={leader:read(W,"leader"),reverse:read(W,"reverse"),phase:read(shift,"hold")};
 if(h!==read(reconstruct,"hold"))throw Error("units");
 f.hold+=Boolean(h);matrix[h]=(matrix[h]??0)+1;
 for(const [k,v] of Object.entries(controls)){f[k]+=Boolean(v);diff[k]+=v!==h}
 for(let i=0;i<=W.length;i++){
  if(read(W.slice(0,i),"hold")!==(h<=i?h:0))throw Error("prefix");
  prefix++;
 }
}
console.log(JSON.stringify({n:9**5,prefix_checks:prefix,closure_counts:f,different_first_cuts:diff,hold_histogram:matrix},null,2));