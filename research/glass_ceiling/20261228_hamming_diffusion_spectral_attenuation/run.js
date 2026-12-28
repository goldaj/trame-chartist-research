function run(){
const A=(x,m)=>{if(!x)throw Error(m)};
function pop(x){let n=0;while(x){n+=x&1;x>>>=1}return n}
function wt(a){let x=a.slice();for(let j=1;j<x.length;j*=2)for(let k=0;k<x.length;k+=2*j)for(let i=k;i<k+j;i++){let p=x[i],q=x[i+j];x[i]=p+q;x[i+j]=p-q}return x}
function diff(a,p,q,skip){let x=a.slice();for(let bit=1;bit<x.length;bit*=2)if(bit!==skip)for(let i=0;i<x.length;i++)if(!(i&bit)){let a=x[i],b=x[i|bit];x[i]=q*a+p*b;x[i|bit]=q*b+p*a}return x}
let checks=0,scenarios=0;for(let d=1;d<=8;d++){let n=1<<d;for(let [p,q] of [[1n,4n],[1n,2n]])for(let skip of [0,1,1<<(d-1)]){let k=d-(skip?1:0);for(let z=0;z<16;z++){let a=Array.from({length:n},(_,i)=>BigInt((i*7+z*13+i*z)%17));let u=wt(a),v=wt(diff(a,p,q,skip));for(let j=0;j<n;j++){let degree=pop(j&~skip);A(v[j]===u[j]*(q-p)**BigInt(degree)*(q+p)**BigInt(k-degree),"Walsh identity");checks++}scenarios++}}}
let spectrum=[.25,.5].map(lam=>({lambda:lam,attenuation:Array.from({length:13},(_,k)=>((1-lam)/(1+lam))**k)}));return {checks,scenarios,spectrum}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));