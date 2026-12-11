const W=8,LET=[-2,-1,1,2], I=[0,1,0,0],J=[0,0,1,0];
function mul(a,b){const [w,x,y,z]=a,[s,u,v,t]=b;
 return [w*s-x*u-y*v-z*t,w*u+x*s+y*t-z*v,w*v-x*t+y*s+z*u,w*t+x*v-y*u+z*s];
}
function route(w,reorder=false){
 let q=[1,0,0,0],seen=0,n=0,ung=0,project=0,comm=0,par=[0,0,0,0],agree=0;
 for(let i=0;i<w.length;i++){
   const k=i+1,x=LET[w[i]];q=mul(q,(Math.abs(x)==1?I:J).map(y=>y*Math.sign(x)));par[w[i]]++;
   if(!q[0])continue;
   if(!project)project=k;
   let grouped=[1,0,0,0];
   for(let c=0;c<4;c++)for(let r=0;r<par[c];r++){const t=LET[c];grouped=mul(grouped,(Math.abs(t)===1?I:J).map(y=>y*Math.sign(t)));}
   if(grouped[0]===1&&q[0]===1&&!seen)seen=k;
   if(q[0]===-1&&!ung)ung=k;
   if(seen&&q[0]===-1&&grouped[0]===1&&!n){n=k;agree=seen;}
   if(grouped[0]===-1&&!comm)comm=k;
 }
 return {n,ung,project,comm,agree};
}
function audit(){
 let counts=Array(W+1).fill(0),reversal=0,ung=0,project=0,grouped=0,witness=null,seen=new Map();
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=route(w);
   counts[q.n]++;reversal+=+(q.n!==route(w.slice().reverse()).n);
   ung+=+(q.n!==q.ung);project+=+(q.n!==q.project);grouped+=+(q.n!==q.comm);
   const k=w.slice().sort((x,y)=>x-y).join(''),p=seen.get(k)??[];
   p[+(q.n>0)]??={w:w.join(''),...q};seen.set(k,p);
   if(!witness&&p[0]&&p[1])witness=p;
 }return {counts,reversal,ung,project,grouped,witness};
}
console.log(JSON.stringify(audit(),null,2));
