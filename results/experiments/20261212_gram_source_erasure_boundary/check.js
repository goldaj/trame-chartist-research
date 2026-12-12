const basis=[[1,0],[0,1],[1,1]];
const det=(a,b)=>a[0]*b[1]-a[1]*b[0];
function rank2(rows,drop=-1){
 const v=rows.filter(e=>e[0]!==drop).map(e=>e[1]);
 return v.some((a,i)=>v.slice(0,i).some(b=>det(a,b)!==0));
}
function robust(rows){return [0,1,2].every(k=>rank2(rows,k))}
function parse(obs,mode=robust){
 let rows=[], out=[];
 obs.forEach((v,t)=>{
   if(!v){rows=[];return;}
   rows.push(v);
   if(mode(rows)||rows.length===8){
     out.push([t,rows.length,mode(rows)?'robust':'expired']);
     rows=[];
   }
 });
 return out;
}
function equal(x,y){if(JSON.stringify(x)!==JSON.stringify(y))throw Error(JSON.stringify([x,y]));}
const [x,y,d]=basis;
const A=[[0,x],[0,d],[1,y],[2,d]],B=[[0,x],[0,y],[1,d],[2,d]];
equal(A.map(v=>v[0]),B.map(v=>v[0]));
equal(A.map(v=>v[1].join('')).sort(),B.map(v=>v[1].join('')).sort());
equal(parse(A),[[3,4,'robust']]);equal(parse(B),[]);
equal(parse([...B,B[0],B[1],B[1],B[0]]),[[7,8,'expired']]);
equal(parse([...A.slice(0,3),null,A[3]]),[]);
equal(parse([...A,...A]),[[3,4,'robust'],[7,4,'robust']]);
equal(parse(A.concat([A[3],A[3]])),[[3,4,'robust']]);
let frob=0, frank=0, prefixes=0,h={},q={};
for(let n=0;n<9**5;n++){
    const s=Array.from({length:5},(_,i)=>{const a=Math.floor(n/9**i)%9;return [a%3,basis[Math.floor(a/3)]]});
    const p=parse(s),w=parse(s,r=>rank2(r));
    equal(parse(s.map(([j,[a,b]])=>[j,[2*a+b,a+b]])),p);
    frob+=Number(p.length!==0);frank+=Number(w.length!==0);
    for(const z of p)h[z[1]]=(h[z[1]]||0)+1;
    for(const z of w)q[z[1]]=(q[z[1]]||0)+1;
    for(let i=0;i<=s.length;i++){
      equal(parse(s.slice(0,i)),p.filter(([j])=>j<i));prefixes++;
    }
}
console.log(JSON.stringify({streams:9**5,frob,frank,prefixes,robust_lengths:h,rank_lengths:q}));
