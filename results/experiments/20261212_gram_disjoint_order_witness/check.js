function proofs(v){
 let inc=[],dec=[];
 for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++)for(let k=j+1;k<v.length;k++){
  const m=(1<<i)|(1<<j)|(1<<k);
  if(v[i]<v[j]&&v[j]<v[k])inc.push(m);
  if(v[i]>v[j]&&v[j]>v[k])dec.push(m);
 }
 return [inc,dec];
}
function match(v,disjoint){
 const [a,b]=proofs(v);
 return disjoint?a.some(x=>b.some(y=>!(x&y))):!!(a.length&&b.length);
}
function parse(s,disjoint=true){
 let v=[],out=[];
 s.forEach((value,i)=>{
   if(value===null){v=[];return;}
   v.push(value);
   const p=match(v,disjoint);
   if(p||v.length===10){out.push([i,v.length,p?'close':'expire']);v=[];}
 });
 return out;
}
function eq(a,b){if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify([a,b]));}
function *perm(s,p=[]){
 if(s.length===0){yield p;return;}
 for(let i=0;i<s.length;i++)yield*perm(s.filter((_,k)=>k!==i),p.concat(s[i]));
}
const arr=new Map;let fixture=null,ns=0,nw=0,permutations=0;
for(const v of perm([0,1,2,3,4,5,6])){
 permutations++;
 const weak=match(v,false),strong=match(v,true);
 if(!weak)continue;
 nw++;ns+=Number(strong);
 const key=JSON.stringify([v[0],v[6],v.slice(1).map((w,k)=>Math.sign(w-v[k]))]);
 const found=arr.get(key);
 if(found&&found[0]!==strong&&!fixture)fixture=[found[1],v];
 if(!found)arr.set(key,[strong,v]);
}
if(!fixture)throw Error('no fixture');
eq(parse(Array(10).fill(1)),[[9,10,'expire']]);
eq(parse([...fixture[0].slice(0,4),null,...fixture[0].slice(4)]),[]);
let n=0,weak=0,strong=0,prefix=0;
for(let m=0;m<4**7;m++){
 const v=Array.from({length:7},(_,i)=>Math.floor(m/4**i)%4);
 const p=parse(v);n++;strong+=Number(p.length>0);weak+=Number(parse(v,false).length>0);
 eq(parse(v.map(x=>Math.exp(x))),p);
 for(let i=0;i<=v.length;i++){eq(parse(v.slice(0,i)),p.filter(r=>r[0]<i));prefix++;}
}
console.log(JSON.stringify({permutations,nw,ns,fixture,parses:fixture.map(v=>[parse(v),parse(v,false)]),n,weak,strong,prefix}));
