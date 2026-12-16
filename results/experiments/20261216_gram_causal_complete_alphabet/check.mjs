// node check.mjs
function* w(n,c=[0,0,0],s=""){
 if(s.length===3*n){yield s;return;}
 for(let i=0;i<3;i++)if(c[i]<n){c[i]++;yield* w(n,c,s+i);c[i]--;}
}
function run(s){
 let mask=0,st=0;
 const closed=[];
 for(let i=0;i<s.length;i++){
  mask|=1<<Number(s[i]);
  if(mask===7){closed.push({i,d:i-st+1,word:s.slice(st,i+1)});st=i+1;mask=0;}
 }
 return {closed,left:s.length-st};
}
function opt(s){
 const f=new Int32Array(s.length+1);
 for(let i=s.length-1;i>=0;i--){
  f[i]=f[i+1];let mask=0;
  for(let j=i;j<s.length;j++){
   mask|=1<<Number(s[j]);
   if(mask===7)f[i]=Math.max(f[i],1+f[j+1]);
  }
 }
 return f[0];
}
function fixed(s,k){
 let n=0;
 for(let i=0;i+k<=s.length;i+=k)if(new Set(s.slice(i,i+k)).size===3)n++;
 return n;
}
const checks=[];
for(let n of [3,4]){
 const a={n,words:0,prefix_checks:0,total_greedy:0,total_fixed3:0,total_fixed4:0,beats_fixed3:0,beats_fixed4:0,open:0,lengths:{},collision:null};
 const examples=new Map();
 for(const s of w(n)){
  a.words++;const {closed,left}=run(s);
  a.total_greedy+=closed.length;
  const f3=fixed(s,3),f4=fixed(s,4);
  a.total_fixed3+=f3;a.total_fixed4+=f4;
  a.beats_fixed3+=closed.length>f3;a.beats_fixed4+=closed.length>f4;
  a.open+=left>0;
  if(closed.length!==opt(s)||closed.length<Math.max(f3,f4))throw Error("incomplete oracle check");
  for(let i=0;i<=s.length;i++){
   if(JSON.stringify(run(s.slice(0,i)).closed)!==JSON.stringify(closed.filter(x=>x.i<i)))throw Error("retroactive");
   a.prefix_checks++;
  }
  for(const z of closed)a.lengths[z.d]=(a.lengths[z.d]??0)+1;
  const key=s[0]+s.at(-1),d=closed.map(o=>o.d).join();
  if(examples.has(key)&&examples.get(key).d!==d&&!a.collision)a.collision=[examples.get(key),{s,d}];
  else examples.set(key,{s,d});
 }
 checks.push(a);
}
console.log(JSON.stringify(checks,null,2));
