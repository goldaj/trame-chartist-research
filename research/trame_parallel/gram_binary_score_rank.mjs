function rank(v){
 let base=[0,0,0,0,0,0],n=0;
 for(let x of v){while(x){const j=31-Math.clz32(x);if(base[j])x^=base[j];else{base[j]=x;n++;break;}}}
 return n;
}
function layouts(w){
 const z=w.length/3, a=[],b=[];
 for(let i=0;i<3;i++){
  a.push(parseInt(w.slice(z*i,z*(i+1)),2));
  b.push(parseInt([...w].filter((_,j)=>j%3===i).join(''),2));
 }
 return {a,b};
}
function assess(w){
 const {a,b}=layouts(w),r=rank(a),q=rank(b);
 const good=v=>v.every(Boolean)&&new Set(v).size===3;
 return {r,q,qualifies:good(a)&&good(b)&&r!==q};
}
function scan(w){
 for(let n of [12,15]){
  if(n>w.length)break;
  const p=w.slice(0,n),v=assess(p);if(v.qualifies)return {n,p,...v};
 }return null;
}
function audit(){
const counts={closed:0,changed_future:0,flip_inversion:0,squareMismatch:0},rows={},seen={},examples={};
for(let i=0;i<512;i++){const {r,q}=assess(i.toString(2).padStart(9,'0'));counts.squareMismatch+=r!==q;}
for(let i=0;i<32768;i++){
 const w=i.toString(2).padStart(15,'0'),f=scan(w);
 if(f){
  counts.closed++;counts.changed_future+=JSON.stringify(f)!==JSON.stringify(scan(f.p));
  rows[f.n]=(rows[f.n]||0)+1;
 }
 const g=scan([...w].map(c=>c==='0'?'1':'0').join(''));
 counts.flip_inversion+=+(f?.n!==g?.n||f?.r!==g?.r||f?.q!==g?.q);
 const first=w.slice(0,12),r=assess(first), k=[...first].filter(c=>c==='1').length;
 const old=seen[k];if(old&&old.qualifies!==r.qualifies)examples.sameBag??=[old,{p:first,...r}];seen[k]={p:first,...r};
}
return {counts,rows,examples};
}

console.log(JSON.stringify(audit(),null,2));
