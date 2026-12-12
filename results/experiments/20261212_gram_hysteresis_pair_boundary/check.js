function parse(rows,D=1,ttl=3) {
 let last=[null,null,null],out=[];
 for(let t=0;t<rows.length;t++){
    const r=rows[t];
    if(!r||r.some(x=>!Number.isFinite(x))){last=[null,null,null];continue;}
    const d=[r[0]-r[1],r[1]-r[2],r[2]-r[0]];
    last=last.map((e,k)=>Math.abs(d[k])>D?[Math.sign(d[k]),t]:e&&t-e[1]<=ttl?e:null);
    if(last.every(e=>e&&e[0]===last[0][0])){
       out.push([t,last[0][0],last.map(e=>e[1])]);
       last=[null,null,null];
    }
 }
 return out;
}
function equal(x,y){if(JSON.stringify(x)!==JSON.stringify(y))throw Error(JSON.stringify([x,y]));}
const A=[2,0,1], B=[1,2,0], C=[0,1,2], q=[0,0,0];
equal(parse([A,B,C]),[[2,1,[0,1,2]]]);
equal(parse([A,B,null,C]),[]);
equal(parse([A,q,q,B,C]),[]);
const alphabet=[A,B,C,[0,2,1],[1,0,2],[2,1,0],q];
let prefixes=0,closures=0;
for(let n=0;n<7**5;n++){
    const s=Array.from({length:5},(_,i)=>alphabet[Math.floor(n/7**i)%7]);
    const all=parse(s);
    equal(parse(s,1,0),[]);
    equal(parse(s,0),[]);
    equal(parse(s.map((r,t)=>r.map(x=>7*x+5*t)),7),all);
    const used=all.flatMap(x=>x[2]);
    equal([...new Set(used)].length,used.length);
    for(let i=0;i<=s.length;i++){
       equal(parse(s.slice(0,i)),all.filter(e=>e[0]<i));prefixes++;
    }
    closures+=all.length;
}
console.log(JSON.stringify({streams:7**5,prefixes,closures}));
