const A=[];
for(let a=1;a<9;a++) for(let b=1;a+b<9;b++) A.push([a,b,9-a-b]);
const result=[];
for(let k=1;k<=9;k++){
  const candidates=A.map(([a,b,c])=>{
    const prefix=[a,a+b,a+b+c];
    const i=prefix.findIndex(x=>x>=k);
    const rec=[prefix[0],prefix[1]-prefix[0],9-prefix[1]];
    if(i<0||JSON.stringify(rec)!==JSON.stringify([a,b,c])) throw Error("reconstruction");
    return [i+1,prefix[i]-k];
  });
  const distinct=f=>new Set(candidates.map(f)).size;
  result.push([k,distinct(x=>x[0]),distinct(x=>x[1]),distinct(x=>x.join(":"))]);
}
if(A.length!==28||result[3][1]!==3||result[8][3]!==1) throw Error("fixture");
const reversed=[[-4,9],[9,-4]].map(xs=>Math.abs(xs[0])>=4?Math.sign(xs[0]):Math.sign(xs[0]+xs[1]));
if(reversed[0]===reversed[1]) throw Error("opposed sides");
console.log(JSON.stringify(result));
