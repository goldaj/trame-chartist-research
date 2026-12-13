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

function short(rows){
 const first=[0,0,0];
 for(let i=0;i<rows.length;i++){
  for(let j=0;j<3;j++){
    const m=rows[i][j];if(m===7)continue;
    if(m!==3&&m!==5&&m!==6)return 0;
    if(first[j]&&first[j]!==m)return 0;
    first[j]=m;
  }
  if(first.every(Boolean))return new Set(first).size===3?i+1:0;
 }
 return 0;
}
const metrics={words:7**6,triples:0,late:0,late_universal:{},first_two_state_all:0,extensions:0};
for(let w=0;w<metrics.words;w++){
 let k=w;const rows=Array.from({length:2},()=>Array.from({length:3},()=>{const z=k%7;k=Math.floor(k/7);return z+1;}));
 const p=parse(rows),q=short(rows);
 A(q===(p[1]===3?p[0]:0));
 if(rows[0].every(s=>[3,5,6].includes(s))){
   A(q<=1);metrics.first_two_state_all++;
 }
 if(q){
   metrics.triples++;
   if(q>1){
      metrics.late++;
      const n=rows[0].filter(s=>s===7).length;
      A(n>0);metrics.late_universal[n]=(metrics.late_universal[n]||0)+1;
   }
 }
 if(w%37===0){
   const rr=rows.concat([[1+w%7,1+((w>>3)%7),1+((w>>6)%7)],[7,7,7]]);
   const a=parse(rr);
   A(short(rr)===(a[1]===3?a[0]:0));
   metrics.extensions++;
 }
}
console.log(JSON.stringify(metrics,null,2));