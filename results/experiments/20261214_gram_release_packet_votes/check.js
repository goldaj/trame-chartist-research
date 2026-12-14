const a=[-1,0,1],p=a.flatMap(x=>a.map(y=>[x,y]));
let out={n:0,flat:0,hier:0,strict:0,opposite:0,dupChangedFlat:0,dupChangedHier:0,dupStrictBadge:0,dupInvertedFlat:0};
const sign=Math.sign, sum=a=>a.reduce((s,v)=>s+v,0);
function score(A){
 const uniq=[...new Map(A).values()].map(x=>sign(sum(x)));
 const flat=sign(sum(A.flatMap(x=>x[1])));
 const hier=sign(sum(uniq));
 const strict=[-1,1].find(v=>uniq.filter(x=>x===v).length>=2)||0;
 return [flat,hier,strict];
}
for(const x of p)for(const y of p)for(const z of p){
 const A=[[0,x],[1,y],[2,z]], [f,h,s]=score(A);
 out.n++;out.flat+=!!f;out.hier+=!!h;out.strict+=!!s;out.opposite+=f*h<0;
 for(let j=0;j<3;j++){
  const [df,dh,ds]=score(A.concat([A[j]]));
  out.dupChangedFlat+=df!==f;out.dupInvertedFlat+=df*f<0;out.dupChangedHier+=dh!==h;out.dupStrictBadge+=s!==ds;
 }
}
console.log(JSON.stringify(out));
