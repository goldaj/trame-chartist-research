function run(){
const A=(x,m)=>{if(!x)throw Error(m)};
function bounds(n0,n1,e0,e1,R,H){
let c0=n0-e0,c1=n1-e1,rl=Math.max(0,R-e1),rh=Math.min(R,e0),hl=Math.max(0,H-c1),hh=Math.min(H,c0);A(rl<=rh&&hl<=hh,"feasible");
let values=[rl,rh].flatMap(a=>[hl,hh].map(b=>(a-b)*n1+(R-a-H+b)*n0));return {min:Math.min(...values),max:Math.max(...values),den:2*n0*n1,rl,rh,hl,hh}}
let groups=new Map(),triples=0,ambiguous=0,positiveUndefined=0;
for(let n=2;n<=6;n++)for(let y=1;y<2**n-1;y++)for(let w=0;w<2**n;w++)for(let d=0;d<2**n;d++){
 let n0=0,n1=0,e0=0,e1=0,R0=0,R1=0,H0=0,H1=0;
 for(let j=0;j<n;j++){let z=(y>>j)&1,a=(w>>j)&1,b=(d>>j)&1;if(z){n1++;if(a!==z)e1++;if(a!==z&&b===z)R1++;if(a===z&&b!==z)H1++}else{n0++;if(a!==z)e0++;if(a!==z&&b===z)R0++;if(a===z&&b!==z)H0++}}
 let R=R0+R1,H=H0+H1,z=(R0-H0)*n1+(R1-H1)*n0,bb=bounds(n0,n1,e0,e1,R,H);triples++;A(z>=bb.min&&z<=bb.max,"bound");if(n0===n1)A(z*n===bb.den*(R-H),"balanced");let key=[n0,n1,e0,e1,R,H].join(","),g=groups.get(key)||{min:z,max:z,b:bb,R,H};g.min=Math.min(g.min,z);g.max=Math.max(g.max,z);groups.set(key,g)
}
for(let g of groups.values()){A(g.min===g.b.min&&g.max===g.b.max,"tight");if(g.min<0&&g.max>0)ambiguous++;if(g.R>g.H&&g.min<0)positiveUndefined++}
let examples=[[500,500,250,250,66,60],[300,700,150,300,66,60],[100,900,10,300,10,9]].map(x=>{let [n0,n1,e0,e1,R,H]=x,b=bounds(...x);return {n0,n1,e0,e1,R,H,accGain:(R-H)/(n0+n1),minBA:b.min/b.den,maxBA:b.max/b.den,corner:b}})
return {fixture:"PASS",triples,groups:groups.size,ambiguous,positiveUndefined,examples}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
