function run(){
 const w=new Int8Array(10),v=new Int8Array(10);
 const signed=j=>(j&1)?-1:1;
 function scan(seq){
  let a=0,b=0,d=0,e=0,f=0,k=0,passed=0;
  for(let n=0;n<10;n++){
   const j=seq[n],s=signed(j);
   if(j<2){a+=s;e+=b*s;f+=d*s;}else{b+=s;d+=a*s;}
   if(a===0&&b===0&&d===0&&e===0){
    // Independent cubic sum over triples, no use of matrix-product state.
    let f2=0;
    for(let i=0;i<n-1;i++)if(seq[i]<2)
     for(let j=i+1;j<n;j++)if(seq[j]>=2)
      for(let z=j+1;z<=n;z++)if(seq[z]<2)f2+=signed(seq[i])*signed(seq[j])*signed(seq[z]);
    if(f!==f2)throw Error('coefficient');
    passed++;
    if(k===0&&f!==0)k=n+1;
   }
  }
  return [k,a===0&&b===0&&d===0&&e===0?f:999,passed];
 }
 let terminal=0,closes=0,reverseCloses=0,different=0,overlap=0,prefixChecks=0;
 for(let i=0;i<4**10;i++){
  for(let j=0;j<10;j++){w[j]=(i>>(2*j))&3;v[9-j]=w[j];}
  const a=scan(w),b=scan(v);
  if(a[1]!==b[1])throw Error('terminal reversal');
  terminal+=a[1]!==999&&a[1]!==0;closes+=a[0]>0;reverseCloses+=b[0]>0;different+=a[0]!==b[0];overlap+=a[0]>0&&b[0]>0;prefixChecks+=a[2];
 }
 return {words:4**10,terminal,closes,reverseCloses,different,overlap,prefixChecks};
}
console.log(JSON.stringify(run()));
