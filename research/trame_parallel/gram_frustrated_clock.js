function audit(){
  const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a;};
  const bounds=[24,31,32,48,64,96];
  const out={bySpan:Object.fromEntries(bounds.map(w=>[w,{n:0,primitive:0,frustrated:0,exactlyOneCoprime:0}])),min:Infinity,cases:[]};
  const check=(a,b,c)=>{const h=[gcd(a,b),gcd(a,c),gcd(b,c)],primitive=gcd(h[0],c)===1,ones=h.filter(x=>x===1).length;return [primitive,primitive&&ones===0,ones===1];};
  for(let a=1;a<96;a++)for(let b=1;a+b<96;b++)for(let c=1;a+b+c<=96;c++){
    const span=a+b+c,z=check(a,b,c);
    if(z.toString()!==check(c,a,b).toString()||z.toString()!==check(b,a,c).toString())throw Error("permutation");
    if(z[1]&&span<=out.min){
      if(span<out.min){out.min=span;out.cases=[];}out.cases.push([a,b,c]);
    }
    for(let w of bounds)if(span<=w){
      let q=out.bySpan[w];q.n++;q.primitive+=z[0];q.frustrated+=z[1];q.exactlyOneCoprime+=z[2];
    }
  }
  for(let w of bounds)if(out.bySpan[w].n!==w*(w-1)*(w-2)/6)throw Error("coverage");
  return out;
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
