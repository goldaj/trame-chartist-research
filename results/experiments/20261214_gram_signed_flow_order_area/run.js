const A=[-2,-1,1,2],P=a=>a.length===0?[[]]:a.flatMap((x,i)=>P(a.filter((_,k)=>k!==i)).map(w=>[x,...w]));
function area(w){let b=0,s=0,z=0;
 for(let x of w)if(x>0){z-=s*x;b+=x;}else{z+=b*(-x);s-=x;}
 return z;
}
function bounds(G){
 let b=0,s=0,c=0,u=0;
 for(let g of G){
   let B=g.reduce((a,x)=>a+Math.max(0,x),0),S=g.reduce((a,x)=>a+Math.max(0,-x),0);
   c+=b*S-s*B;u+=B*S;b+=B;s+=S;
 }
 return [c-u,c+u,b,s];
}
function check(v,m){if(!v)throw Error(m);}
let results={},fixture={};
for(let sizes of [[3,3],[2,2,2]]){
 let counts={words:0,permutations:0,certain_positive:0,certain_negative:0,point_zero:0,ambiguous_nonzero_file_sign:0,opposing_feasible:0};
 for(let i=0;i<4**6;i++){
   let n=i,w=Array.from({length:6},()=>{let x=A[n%4];n=Math.floor(n/4);return x});
   let k=0,G=sizes.map(m=>{let g=w.slice(k,k+m);k+=m;return g;});
   let [lo,hi,b,s]=bounds(G);
   let X=G.reduce((x,g)=>x.flatMap(a=>P(g).map(z=>a.concat(z))),[[]]).map(area);
   check(lo===Math.min(...X)&&hi===Math.max(...X),"tight extrema");
   check(Math.max(Math.abs(lo),Math.abs(hi))<=b*s,"normalization");
   counts.words++;counts.permutations+=X.length;
   counts.certain_positive+=+(lo>0);counts.certain_negative+=+(hi<0);
   counts.point_zero+=+(lo===0&&hi===0);
   counts.ambiguous_nonzero_file_sign+=+(lo<=0&&hi>=0&&area(w)!==0);
   counts.opposing_feasible+=+(lo<0&&hi>0);
   if(!fixture.ties&&lo<0&&hi>0&&area(w)!==0)fixture.ties={G,lo,hi,file:area(w)};
 }
 results[sizes.join("+")]=counts;
}
const rise=[[1],[1],[-1],[-1]],fall=rise.slice().reverse();
check(bounds(rise).join()==="4,4,2,2"&&bounds(fall).join()==="-4,-4,2,2","identical totals");
fixture.equalTotals={rise,fall};
console.log(JSON.stringify({results,fixture},null,2));
