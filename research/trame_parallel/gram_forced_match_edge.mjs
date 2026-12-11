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
function audit(){
 let deg=0,no=0,brittle=0,double=0,distinct=0,byEdges={},example=null;
 for(let g=0;g<65536;g++){let x=classify(g);if(!x)continue;deg++;if(!x.n)no++;if(x.double)double++;if(x.n&&!x.critical&&!x.double)distinct++;
 if(x.critical){brittle++;let size=g.toString(2).split('1').length-1;byEdges[size]=(byEdges[size]||0)+1;example??={mask:g,rows:Array.from({length:4},(_,i)=>((g>>(4*i))&15).toString(2).padStart(4,'0')),x};}}
 return {deg,no,brittle,double,distinct,byEdges,example};
}

console.log(JSON.stringify(audit(),null,2));
