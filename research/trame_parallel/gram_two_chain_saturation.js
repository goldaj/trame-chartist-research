/* node research/trame_parallel/gram_two_chain_saturation.js : fixtures only */
const W=8;
function push(rows,v){for(let i=0;;i++){
 if(!rows[i])rows[i]=[];
 const j=rows[i].findIndex(x=>x>v);
 if(j<0){rows[i].push(v);return}
 [rows[i][j],v]=[v,rows[i][j]];
}}
function plan(s,verify=true){
 const rows=[];let d=new Int8Array(25).fill(-40);d[0]=0;
 let first=0,seen=false,count=0,witness=null;
 for(let i=0;i<s.length;i++){
  const x=s[i]+1;push(rows,x);
  const L=rows[0].length,C=L+(rows[1]?.length||0);
  if(verify){
   const q=d.slice();
   for(let p=0;p<25;p++)if(d[p]>=0){const a=Math.floor(p/5),b=p%5;
    if(a<=x)q[5*x+b]=Math.max(q[5*x+b],d[p]+1);
    if(b<=x)q[5*a+x]=Math.max(q[5*a+x],d[p]+1);
   }
   d=q;count++;
   if(Math.max(...d)!==C||Math.max(d[0],d[5],d[10],d[15],d[20])!==L)throw Error("DP mismatch");
  }
  const cap=Math.min(i+1,2*L);
  if(!first&&seen&&cap-C>=2){first=i+1;witness=[L,C,cap]}
  if(i>=2&&cap===C&&C>L)seen=true;
 }
 return {first,count,L:rows[0].length,witness};
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null,rev=0,checks=0;
 for(let id=0;id<4**W;id++){
  const s=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=plan(s);
  checks+=q.count;counts[q.first]++;rev+=+(q.first!==plan(s.slice().reverse(),false).first);
  const key=s.slice().sort().join("")+":"+q.L;
  if(!patterns.has(key))patterns.set(key,[null,null]);
  const g=patterns.get(key);g[+(q.first>0)]??={s:s.join(""),q};
  if(!witness&&g[0]&&g[1])witness={key,control:g[0],cut:g[1]};
 }
 if(!witness)throw Error("no meaningful collision");
 return {W,checks,words:4**W,counts,rev,witness};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
