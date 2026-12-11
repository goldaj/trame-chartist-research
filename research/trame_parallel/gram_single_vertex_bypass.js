const W=10,A=4,FULL=15;
function conn(adj,mask,reverse=false){
 if(!mask)return false;
 let reach=mask&-mask;
 for(let k=0;k<A;k++){
  const last=reach;
  for(let v=0;v<A;v++)if(mask&(1<<v)){
   if(!reverse&&last&(1<<v))reach|=adj[v]&mask;
   if(reverse&&adj[v]&last)reach|=1<<v;
  }
  if(reach===last)break;
 }
 return reach===mask;
}
function strong(g,mask){return conn(g,mask)&&conn(g,mask,true);}
function front(w){
 const adj=[0,0,0,0];let names=0,first=0,nfrag=0,edgeCount=0,candidate=null;
 for(let i=0;i<w.length;i++){
  const v=w[i];names|=1<<v;
  if(i && w[i-1]!==v){const old=adj[w[i-1]], next=old|1<<v;adj[w[i-1]]=next;edgeCount+=+(next!==old);}
  if(names!==FULL||!strong(adj,FULL))continue;
  const cuts=[0,1,2,3].filter(v=>!strong(adj,FULL^(1<<v)));
  if(!first){first=i+1;nfrag=cuts.length;}
  else if(!cuts.length&&nfrag>0&&candidate===null){candidate={n:i+1,first,nfrag,edgeCount,adj:adj.slice()};}
 }
 return candidate;
}
function audit(){
 const counts=Array(W+1).fill(0),patterns=new Map();let witness=null, direct=0, changes=0, distributions={};
 for(let id=0;id<4**W;id++){
  const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=front(w);counts[q?.n??0]++;
  if(q){let k=[q.first,q.nfrag,q.edgeCount].join(',');distributions[k]=(distributions[k]??0)+1;}
  changes+=+((q?.n??0)!==(front(w.slice().reverse())?.n??0));
  const key=w.slice().sort((x,y)=>x-y).join("");
  if(!patterns.has(key))patterns.set(key,[null,null]);
  const g=patterns.get(key);g[+(q!==null)]??={w:w.join(""),q};
  if(!witness&&g[0]&&g[1])witness={key,control:g[0],cut:g[1]};
 }
 if(!witness)throw Error('no witness');
 return {counts,witness,changes,distributions};
}
const r=audit(); if(r.counts.join()!=='1042144,0,0,0,0,0,0,0,0,1344,5088'||r.changes!==2016)throw Error('fixture');console.log(JSON.stringify(r));
