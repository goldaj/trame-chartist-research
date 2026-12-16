const N=8, seq=n=>n===0?[[]]:seq(n-1).flatMap(a=>[-1,0,1].map(x=>[...a,x]));
let n=0,exact=0,first=0,terminal=0,both=0,flat=0,example=null;
for(const r of seq(N)){
 const p=[0];for(const d of r)p.push(p.at(-1)+d);
 let up=0,down=0;
 for(let i=0;i<p.length;i++)for(let j=i+1;j<p.length;j++){
  const move=p[j]-p[i];up=Math.max(up,move);down=Math.max(down,-move);
 }
 const lo=Math.min(...p),hi=Math.max(...p),m=p.indexOf(lo),M=p.indexOf(hi),n0=p.lastIndexOf(lo),N0=p.lastIndexOf(hi);
 const s=Math.sign(up-down),f=Number(m<M)-Number(M<m),z=lo===hi?0:Number(m<N0)-Number(M<n0);
 n++;exact+=Number(s===z);first+=Number(s===f);terminal+=Number(s===Math.sign(p.at(-1)));flat+=Number(lo===hi);
 if(lo!==hi&&m<N0&&M<n0){both++;example??={steps:r,path:p,first_order:f,pressure:s};}
}
if(exact!==n||n-first!==both)throw Error("identity");
console.log(JSON.stringify({n,exact,first,terminal,both,flat,example},null,2));
