const A=x=>{if(!x)throw Error("fixture");};
function c(m){return (m&3)|(m&12?4:0);}
function f(rows,sm=15){
 const x=[sm,sm,sm];
 for(let i=0;i<rows.length;i++){
  for(let j=0;j<3;j++) x[j]&=rows[i][j];
  if(x.includes(0))return [i+1,1];
  if(!(x[0]&x[1])||!(x[0]&x[2])||!(x[1]&x[2]))return [i+1,2];
  if(!(x[0]&x[1]&x[2]))return [i+1,3];
 }
 return [0,0];
}
function oracle(r,states){
 for(let k=1;k<=r.length;k++){
  const parts=[[[0],[1],[2]],[[0,1],[0,2],[1,2]],[[0,1,2]]];
  for(let i=0;i<3;i++){
   if(parts[i].some(S=>!states.some(t=>S.every(j=>r.slice(0,k).every(row=>row[j]&t)))))return [k,i+1];
  }
 }
 return [0,0];
}
const a=[[7,14,13],[11,14,13]];
A(f(a).join()==="2,3"&&f(a.map(x=>x.map(c)),7).join()==="0,0");
const r={words:4**6,checks:0,fine:{},coarse:{},late_fine_replacement:{},late_noise:0};
for(let w=0;w<r.words;w++){
 let k=w;const a=Array.from({length:2},()=>Array.from({length:3},()=>{const z=k%4;k=Math.floor(k/4);return 15^(1<<z);}));
 const q=a.map(x=>x.map(c)); const z=f(a),zz=f(q,7);
 for(let i=1;i<=2;i++){
  A(f(a.slice(0,i)).join()===oracle(a.slice(0,i),[1,2,4,8]).join());
  A(f(q.slice(0,i),7).join()===oracle(q.slice(0,i),[1,2,4]).join());
  r.checks+=2;
 }
 A(z.join()===f(a.map(x=>[x[1],x[2],x[0]])).join());
 r.fine[z]=(r.fine[z]||0)+1;r.coarse[zz]=(r.coarse[zz]||0)+1;
 if(z.join()==="2,3"){
    A(a[0].every(x=>x!==15));
    r.late_fine_replacement[zz]=(r.late_fine_replacement[zz]||0)+1;
    if(zz[0]&&zz[0]<z[0])r.late_noise++;
 }
}
console.log(JSON.stringify(r,null,2));
