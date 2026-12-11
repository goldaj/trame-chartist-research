const W=8,M=[[1,2,0],[2,0,1],[0,0,2],[0,1,1]];
const image=x=>new Set(x).size;
function cut(word){
 let a=[0,1,2],b=a.slice(),prior=0,early=0;
 for(let i=0;i<word.length;i++){
   const f=M[word[i]];
   a=a.map(x=>f[x]); b=f.map(x=>b[x]);
   const p=image(a),q=image(b),n=i+1;
   if(p===1&&!early)early=n;
   if(prior&&p===1&&q===2)return {n,age:n-prior,at:a[0],revAbsent:[0,1,2].find(x=>!b.includes(x)),early};
   if(n>=2&&!prior&&p===2&&q===2)prior=n;
 }
 return null;
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=cut(w);
   counts[q?.n??0]++;rev+=+(q?.n!==cut(w.slice().reverse())?.n);
   const k=w.slice().sort((x,y)=>x-y).join('');
   if(!patterns.has(k))patterns.set(k,[null,null]);
   const g=patterns.get(k);g[+(q!==null)]??={w:w.join(''),q};
   if(!witness&&g[0]&&g[1])witness={key:k,control:g[0],cut:g[1]};
 }
 return {counts,witness,rev};}
const r=audit(); if(r.counts.join()!=='48253,0,0,4096,3840,3200,2576,2016,1555'||r.rev!==31068)throw Error('fixture');console.log(JSON.stringify(r));
