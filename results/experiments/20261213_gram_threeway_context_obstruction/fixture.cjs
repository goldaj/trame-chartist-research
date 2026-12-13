const A=x=>{if(!x)throw Error("fixture");};
function hull(m){return m===5?7:m;}
function parse(rows,h=false) {
 const z=[7,7,7];
 for(let i=0;i<rows.length;i++){
   for(let j=0;j<3;j++)z[j]&=h?hull(rows[i][j]):rows[i][j];
   if(z.includes(0))return [i+1,1];
   if(!(z[0]&z[1])||!(z[0]&z[2])||!(z[1]&z[2]))return [i+1,2];
   if(!(z[0]&z[1]&z[2])){
      A(z.slice().sort((a,b)=>a-b).join()==="3,5,6");
      return [i+1,3];
   }
 }
 return [0,0];
}
function oracle(rows){
 const labels=[1,2,4];
 const can=(js,p)=>labels.some(d=>js.every(j=>rows.slice(0,p).every(r=>(r[j]&d)!==0)));
 for(let p=1;p<=rows.length;p++){
   for(const [kind,sets] of [[1,[[0],[1],[2]]],[2,[[0,1],[0,2],[1,2]]],[3,[[0,1,2]]]]){
     if(sets.some(j=>!can(j,p)))return [p,kind];
   }
 }
 return [0,0];
}
A(parse([[3,6,5]]).join()==="1,3"&&parse([[3,6,6]]).join()==="0,0");
A(parse([[3,6,5]],true).join()==="0,0");
const r={words:7**6,prefix_checks:0,types:{},triple_convex_result:{},triple_unresolved_after_hull:0};
for(let w=0;w<r.words;w++){
 let k=w;const rows=Array.from({length:2},()=>Array.from({length:3},()=>{const z=k%7;k=Math.floor(k/7);return z+1;}));
 const p=parse(rows),q=parse(rows.map(a=>[a[2],a[0],a[1]]));
 A(p.join()===q.join());
 for(let n=1;n<=2;n++){
  const t=rows.slice(0,n),v=parse(t);
  A(v.join()===oracle(t).join()&&v.join()===(p[0]&&p[0]<=n?p.join():"0,0"));r.prefix_checks++;
 }
 const tag=p.join();r.types[tag]=(r.types[tag]||0)+1;
 const c=parse(rows,true);A(c[1]!==3);
 if(p[1]===3){
   r.triple_convex_result[c[1]]=(r.triple_convex_result[c[1]]||0)+1;
   r.triple_unresolved_after_hull+=Number(parse(rows.slice(0,p[0]),true)[1]===0);
 }
}
console.log(JSON.stringify(r,null,2));