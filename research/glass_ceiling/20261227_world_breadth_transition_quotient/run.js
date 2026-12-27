function run(){
const A=(x,m)=>{if(!x)throw Error(m)};
let result=[],checks=0;
for(let n=1;n<=6;n++){
 const maps={full:new Map(),flow:new Set(),counts:new Set(),countChurn:new Set(),current:new Set()};const raw=4**n;
 const byQ=new Map();
 for(let k=0;k<raw;k++){
  let a=[0,0,0,0],v=k;for(let i=0;i<n;i++){a[v%4]++;v=Math.floor(v/4)}
  const [n00,U,D,n11]=a,C=U+n11,P=D+n11,delta=U-D,H=U+D;
  const key=[C,delta,H].join(","),q=a.join(",");
  A((H+delta)/2===U&&(H-delta)/2===D&&C-U===n11&&n-C-D===n00,"inverse");
  if(maps.full.has(key))A(maps.full.get(key)===q,"injective");maps.full.set(key,q);
  if(byQ.has(q))A(byQ.get(q)===key,"function");byQ.set(q,key);
  maps.flow.add([delta,H].join(","));maps.counts.add([C,P].join(","));maps.countChurn.add([C,H].join(","));maps.current.add(C);checks++;
 }
 const choose3=(n+3)*(n+2)*(n+1)/6;
 A(maps.full.size===choose3&&maps.flow.size===(n+2)*(n+1)/2&&maps.counts.size===(n+1)**2,"cardinality")
 let legal=0,nominal=0;for(let C=0;C<=n;C++)for(let d=-n;d<=n;d++)for(let h=0;h<=n;h++){
  let U=(h+d)/2,D=(h-d)/2,ok=Number.isInteger(U)&&Number.isInteger(D)&&U>=0&&D>=0&&U<=C&&D<=n-C;
  A(ok===maps.full.has([C,d,h].join(",")),"legal");nominal++;legal+=+ok;checks++;
 }A(legal===choose3,"legal count")
 result.push({n,ordered:raw,quotient:choose3,flow:maps.flow.size,counts:maps.counts.size,countChurn:maps.countChurn.size,current:maps.current.size,nominal,legal})
}
return {fixtures:"PASS",checks,result,scales:[3,4,8,16].map(n=>({n,ordered:4**n,quotient:(n+3)*(n+2)*(n+1)/6,flow:(n+2)*(n+1)/2,counts:(n+1)**2,nominal:(n+1)**2*(2*n+1)}))}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2))
