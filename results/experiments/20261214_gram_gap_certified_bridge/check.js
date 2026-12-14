function tokens(s,mode='cert'){
 let l=0,h=0,st=0,gap=0,out=[];
 for(let i=0;i<s.length;i++){
  const q=s[i];
  if(q===null){
   gap++;
   if(mode==='reset'||gap>2){l=h=0;st=i+1;}
   else if(mode==='cert'){l--;h++;}
   continue;
  }
  gap=0;l+=q;h+=q;
  const w=l>=3?1:h<=-3?-1:0;
  if(w){out.push({st,i,sign:w,l,h});l=h=0;st=i+1}
 }
 return out;
}
const a=[-1,1,null];const key=JSON.stringify;let checks=0,cert=0,reset=0,naive=0,faults=0,witness=null;
function signs(s,t){
 let v=new Set([0]);
 for(let i=t.st;i<=t.i;i++){
  const a=s[i]===null?[-1,1]:[s[i]];
  v=new Set([...v].flatMap(x=>a.map(y=>x+y)));
 }
 return [...v].every(x=>x*t.sign>=3);
}
for(let j=0;j<19683;j++){
 const s=Array.from({length:9},(_,i)=>a[Math.floor(j/3**i)%3]),c=tokens(s),r=tokens(s,'reset'),n=tokens(s,'zero');
 for(let i=0;i<=s.length;i++){if(key(tokens(s.slice(0,i)))!==key(c.filter(x=>x.i<i)))throw Error('prefix');checks++;}
 if(c.some(x=>!signs(s,x)))throw Error('bad certificate');
 if(c.some(x=>s.slice(x.st,x.i+1).some((y,i,A)=>y===null&&A[i+1]===null&&A[i+2]===null)))throw Error('too long gap');
 cert+=c.length;reset+=r.length;naive+=n.length;faults+=n.filter(x=>!signs(s,x)).length;
 if(!witness&&c.length&&!r.length)witness={s,c,r,n};
}
console.log(key({checks,cert,reset,naive,faults,witness}));

