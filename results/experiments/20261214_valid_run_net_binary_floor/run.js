const A=[-1,1];
function first(w,k){
 let run=0,last=0;
 for(let i=0;i<w.length;i++){
   let x=w[i];run=x===last?run+1:1;last=x;
   if(run===k){let v=w.slice(0,i+1);return {w:v,k,n:i+1,s:x,net:v.reduce((a,b)=>a+b)};}
 }return null;
}
function check(v,s){if(!v)throw Error(s);}
let result={};
for(let k of [2,3,4]){
 let row={max:14,words:0,cancel:null,oppose:null};
 for(let n=1;n<=14;n++)for(let i=0;i<2**n;i++){
  let w=Array.from({length:n},(_,j)=>A[(i>>j)&1]);
  row.words++;let z=first(w,k),v=first(w.map(x=>-x),k);
  check(!z?!v:v.n===z.n&&v.s===-z.s&&v.net===-z.net,"symmetry");
  if(z?.net===0&&!row.cancel)row.cancel=z;
  if(z&&z.net*z.s<0&&!row.oppose)row.oppose=z;
 }
 if(k===2)check(!row.cancel&&!row.oppose,"no binary divergence for series two");
 else check(row.cancel?.n===2*k+2&&row.oppose?.n===2*k+1+2*Math.ceil(2/(k-2)),"bound");
 result[k]=row;
}
console.log(JSON.stringify(result,null,2));
