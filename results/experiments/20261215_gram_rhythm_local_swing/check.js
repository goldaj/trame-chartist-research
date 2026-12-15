console.log(JSON.stringify((()=>{
const abs=q=>q<2.5?0:1;
const pack=(x,od=0,v=false)=>{
 let out=[];
 for(let i=od+1;i<x.length;i+=2){
  let a=x[i-1],b=x[i];if(v){a=abs(a);b=abs(b)}
  out.push(Math.sign(b-a))
 }
 return out;
};
let ctr={n:0,relative_exact:0,abs_exact:0,abs_symbols:0,prefix_checks:0,offset_exact:0};
const H=new Map();
for(let w=0;w<16;w++)for(let q=0;q<81;q++){
 const t=Array.from({length:4},(_,j)=>(w>>j)&1?-1:1);
 const scales=Array.from({length:4},(_,j)=>[1,2,4][Math.floor(q/3**j)%3]);
 const a=t.flatMap((v,j)=>v===1?[2*scales[j],3*scales[j]]:[3*scales[j],2*scales[j]]);
 const k=a.slice().sort((x,y)=>x-y).join(':');
 const set=H.get(k)??new Set();set.add(t.join(':'));H.set(k,set);
 const R=pack(a),Q=pack(a,0,true),shift=pack(a,1);
 ctr.n++;ctr.relative_exact+=R.every((x,j)=>x===t[j]);
 ctr.abs_exact+=Q.every((x,j)=>x===t[j]);ctr.abs_symbols+=Q.filter((x,j)=>x===t[j]).length;
 ctr.offset_exact+=shift.every((x,j)=>x===t[j]);
 for(let z=0;z<=8;z++){
  const p=pack(a.slice(0,z)), u=pack([...a.slice(0,z),...a.slice(z).map(x=>2*x+1)]);
  if(p.length!==Math.floor(z/2)||p.some((x,j)=>x!==u[j]))throw Error('émission causale');
  ctr.prefix_checks++;
 }
}
return {...ctr,distinctHistograms:H.size,ambiguousHistogram:[...H.values()].filter(z=>z.size>1).length,
       maxWordsInHistogram:Math.max(...[...H.values()].map(z=>z.size))};
})(),null,2));
