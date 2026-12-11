const W=9;
function route(w,relabel=false){
 const h=Array.from({length:3},()=>[0,0,0,0]),p=[0,0,0];
 let n=0,ung=0,seen=0,loose=0,last=null;
 for(let i=0;i<w.length;i++){
   const k=i+1,c=relabel?(i<3?0:i<6?1:2):i%3,x=w[i],l=(c+2)%3,r=(c+1)%3;
   for(let j=0;j<4;j++){p[c]+=h[r][j]*Math.sign(x-j);p[l]+=h[l][j]*Math.sign(j-x);}
   h[c][x]++;
   if(k<6||h.some(a=>a.reduce((u,v)=>u+v,0)<2))continue;
   const [a,b,d]=p.map(Math.sign),all=a*b*d!==0,cycle=all&&a===b&&b===d;
   if(!loose&&(a!==b||b!==d)&&!all)loose=k;
   if(cycle&&!ung)ung=k;
   if(cycle&&seen&&!n){n=k;last={p:p.slice(),seen};}
   if(!seen&&all&&!cycle)seen=k;
 }
 return {n,ung,loose,last};
}
function audit(){
 let counts=Array(W+1).fill(0),reversal=0,ung=0,block=0,weak=0,witness=null,seen=new Map();
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=route(w);
   counts[q.n]++;reversal+=+(q.n!==route(w.slice().reverse()).n);
   ung+=+(q.n!==q.ung);block+=+(q.n!==route(w,true).n);weak+=+(q.n!==q.loose);
   const k=w.slice().sort((x,y)=>x-y).join(''),p=seen.get(k)??[];
   p[+(q.n>0)]??={w:w.join(''),...q};seen.set(k,p);
   if(!witness&&p[0]&&p[1])witness=p;
 }return {counts,reversal,ung,block,weak,witness};
}
console.log(JSON.stringify(audit(),null,2));
