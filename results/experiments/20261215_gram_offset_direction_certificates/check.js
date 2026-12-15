function experiment(){
const m={paths:0,agreement:0,disagreement:0,strictOpposition:0,oneZero:0,absoluteEnvelope:0,tighterEnvelope:0,newCertificates:0,stationaryShift:0,examples:{}};
const v=[-2,-1,0,1,2];
for(const r of v)for(const d0 of v)for(const d1 of v){
 const dr=d1-d0,b=r+dr, agree=Math.sign(r)===Math.sign(b);
 const triangle=Math.abs(r)>Math.abs(d0)+Math.abs(d1);
 const delta=Math.abs(r)>Math.abs(dr);
 if(triangle&&!delta||delta&&!agree)throw Error("invalid certificate");
 m.paths++;m.agreement+=+agree;m.disagreement+=+!agree;
 m.strictOpposition+=+(r*b<0);m.oneZero+=+(!agree&&(r===0||b===0));
 m.absoluteEnvelope+=+triangle;m.tighterEnvelope+=+delta;m.newCertificates+=+(delta&&!triangle);
 if(d0===d1)m.stationaryShift+=1;
 if(delta&&!triangle&&!m.examples.tight)m.examples.tight={r,d0,d1,b};
 if(r*b<0&&!m.examples.opposite)m.examples.opposite={r,d0,d1,b};
}
return m;
}
console.log(JSON.stringify(experiment(), null, 2));
