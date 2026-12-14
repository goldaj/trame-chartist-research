const A={a:'0',b:'10',c:'110',d:'111'}, B={a:'110',b:'111',c:'0',d:'10'};
const abc=Object.keys(A);
function valid(code){const v=Object.values(code);if(v.reduce((a,x)=>a+2**-x.length,0)!==1)throw Error('Kraft');for(const [i,x] of v.entries())if(v.some((y,j)=>j!==i&&y.startsWith(x)))throw Error('not prefix');}
valid(A);valid(B);
function parse(s,L=A,R=B) {
 let start=0,net=0,seen=0,out=[];
 for(let i=0;i<s.length;i++){
  net+=L[s[i]].length-R[s[i]].length;
  if(seen*net<=-2){out.push({start,end:i,first:seen});start=i+1;net=0;seen=0}
  else if(!seen&&Math.abs(net)>=2)seen=Math.sign(net)
 } return out
}
const wire=JSON.stringify;let cut=0,checks=0,witness=null;
for(let z=0;z<65536;z++){
 const s=Array.from({length:8},(_,i)=>abc[(z>>(2*i))&3]),r=parse(s);
 cut+=Number(r.length>0);
 for(let k=0;k<=8;k++){if(wire(parse(s.slice(0,k)))!==wire(r.filter(x=>x.end<k)))throw Error('prefix');checks++;}
 if(wire(parse(s,B,A))!==wire(r.map(x=>({...x,first:-x.first}))))throw Error('exchange');
 const t=s.slice().sort(),q=parse(t);
 if(!witness&&!!r.length!==!!q.length)witness={s:s.join(''),t:t.join(''),cut:r,sorted:q,bits:abc.map(k=>[k,A[k].length,B[k].length]),cost:[A,B].map(L=>s.reduce((x,k)=>x+L[k].length,0))};
}
if(!witness)throw Error('no ablation');
console.log(wire({cut,checks,witness}));
