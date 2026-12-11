function masks(n){
 const out=[];function go(i,used,m){if(i===n){out.push(m);return;}for(let j=0;j<n;j++)if(!(used>>j&1))go(i+1,used|(1<<j),m|(1<<(i*n+j)));}go(0,0,0);return out;
}
const N=4,MS=masks(N);
function classify(g){
 for(let i=0;i<N;i++){let a=0,b=0;for(let j=0;j<N;j++){a+=g>>(i*N+j)&1;b+=g>>(j*N+i)&1;}if(a<2||b<2)return null;}
 const f=MS.filter(x=>(g&x)===x);if(!f.length)return {n:0,critical:0,double:false};
 const critical=f.reduce((a,b)=>a&b),double=f.some(x=>f.some(y=>(x&y)===0));
 return {n:f.length,critical,double};
}
function contrast(){
 let hist={},example=null;
 for(let g=0;g<65536;g++){let x=classify(g);if(!x||!x.n||x.critical||x.double)continue;
 const len=g.toString(2).split('1').length-1;hist[len]=(hist[len]||0)+1;
 const bits=Array.from({length:16},(_,i)=>i).filter(i=>g>>i&1);
 const first=bits.findIndex((b,i)=>{let v=classify(bits.slice(0,i+1).reduce((a,r)=>a|(1<<r),0));return v&&v.n&&!v.critical&&!v.double;})+1;
 if(!example)example={g,bits,first,x};
 }
 return {hist,example};
}

console.log(JSON.stringify(contrast(),null,2));
