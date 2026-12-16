function run(){
const assert=x=>{if(!x)throw Error("fixture");};
const mod=(a,b)=>Math.max(0,a[0]-b[1],b[0]-a[1]);
const far=(a,b)=>Math.max(Math.abs(a[0]-b[1]),Math.abs(a[1]-b[0]));
const cert=(a,b)=>far(a,b)<=2?"certain":mod(a,b)>2?"impossible":"unknown";
const emit=(a,b,r1,r2,t)=> t<Math.max(r1,r2)?null:cert(a,b);
const out={pairs:0,possibilities:0,states:{certain:0,impossible:0,unknown:0},midpoint:{yes_unknown:0,no_unknown:0},upper:{yes_unknown:0,no_unknown:0},strict_checks:0,widths:{}};
const A=[];
for(let i=0;i<=12;i++)for(let d=0;d<=2&&i+d<=12;d++)A.push([i,i+d]);
for(const a of A)for(const b of A){
 let hit=0,n=0;
 for(let i=a[0];i<=a[1];i++)for(let j=b[0];j<=b[1];j++){n++;hit+=Number(Math.abs(i-j)<=2);}
 const ref=hit===n?"certain":hit===0?"impossible":"unknown";
 out.pairs++;out.possibilities+=n;out.states[ref]++;
 const w=(a[1]-a[0])+"×"+(b[1]-b[0]);
 const group=out.widths[w]??(out.widths[w]={certain:0,impossible:0,unknown:0});
 group[ref]++;
 const mp=Math.abs((a[0]+a[1]-b[0]-b[1])/2)<=2,up=Math.abs(a[1]-b[1])<=2;
 if(ref==="unknown"){
  out.midpoint[mp?"yes_unknown":"no_unknown"]++;
  out.upper[up?"yes_unknown":"no_unknown"]++;
 }
 assert(cert(a,b)===ref);
 assert(ref==="unknown"||(ref==="certain"?mp&&up:!mp&&!up));
 for(const shift of [0,1,3]){
  const r1=a[1]+shift,r2=b[1]+(3-shift),T=Math.max(r1,r2);
  assert(emit(a,b,r1,r2,T-1)===null&&emit(a,b,r1,r2,T)===ref);
  out.strict_checks++;
 }
}
return out;

}
console.log(JSON.stringify(run(),null,2));
