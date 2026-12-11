/* node research/trame_parallel/valid_reversal_breakpoints.js : fixtures only */
const W=7;
function neighbors(s,anchored){
 const rr=[];for(let i=0;i<s.length-1;i++){
  if(anchored&&i>0)break;
  for(let j=i+2;j<=s.length;j++)rr.push(s.slice(0,i)+[...s.slice(i,j)].reverse().join("")+s.slice(j));
 }
 return rr;
}
function distances(n,anchored){
 const target=Array.from({length:n},(_,i)=>i).join(""),queue=[target],d=new Map([[target,0]]);
 for(let i=0;i<queue.length;i++)for(const p of neighbors(queue[i],anchored))if(!d.has(p)){d.set(p,d.get(queue[i])+1);queue.push(p)}
 if(d.size!==target.split("").reduce((a,_,i)=>a*(i+1),1))throw Error("coverage");
 for(const [p,k] of d)if(p!==target&&k!==1+Math.min(...neighbors(p,anchored).map(q=>d.get(q))))throw Error("optimality");
 return d;
}
function rank(s){return Array.from(s,(_,i)=>Array.from(s,(x,j)=>+(x<s[i]||(x===s[i]&&j<i))).reduce((a,b)=>a+b)).join("")}
function bounds(p){
 const x=[...p].map(Number),e=x.length;let r=0;
 for(let i=0;i<e;i++)if(Math.abs((x[i+1]??e)-x[i])!==1)r++;
 const all=r+(x[0]!==0?1:0);
 return [r,Math.ceil(all/2)];
}
function audit(){
 const P=[],G=[];let checks=0,exactAnchor=0,exactFree=0,certified=0,trueGap=0;
 for(let n=2;n<=W;n++){
  P[n]=distances(n,true);G[n]=distances(n,false);
  for(const [k,v] of P[n]){
   const [q,f]=bounds(k),c=G[n].get(k);
   if(q>v||f>c)throw Error("lower bound");
   checks++;exactAnchor+=+(q===v);exactFree+=+(f===c);
   trueGap+=+(v>c);certified+=+(q>c);
  }
 }
 const counts={same:0,late:0,omitted:0,no_original:0};let witness=null;
 for(let id=0;id<4**W;id++){
  const s=Array.from({length:W},(_,i)=>(id>>2*i)&3).join("");let orig=0,cert=0,seen=false;
  for(let n=2;n<=W;n++){
   const k=rank(s.slice(0,n)),l=P[n].get(k),g=G[n].get(k),[q,f]=bounds(k);
   if(seen&&g>=2){
    if(!orig&&l>g)orig=n;
    if(!cert&&q>g)cert=n;
   }
   if(l===g&&g>0)seen=true;
  }
  if(!orig){counts.no_original++;if(cert)throw Error("false positive");}
  else if(orig===cert)counts.same++;
  else if(cert>orig)counts.late++;
  else {counts.omitted++;if(!witness)witness={s,orig,cert}}
 }
 return {checks,exactAnchor,exactFree,certified,trueGap,counts,witness};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
