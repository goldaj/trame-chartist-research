function unique(xs){return [...new Set(xs.map(x=>JSON.stringify(x)))].sort().map(JSON.parse);}
function states(x,y,lo,hi){
 const q=[lo,hi,...[-x,-y].filter(z=>lo<=z&&z<=hi)].sort((a,b)=>a-b);
 const s=q.concat(q.slice(1).map((v,i)=>(v+q[i])/2));
 return unique(s.map(s=>[Math.sign(x+s),Math.sign(y+s)]));
}
function product(ps){
 const a=new Set(ps.map(p=>p[0])),b=new Set(ps.map(p=>p[1]));
 return unique([...a].flatMap(x=>[...b].map(y=>[x,y])));
}
function rank(v){return v.some((a,i)=>v.slice(0,i).some(b=>a[0]*b[1]!==a[1]*b[0]));}
function separate(a,b){
 return a.every(p=>b.every(q=>rank([...p,...q].map(x=>[x,1]))));
}
function eq(a,b){if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify([a,b]));}
const a=states(0,1,-1,1),b=states(-1,0,-1,1);
eq(a,[[-1,0],[-1,1],[0,1],[1,1]]);eq(b,[[-1,-1],[-1,0],[-1,1],[0,1]]);
eq(separate(a,b),true);
eq(separate(product(a),product(b)),false);
eq(rank([[1,0],[0,1]]),true);
let strict=0,n=0;
for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++)for(let l=-2;l<=2;l++)for(let h=l;h<=2;h++){
 const obs=states(x,y,l,h);
 const brute=unique(Array.from({length:2*(h-l)+1},(_,i)=>[Math.sign(x+l+i/2),Math.sign(y+l+i/2)]));
 eq(obs,brute);
 const zz=product(obs);
 eq(true,obs.every(z=>zz.some(v=>JSON.stringify(z)===JSON.stringify(v))));
 strict+=Number(zz.length>obs.length);n++;
}
console.log(JSON.stringify({n,strict,a,b}));
