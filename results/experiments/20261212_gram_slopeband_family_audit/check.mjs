function need(b){if(!b)throw Error('fixture');}
function scan(p,shared){
  let a=0,lo=-Infinity,hi=Infinity,out=[];
  for(let j=1;j<p.length;j++){
    const d=p[j]-p[a],l=(d-1)/(j-a),h=(d+1)/(j-a);
    if(l>hi||h<lo){
      out.push(j);
      a=j-(shared?1:0);
      lo=shared?p[j]-p[a]-1:-Infinity;
      hi=shared?p[j]-p[a]+1:Infinity;
    }else{
      lo=Math.max(lo,l);hi=Math.min(hi,h);
    }
  }
  return out;
}
let r={n:3**8,first_compared:0,first_mismatch:0,suffix_mismatch:0,witness:null};
for(let k=0;k<r.n;k++){
  let b=k,p=[0];
  for(let i=0;i<8;i++){const d=b%3-1;b=Math.floor(b/3);p.push(p.at(-1)+d);}
  const x=scan(p,false),y=scan(p,true);
  r.first_compared+=Number(x.length>0&&y.length>0);
  r.first_mismatch+=Number(x[0]!==y[0]);
  if(x.join(',')!==y.join(',')){
    r.suffix_mismatch++;
    if(!r.witness)r.witness={p,x,y};
  }
}
need(r.first_mismatch===0&&r.first_compared===3344&&r.suffix_mismatch>0);

console.log(JSON.stringify(r));
