const ck=x=>{if(!x)throw Error("bad invariant")}; const L=["a","A","b","B"];
const V={a:[1,0],A:[-1,0],b:[0,1],B:[0,-1]};
const inv={a:"A",A:"a",b:"B",B:"b"};
function abc(word){let x=0,y=0,area=0;for(const c of word){const [i,j]=V[c];area+=x*j-y*i;x+=i;y+=j;}return [x,y,area]}
function reduce(word){const s=[];for(const c of word){if(s.at(-1)===inv[c])s.pop();else s.push(c)}return s}
function parse(path){
 const tokens=[];let word=[];let x=0,y=0,a=0;
 for(const [t,c] of [...path].entries()){
   word.push(c);const [i,j]=V[c];a+=x*j-y*i;x+=i;y+=j;
   if((x===0&&y===0)||word.length===20){
      const residual=reduce(word);
      ck(JSON.stringify(abc(residual))===JSON.stringify([x,y,a]));
      tokens.push([t,word.length,a,residual.length,x===0&&y===0]);
      word=[];x=0;y=0;a=0;
   }
 }
 return tokens;
}
const p="aaaa"+"aabABAb aBA".replaceAll(" ","")+"AAAA", q="aaaaaaabbBBAAAAAAA";
const a=parse(p),b=parse(q);
ck(p.length===18&&q.length===18&&[...p].sort().join()===[...q].sort().join());
ck(a.length===1&&b.length===1&&a[0][2]===0&&b[0][2]===0&&a[0][3]>0&&b[0][3]===0);
let words=0,checks=0,closures=0;const collisions=new Map();
function go(w){
 if(w.length<8){for(const v of L)go(w+v);return;}
 words++;
 const z=parse(w);
 for(let i=1;i<=w.length;i++){
   ck(JSON.stringify(z.filter(x=>x[0]<i))===JSON.stringify(parse(w.slice(0,i))));
   checks++;
 }
 for(const [k,n,area,remaining,closed] of z){
   if(!closed)continue;closures++;
   const s=w.slice(k-n+1,k+1),key=[n,area,[...s].sort().join()].join(":");
   if(!collisions.has(key))collisions.set(key,new Set());
   collisions.get(key).add(remaining);
 }
}
go("");
console.log(JSON.stringify({fixture:{n:p.length,residues:[a[0][3],b[0][3]],area:a[0][2]},
  words,checks,closures,groups:collisions.size,ambiguous:[...collisions.values()].filter(s=>s.size>1).length}));
