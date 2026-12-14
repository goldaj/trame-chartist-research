const A=[-1,0,1];
function first(w,k){
 let run=0,last=0;
 for(let i=0;i<w.length;i++){
   let x=w[i];run=x?(x===last?run+1:1):0;last=x;
   if(run===k){let v=w.slice(0,i+1);return {w:v,k,n:i+1,s:x,net:v.reduce((a,b)=>a+b)};}
 }return null;
}
function check(v,s){if(!v)throw Error(s);}
let result={};
for(let [k,max] of [[2,7],[3,8],[4,10]]){
 let row={max,words:0,cancel:null,oppose:null};
 for(let n=1;n<=max;n++)for(let i=0;i<3**n;i++){
  let j=i,w=Array.from({length:n},()=>{let x=A[j%3];j=Math.floor(j/3);return x});
  row.words++;let z=first(w,k),v=first(w.map(x=>-x),k);
  check(!z?!v:v.n===z.n&&v.s===-z.s&&v.net===-z.net,"symmetry");
  if(z?.net===0&&!row.cancel)row.cancel=z;
  if(z&&z.net*z.s<0&&!row.oppose)row.oppose=z;
 }
 check(row.cancel?.n===2*k+1&&row.oppose?.n===(k===2?7:2*k+2),"minimum");
 result[k]=row;
}
console.log(JSON.stringify(result,null,2));
