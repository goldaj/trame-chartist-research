function proper(w){
 const h=[0],s=[0],last=new Map([[0,0]]);let any=0,raw=0,strict=null;
 for(let i=1;i<=w.length;i++){
  const x=h.at(-1)+w[i-1];h.push(x);
  const a=last.get(x);
  if(a!==undefined){if(!any)any=i;const body=h.slice(a+1,i);if(!raw&&new Set(body).size>=2)raw=i;}
  const j=s.indexOf(x);
  if(j<0)s.push(x);
  else{
   const suffix=s.splice(j+1);
   if(!strict&&suffix.length>=2){
    const sum=(v)=>Math.sign(v.reduce((a,b)=>a+b-x,0));
    strict={i,sign:sum(suffix),raw:sum(h.slice(a+1,i)),last:Math.sign(w[i-1]),length:i-a};
   }
  }
  last.set(x,i);
 }
 return {strict,any,raw};
}
const g=[-2,-1,1,2],n=4**8,B=new Map();let closed=0,raw=0,any=0,different=0,content=0,opp=0,lastopp=0,collision=null,prefix=0,unitRaw=0;
for(let key=0;key<n;key++){
 let j=key;const w=Array.from({length:8},()=>{const v=g[j%4];j>>=2;return v});
 const a=proper(w),q=a.strict,r=proper(w.map(x=>-x)),u=proper(w.map(Math.sign));if(u.strict)throw Error('unit step');unitRaw+=!!u.raw;
 if((q?.i??0)!==(r.strict?.i??0)||q&&q.sign!==-r.strict.sign)throw Error('mirror');
 closed+=!!q;raw+=!!a.raw;any+=!!a.any;
 if(q){different+=q.i!==a.raw;content+=q.sign!==q.raw;opp+=q.sign*q.raw<0;lastopp+=q.sign*q.last<0;}
 const k=w.slice().sort((a,b)=>a-b).join(',');if(!B.has(k))B.set(k,{w,a});else if(!collision){const v=B.get(k);if(!!v.a.strict!==!!q)collision={v,w,a}}
 for(let i=1;i<=8;i++){const c=proper(w.slice(0,i));if(JSON.stringify(c.strict)!==JSON.stringify(q&&q.i<=i?q:null))throw Error('prefix');prefix++}
}
console.log(JSON.stringify({n,closed,raw,any,different,content,opp,lastopp,collision,prefix,unitRaw}));