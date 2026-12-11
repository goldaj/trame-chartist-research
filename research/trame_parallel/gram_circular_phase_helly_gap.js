const W=8,ALPH=[-2,-1,1,2],SIZE=8;
function cut(w){
 let phase=0,all=255,arcs=[],prior=0;
 for(let i=0;i<w.length;i++){
    const a=ALPH[w[i]];phase=(phase+a+SIZE)%SIZE;
    const len=Math.abs(a)===2?5:4;
    let m=0;for(let j=0;j<len;j++)m|=1<<((phase+j)%SIZE);
    if(arcs.some(b=>!(b&m)))return null;
    const old=all;all&=m;arcs.push(m);
    if(prior&&!all){
      let min=arcs.length;for(let b=1;b<(1<<arcs.length);b++){let u=255,n=0;for(let k=0;k<arcs.length;k++)if(b&(1<<k)){u&=arcs[k];n++;}
        if(!u)min=Math.min(min,n);}
      return {n:i+1,phase,min,prior,old,distinct:new Set(arcs).size};
    }
    if(i>0&&all&&new Set(arcs).size>=2&&!prior)prior=i+1;
 }
 return null;
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map(),core={};let witness=null,rev=0;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=cut(w),b=q?.n??0;
   counts[b]++;if(q)core[q.min]=(core[q.min]??0)+1;
   rev+=+(b!==(cut(w.slice().reverse())?.n??0));
   const key=w.slice().sort((x,y)=>x-y).join('');const h=patterns.get(key)??[null,null];patterns.set(key,h);
   h[+(b!==0)]??={w:w.join(''),q};
   if(!witness&&h[0]&&h[1])witness={key,control:h[0],cut:h[1]};
 }
 return {counts,witness,rev,core};}
const r=audit(); if(r.counts.join()!=='27644,0,0,2048,9728,8064,7584,5872,4596'||r.core[3]!==36344||r.core[4]!==1548)throw Error('fixture');console.log(JSON.stringify(r));
