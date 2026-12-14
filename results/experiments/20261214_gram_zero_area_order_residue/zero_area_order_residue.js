const assert = (ok) => {if (!ok) throw Error("fixture");};
const dx=[1,-1,0,0],dy=[0,0,1,-1],M="RLUD";
function classify(w) {
  let x=0,y=0,a=0,S=[];
  for(let i=0;i<w.length;i++){
    const j=w[i];
    a+=x*dy[j]-y*dx[j];
    x+=dx[j];y+=dy[j];
    if(S.length&&(S.at(-1)^1)===j) S.pop();else S.push(j);
    if(!x&&!y)return {n:i+1,a,yes:a===0&&S.length>0};
  } return null;
}
function main() {
  let sample=null,sameBigram=null, first=null, one={}, sampleLength=null;
  for(let n=2;n<=10;n+=2){
    let primitive=0,zero=0,residue=0,turning=0, G=new Map(), H=new Map();
    function visit(w,x,y) {
      if(w.length===n) {
        if(x||y)return;
        primitive++;
        const {a,yes}=classify(w);
        if(a)return;
        zero++;residue+=Number(yes);
        turning+=Number(w.some((j,i)=>i>0&&(j>>1)!==(w[i-1]>>1)));
        assert(classify(w.concat([0,2,1])).yes===yes && classify(w.concat([0,2,1])).n===n);
        assert(classify(w.map(j=>j^2)).yes===yes && classify(w.map(j=>j^2)).n===n);
        const h=[0,0,0,0];const b=Array(16).fill(0);
        w.forEach((v,i)=>{h[v]++;if(i)b[4*w[i-1]+v]++;});
        const key=[...h,w[0],w.at(-1)].join(",");
        const word=w.map(j=>M[j]).join("");
        for(const [map,k,lab] of [[G,key,0],[H,key+":"+b.join(","),1]]){
          const C=map.get(k)||[null,null];C[+yes]=word;map.set(k,C);
          if(C.every(Boolean)&&lab===0&&!sample){sample=[...C];sampleLength=n;}
          if(C.every(Boolean)&&lab===1&&!sameBigram){sameBigram=[...C];}
        }
        if(yes&&!first)first=word;
        return;
      }
      if(w.length&&x===0&&y===0)return;
      if(Math.abs(x)+Math.abs(y)>n-w.length)return;
      for(let j=0;j<4;j++)visit([...w,j],x+dx[j],y+dy[j]);
    }
    visit([],0,0);
    one[n]={primitive,zero,residue,turning,mixed:[G,H].map(g=>[...g.values()].filter(c=>c.every(Boolean)).length)};
  }
  assert(classify([2,1,3,1,2,0,3,0]).yes);
  return {one,first,sample,sampleLength,sameBigram};
}
console.log(JSON.stringify(main(),null,2));