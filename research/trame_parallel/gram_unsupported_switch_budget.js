const W=8,ALPH=[-2,-1,1,2],INF=100;
function cut(w){
 let F=[ALPH[w[0]]>0?Math.abs(ALPH[w[0]]):0,INF,INF],G=[ALPH[w[0]]<0?Math.abs(ALPH[w[0]]):0,INF,INF],seen=0;
 for(let i=1;i<w.length;i++){
    const a=ALPH[w[i]],v=Math.abs(a),k=i+1,c0=a>0?v:0,c1=a<0?v:0;
    [F,G]=[F.map((x,j)=>Math.min(x,j?G[j-1]:INF)+c0),G.map((x,j)=>Math.min(x,j?F[j-1]:INF)+c1)];
    if(k<3)continue;
    const c=F.map((x,j)=>Math.min(x,G[j])),gap=2*c[1]-c[0]-c[2];
    if(seen&&c[0]>c[2]&&gap>0)return {n:k,gap,seen,c};
    if(c[0]>c[2]&&gap<=0&&!seen)seen=k;
 }
 return null;
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=cut(w),b=q?.n??0;
   counts[b]++;rev+=+(b!==(cut(w.slice().reverse())?.n??0));
   let key=w.slice().sort((x,y)=>x-y).join('');const h=patterns.get(key)??[null,null];patterns.set(key,h);
   h[+(b!==0)]??={w:w.join(''),q};
   if(!witness&&h[0]&&h[1])witness={key,control:h[0],cut:h[1]};
 }
 return {counts,witness,rev};}
const r=audit(); if(r.counts.join()!=='40276,0,0,0,3072,6016,6176,5488,4508'||r.rev!==29052)throw Error('fixture');console.log(JSON.stringify(r));
