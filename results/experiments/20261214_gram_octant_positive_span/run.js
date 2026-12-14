const ray=[[1,0],[1,1],[0,1],[-1,1],[-1,0],[-1,-1],[0,-1],[1,-1]];
const range=n=>Array.from({length:n},(_,i)=>i);
const indices=m=>range(8).filter(i=>(m>>i)&1);
function gap(m){const x=indices(m);return x.length>0&&Math.max(...x.map((u,i)=>(x[i+1]??(x[0]+8))-u))<4}
function support(m){const x=indices(m);if(!x.length)return false;
 return !x.some(i=>{const [a,b]=ray[i],z=x.map(j=>a*ray[j][1]-b*ray[j][0]);return z.every(q=>q>=0)||z.every(q=>q<=0);});
}
function extrema(m){const x=indices(m);return [0,1].every(k=>x.some(i=>ray[i][k]>0)&&x.some(i=>ray[i][k]<0));}
function parse(w,hit){let m=0,out=[];w.forEach((v,i)=>{if(v<8)m|=1<<v;if(hit(m)){out.push(i+1);m=0;}});return out;}
const equal=(a,b)=>a.join()===b.join();
const check=(x,s)=>{if(!x)throw Error(s)};
const out={supports:256,closed_supports:0,extrema_only_supports:0,words:0,different_words:0,closure_total:0,extrema_total:0,axis_only_first:0,gap_only_first:0,gap_later:0,extrema_later:0};
for(let m=0;m<256;m++){
 check(gap(m)===support(m),"geometry equivalence");
 check(!gap(m)||extrema(m),"necessary extrema");
 out.closed_supports+=+gap(m);out.extrema_only_supports+=+(extrema(m)&&!gap(m));
}
for(let n=0;n<9**5;n++){
 let k=n,w=range(5).map(()=>{let u=k%9;k=Math.floor(k/9);return u;});
 let x=parse(w,gap),y=parse(w,extrema);out.words++;out.different_words+=+!equal(x,y);
 out.closure_total+=x.length;out.extrema_total+=y.length;
 out.axis_only_first+=+(!x.length&&!!y.length);out.gap_only_first+=+(!y.length&&!!x.length);
 out.gap_later+=+(x.length&&y.length&&x[0]>y[0]);out.extrema_later+=+(x.length&&y.length&&y[0]>x[0]);
 check(equal(x,parse(w,support)),"alternative certificate");
 check(equal(x,parse(w.map(i=>i===8?8:(i+1)%8),gap)),"rotation");
 for(let j=1;j<=w.length;j++)check(equal(x.filter(v=>v<=j),parse(w.slice(0,j),gap)),"prefix");
}
let a=[1,3,7],b=[0,2,5,0],c=[0,2,0,5];
check(!parse(a,gap).length&&parse(a,extrema)[0]===3,"axis false positive");
check(parse(b,gap)[0]===3&&parse(c,gap)[0]===4,"same content");
console.log(JSON.stringify({counts:out,fixtures:{axis_not_closed:a,equal_histogram:[b,c]}},null,2));
