console.log(JSON.stringify((()=>{
const classify=([a,b,c,d])=>{
 const overlap=Math.min(b,d)>Math.max(a,c);
 if(new Set([a,b,c,d]).size<4)return [3,overlap];
 if(!overlap)return [0,false];
 return [(a<c&&d<b)||(c<a&&b<d)?1:2,true];
};
let n=0,noTies=0,ties=0,trueOverlap=0,trueNonOverlap=0,ambiguous=0,refuted=0,exactCertificate=0,subCases=0;
let shapes={};
for(let a=0;a<8;a++)for(let b=a+1;b<8;b++)for(let c=0;c<8;c++)for(let d=c+1;d<8;d++){
 const t=[a,b,c,d];n++;
 let possible=new Set(),top=new Set();
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++)for(let l=0;l<4;l++){
  let [z,h]=classify([4*a+i,4*b+j,4*c+k,4*d+l]);possible.add(h);top.add(z);subCases++;
 }
 let lo=Math.min(b,d)>Math.max(a,c),hi=Math.min(b,d)>=Math.max(a,c);
 if(possible.has(true)!==hi||(!possible.has(false))!==lo)throw Error('chevauchement');
 const strictOver=new Set();
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++)for(let l=0;l<4;l++){
  const p=[4*a+i,4*b+j,4*c+k,4*d+l];
  if(new Set(p).size===4)strictOver.add(classify(p)[0]);
 }
 if([...strictOver].some(z=>!top.has(z)))throw Error('ordre');
 if(top.size===1&&!top.has(3))exactCertificate++;
 if(new Set(t).size===4){noTies++;continue}
 ties++;
 const k=possible.size===2?'indeterminate':possible.has(true)?'positive':'nonpositive';
 const f=classify(t.map((v,j)=>v*4+j))[0];
 refuted += [...strictOver].some(z=>z!==f);
 if(k==='positive')trueOverlap++;else if(k==='nonpositive')trueNonOverlap++;else ambiguous++;
 shapes[k]=(shapes[k]||0)+1;
}
return {n,noTies,ties,trueOverlap,trueNonOverlap,ambiguous,refuted,exactCertificate,subCases,shapes};
})(),null,2));
