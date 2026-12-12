const sign = [0,1,-1,1,-1,1,-1];
const edge = [-1,0,0,1,1,2,2];
function parse(seq, ttl=3) {
  let last=[null,null,null], out=[];
  seq.forEach((v,t)=>{
    last=last.map(e=>e&&t-e.t<=ttl?e:null);
    if(v) last[edge[v]]={s:sign[v],t};
    if(last.every(e=>e&&e.s===last[0].s)) {
      out.push([t,last[0].s,last.map(e=>e.t)]);
      last=[null,null,null];
    }
  });
  return out;
}
function equal(a,b) {if(JSON.stringify(a)!==JSON.stringify(b)) throw Error(JSON.stringify([a,b]));}
function age(seq) {return [0,1,2].map(j=>seq.length-1-edgeLast(seq,j));}
function edgeLast(seq,j){return seq.map(v=>edge[v]).lastIndexOf(j);}
const A=[2,1,3,5], B=[1,2,3,5];
equal([...A].sort(),[...B].sort());equal(age(A),age(B));
equal(parse(A),[[3,1,[1,2,3]]]);equal(parse(B),[]);
equal(parse([1,0,3,0,5]),[]);equal(parse([1,0,3,0,5],4),[[4,1,[0,2,4]]]);
let synchronous=0, prefix=0, closes=0, consumed=0, flows=0;
for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++){
  if(new Set([a,b,c]).size!==3) continue;
  equal(parse([a>b?1:2,b>c?3:4,c>a?5:6]),[]);
  synchronous++;
}
for(let n=0;n<7**5;n++) {
 const s=Array.from({length:5},(_,i)=>Math.floor(n/7**i)%7), all=parse(s);
 for(let i=0;i<=s.length;i++){
    equal(parse(s.slice(0,i)),all.filter(e=>e[0]<i));prefix++;
 }
 const used=all.flatMap(e=>e[2]);
 equal(new Set(used).size,used.length);
 equal(parse(s,0),[]);
 flows+=Number(all.length>0);
 closes+=all.length;
 consumed+=used.length;
}
equal(parse([1,3,5,5,1,3]),[[2,1,[0,1,2]],[5,1,[4,5,3]]]);
console.log(JSON.stringify({synchronous,prefix,flows,closes,consumed}));
