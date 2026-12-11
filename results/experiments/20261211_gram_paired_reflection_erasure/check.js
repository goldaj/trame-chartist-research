const W=8, B=1;
function lps(w) {
 const n=w.length, a=Array.from({length:n},()=>Array(n).fill(0));
 for(let i=n-1;i>=0;i--){a[i][i]=1;for(let j=i+1;j<n;j++)
   a[i][j]=(w[i]===w[j])?((j===i+1?0:a[i+1][j-1])+2):Math.max(a[i+1][j],a[i][j-1]);}
 return a[0][n-1];
}
function route(w){
 let n=0,app=0,unguarded=0,age=0,firstJointFailure=0,last=null;
 for(let k=3;k<=w.length;k++){
   const p=w.slice(0,k),sign=k-lps(p.map(x=>x>>1)),strength=k-lps(p.map(x=>+(x===0||x===3))),joint=k-lps(p);
   if(joint<=B&&!app)app=k;
   if(joint>B&&!firstJointFailure)firstJointFailure=k;
   if(sign<=B&&strength<=B&&joint>B){
     if(!unguarded)unguarded=k;
     if(!n&&app){n=k;age=k-app;last=[sign,strength,joint];}
   }
 }
 return {n,age,last,app,unguarded,firstJointFailure};
}
function audit(){
 let counts=Array(W+1).fill(0),reversal=0,ung=0,anyJoint=0,witness=null,seen=new Map(),types={};
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=route(w);
   counts[q.n]++;reversal+=+(q.n!==route(w.slice().reverse()).n);
   ung+=+(q.n!==q.unguarded);anyJoint+=+(q.n!==q.firstJointFailure);
   if(q.last)types[q.last]=(types[q.last]||0)+1;
   const k=w.slice().sort((x,y)=>x-y).join(''),p=seen.get(k)??[];
   p[+(q.n>0)]??={w:w.join(''),...q};seen.set(k,p);
   if(!witness&&p[0]&&p[1])witness=p;
 }return {counts,reversal,ung,anyJoint,witness,types};
}
console.log(JSON.stringify(audit(),null,2));
