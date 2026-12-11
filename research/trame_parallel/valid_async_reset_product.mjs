function step(set,ch,drop) {
 return [...new Set(set.map(x=>ch==='0'?(x+1)%3:(x===drop?0:x)))].sort();
}
function scan(word){
 let a=[0,1,2],b=a.slice(),u=0,v=0;
 for(let i=0;i<word.length;i++){
  a=step(a,word[i],2);b=step(b,word[i],1);
  if(!u&&a.length===1)u=i+1;if(!v&&b.length===1)v=i+1;
  if(u&&v)return {n:i+1,u,v,a:a[0],b:b[0],accept:Math.abs(u-v)>=2&&a[0]!==b[0]};
 }
 return null;
}
function audit(){
const pending=[{a:[0,1,2],b:[0,1,2],age:0,w:''}],seen=new Set(),violations=[],terminals={};
for(let i=0;i<pending.length;i++){
 const {a,b,age,w}=pending[i],key=JSON.stringify([a,b,age]);
 if(seen.has(key))continue;seen.add(key);
 for(const ch of ['0','1']){
  const na=step(a,ch,2),nb=step(b,ch,1),prefix=w+ch;
  const delta=a.length===1||b.length===1?Math.min(age+1,3):0;
  if(na.length===1&&nb.length===1){
   if(delta<2||na[0]===nb[0])violations.push(prefix);
   terminals[JSON.stringify([delta,+ (na[0]===nb[0])])]??=prefix;
  }else pending.push({a:na,b:nb,age:delta,w:prefix});
 }
}
const byLength={},seenBags={};let both=0,three=0,witness=null;
for(let i=0;i<4096;i++){
 const w=i.toString(2).padStart(12,'0'),f=scan(w);
 if(!f)continue;both++;
 const take=Math.abs(f.u-f.v)>=3, row=byLength[f.n]??=[0,0];row[0]++;row[1]+=take;three+=take;
 const prefix=w.slice(0,f.n),key=JSON.stringify([f.n,[...prefix].filter(x=>x==='1').length]);
 const old=seenBags[key];if(old&&old.take!==take)witness??=[old,{prefix,...f,take}];
 seenBags[key]={prefix,...f,take};
}
if(both!==1476)throw Error('control mismatch');
return {reachable:seen.size,terminals,violations,both,three,byLength,witness};
}

console.log(JSON.stringify(audit(),null,2));
