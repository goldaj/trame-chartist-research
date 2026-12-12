function parse(s){
 let f=null,out=[];
 for(let i=0;i<s.length;i++){
  const a=s[i];
  if(a==="X"){f=null;continue;}
  if(!f){if("AB".includes(a))f={start:i,first:a,A:+(a==="A"),B:+(a==="B")};continue;}
  if(a==="A"||a==="B")f[a]++;
  if(a==="C"&&f.A&&f.B)out.push([i,i-f.start+1,f.A,f.B,f.first]);
  if(a==="C"||i-f.start===3)f=null;
 }
 return out;
}
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
if(!eq(parse("ABNC"),[[3,4,1,1,"A"]]))throw Error("close fourth");
if(!eq(parse("BANC"),[[3,4,1,1,"B"]]))throw Error("order");
if(parse("ABNNC").length||parse("AXBNC").length||parse("ACBC").length)throw Error("gap, expiry, or early C");
function all(s,n){
 if(n===0){yieldNotGenerator(s);return;}
 for(const a of "ABCNX")all(s+a,n-1);
}
let n=0,withWord=0,total=0;const aliases=new Map();
function yieldNotGenerator(s){
 n++;const z=parse(s);withWord+=+(z.length>0);total+=z.length;
 for(let k=0;k<=s.length;k++)if(!eq(parse(s.slice(0,k)),z.filter(e=>e[0]<k)))throw Error("prefix");
 for(const [i,d,a,b,f] of z){
  const key=[d,a,b].join();
  aliases.set(key,(aliases.get(key)??0)|(f==="A"?1:2));
 }
}
all("",7);
console.log(JSON.stringify({n,withWord,total,bags:aliases.size,ambiguous:[...aliases.values()].filter(x=>x===3).length}));
