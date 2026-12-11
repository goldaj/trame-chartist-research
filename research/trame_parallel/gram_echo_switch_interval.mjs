function switchInfo(w){
 let a=[0],b=[0];for(let i=2;i<w.length;i++){a.push(a.at(-1)+(w[i]!==w[i-1]));b.push(b.at(-1)+(w[i]!==w[i-2]));}
 let A=a.at(-1),B=b.at(-1),base=Math.min(A,B),best=Infinity,opts=[];
 for(let j=2;j<=a.length-3;j++){
   for(let [loss,d] of [[a[j]+B-b[j],1],[b[j]+A-a[j],-1]]){
    if(loss<best){best=loss;opts=[];}
    if(loss===best)opts.push([j,d]);
   }
 }
 const signs=new Set(opts.map(x=>x[1]));
 if(base-best<2||signs.size!==1||opts.length<2)return null;
 const cuts=opts.map(x=>x[0]);return {gain:base-best,dir:opts[0][1],lo:Math.min(...cuts),hi:Math.max(...cuts),count:opts.length};
}
function scan(w){for(let n=6;n<=w.length;n++){const q=switchInfo(w.slice(0,n));if(q)return {n,...q};}return null;}
function audit(){
 let n=12,first={},span={},gain={},example={},sym=0;
 for(let i=0;i<2**n;i++){
  const w=i.toString(2).padStart(n,'0'),f=scan(w),r=scan([...w].map(x=>x==='0'?'1':'0').join(''));
  if(JSON.stringify(f)!==JSON.stringify(r))sym++;
  if(!f)continue;first[f.n]=(first[f.n]||0)+1;span[f.hi-f.lo]=(span[f.hi-f.lo]||0)+1;gain[f.gain]=(gain[f.gain]||0)+1;example[f.n]??={w:w.slice(0,f.n),f};
 }
 return {first,span,gain,example,sym};
}

console.log(JSON.stringify(audit(),null,2));
