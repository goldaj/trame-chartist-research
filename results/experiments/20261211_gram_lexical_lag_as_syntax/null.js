// Paired LZ78 boundary clocks, all seven letters of a four-letter alphabet.
function parse(xs) {
 const D=new Set(),ends=[];let u="";
 for(const x of xs){u+=x;const close=!D.has(u);ends.push(close);if(close){D.add(u);u="";}}
 return ends;
}
function compare(w){
 const A=parse(w.map(x=>x>>1)),B=parse(w.map(x=>x&1)),J=parse(w);
 let last=0;
 for(let j=0;j<w.length;j++){
  const type=J[j]&&!A[j]&&!B[j]?1:!J[j]&&A[j]&&B[j]?-1:0;
  if(type){if(last===-type)return [j+1,type];last=type;}
 }
 return [0,0];
}
const rows={};
function run(n,mode){
 const count=mode==="independent"?4**n:2**(n+1), signs=Array.from({length:2},()=>Array(n).fill(0));
 let on=0, joint=0, split=0, lagSum=0, instant=0;
 for(let i=0;i<count;i++){
  const w=mode==="independent"?i.toString(4).padStart(n,"0").split("").map(Number):[];
  if(mode!=="independent"){
    const b=i.toString(2).padStart(n+1,"0").split("").map(Number);
    for(let j=0;j<n;j++)w.push(2*b[j+1]+(mode==="lag"?b[j]:1-b[j+1]));
  }
  for(let j=0;j<n;j++){signs[0][j]+=w[j]>>1;signs[1][j]+=w[j]&1;instant+=+(w[j]===0||w[j]===3);}
  const x=compare(w);
  if(x[0]){on++;joint+=+(x[1]===1);split+=+(x[1]===-1);lagSum+=x[0];}
 }
 if(signs.flat().some(v=>v*2!==count)||on!==joint+split)throw Error("marginal");
 if(mode!=="complement"&&instant*2!==count*n||mode==="complement"&&on)throw Error("control");
 return {n:count,on,joint,split,rate:on/count,avgFirst:on?lagSum/on:null};
}
for(let n=4;n<=8;n++)rows[n]=Object.fromEntries(["independent","lag","complement"].map(k=>[k,run(n,k)]));
console.log(JSON.stringify(rows,null,2));