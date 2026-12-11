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
function pop(x){let n=0;while(x){x&=x-1;n++;}return n;}
function audit(){
const counts={closed:0,annihilationMismatch:0},rows={},seen={},examples={};
for(let i=0;i<32768;i++){
 const w=i.toString(2).padStart(15,'0'),f=scan(w);
 if(!f)continue;
 const {a,b}=layouts(f.p);
 const pa=pop(a[0]^a[1]^a[2]),pb=pop(b[0]^b[1]^b[2]),r=Math.max(pa,pb);
 if((f.r===2)!==(pa===0)||(f.q===2)!==(pb===0))counts.annihilationMismatch++;
 counts.closed++;rows[r]=(rows[r]||0)+1;
 const md=x=>Math.min(pop(x[0]^x[1]),pop(x[0]^x[2]),pop(x[1]^x[2]));
 const span=x=>Math.max(...x.map(pop))-Math.min(...x.map(pop));
 const key=JSON.stringify([f.n,f.r,f.q,[...f.p].filter(x=>x==='1').length,md(a)-md(b),span(a)-span(b)]);
 const prev=seen[key];
 if(prev&&prev.r!==r)examples.sameContext??=[prev,{p:f.p,r,key,pa,pb}];
 seen[key]={p:f.p,r,key,pa,pb};
}
if(counts.closed!==2998)throw Error('wrong closure');
return {counts,rows,examples};
}

console.log(JSON.stringify(audit(),null,2));
