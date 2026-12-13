function *words(n,p=[]){if(n===0){yield p;return;}for(let k=0;k<3;k++)yield* words(n-1,[...p,k]);}
const cut=a=>a.findIndex((x,i)=>i>=2&&a[i-2]!==null&&a[i-2]<a[i-1]&&a[i-1]<x)+1;
const rotation=a=>[a.at(-1),...a.slice(0,-1)];
const lag=a=>[null,...a.slice(0,-1)];
const buffer=a=>[a[1],a[0],a[3],a[2]];
const out={n:0,cuts:{true:0,rotation:0,lag:0,buffer:0},at3:{true:0,rotation:0,lag:0,buffer:0},rotation_disagrees:0,delay_buffer:0,rotating_varying_prefixes:0};
for(const a of words(4)){
 out.n++;
 const b={true:cut(a),rotation:cut(rotation(a)),lag:cut(lag(a)),buffer:cut(buffer(a))};
 if(b.rotation!==b.true)out.rotation_disagrees++;
 if(b.buffer===3)out.delay_buffer++;
 for(const [k,v] of Object.entries(b)){if(v)out.cuts[k]++;if(v===3&&k!=="buffer")out.at3[k]++}
}
for(const a of words(3)) {
 const z=[0,1,2].map(x=>cut(rotation([...a,x]))===3);
 if(z.some(Boolean)&&!z.every(Boolean))out.rotating_varying_prefixes++;
}
if(out.n!==81||out.at3.lag!==0||out.at3.buffer!==0||out.rotating_varying_prefixes===0)throw Error("fixture");
console.log(JSON.stringify(out,null,2));
