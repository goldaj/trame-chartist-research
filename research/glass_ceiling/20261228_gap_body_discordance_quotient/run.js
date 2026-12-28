function run(){
const A=(x,m)=>{if(!x)throw Error(m)};let checks=0,cells=new Map(),bound=0,ambiguous=0;
for(let g=-32;g<=32;g++)for(let b=-32;b<=32;b++){let n=g+b,d=g-b,trig=g*b<0;
A(trig===(Math.abs(d)>Math.abs(n)),"equivalence");A(d*d-n*n===-4*g*b,"square identity");A((n+d)%2===0&&(n-d)%2===0,"parity");if(trig)A(Math.sign(d)===Math.sign(g),"gap sign");
let key=[Math.sign(n),Math.sign(d)].join(","),z=cells.get(key)??{t:0,f:0,tExample:null,fExample:null};if(trig){z.t++;z.tExample??=[g,b]}else{z.f++;z.fExample??=[g,b]}cells.set(key,z);checks+=4}
let out=[],wits={};
for(let alphabet of [[-1,0,1],[-2,-1,0,1,2]]){
let wlen=alphabet.length===3?5:3,N=alphabet.length**(2*wlen),histA=Array(9).fill(0),histB=Array(9).fill(0),earlier=[0,0],same=0,netOnlyAmb=0,group=new Map();
for(let u=0;u<N;u++){let w=[],k=u;for(let i=0;i<wlen;i++){w.push([alphabet[k%alphabet.length],alphabet[Math.floor(k/alphabet.length)%alphabet.length]]);k=Math.floor(k/(alphabet.length**2))}
let A0=wlen+1,B0=wlen+1,g=0,b=0,sg=0,sb=0,net=0,contrast=0;
for(let i=0;i<wlen;i++){let [x,y]=w[i];g+=x;b+=y;sg+=Math.sign(x);sb+=Math.sign(y);net+=x+y;contrast+=x-y;A(net===g+b&&contrast===g-b,"prefix identity");A((g*b<0)===(Math.abs(contrast)>Math.abs(net)),"clock identity");checks+=2;
if(i>=1&&A0===wlen+1&&g*b<0)A0=i+1;if(i>=1&&B0===wlen+1&&sg*sb<0)B0=i+1}
histA[A0]++;histB[B0]++;if(A0<B0){earlier[0]++;wits[alphabet.length+"-mag-earlier"]??=w}else if(B0<A0){earlier[1]++;wits[alphabet.length+"-sign-earlier"]??=w}else same++;
let key=[Math.sign(net),Math.sign(contrast)].join(","),z=group.get(key)??new Set();z.add(A0);group.set(key,z);
}
out.push({alphabet,wlen,N,histA,histB,earlier,same,final_sign_groups_with_distinct_first_hit:[...group.values()].filter(z=>z.size>1).length})
}
return {checks,cells:[...cells.entries()].map(([key,z])=>({key,...z})),out,witnesses:wits}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
