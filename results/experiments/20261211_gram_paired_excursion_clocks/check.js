const W=8;
function route(w){
 let a=0,b=0,a0=0,b0=0,a1=0,b1=0,sa=0,sb=0,n=0,full=0,oneLead=0,oneEnd=0;
 for(let i=0;i<w.length;i++){
   const k=i+1,x=w[i];a+=x>=2?1:-1;b+=(x&1)?1:-1;
   if(!a0&&Math.abs(a)>=2)a0=k;
   if(!b0&&Math.abs(b)>=2)b0=k;
   if(!a1&&Math.abs(a)>=3){a1=k;sa=Math.sign(a);}
   if(!b1&&Math.abs(b)>=3){b1=k;sb=Math.sign(b);}
   if(a0&&b0&&a0!==b0&&!oneLead)oneLead=k;
   if(!oneEnd&&(a1||b1))oneEnd=k;
   if(a1&&b1&&!full){full=k;if((a0-b0)*(a1-b1)<0)n=k;}
 }
 return {n,a0,b0,a1,b1,sa,sb,full,oneLead,oneEnd};
}
function audit(){
 let counts=Array(W+1).fill(0),reversal=0,all2=0,either3=0,shift=0,swapped=0,witness=null,seen=new Map();
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=route(w);
   counts[q.n]++;reversal+=+(q.n!==route(w.slice().reverse()).n);
   all2+=+(q.n!==q.full);either3+=+(q.n!==q.oneEnd);
   const v=w.map((x,j)=>(x&2)|(j?w[j-1]&1:0));
   shift+=+(q.n!==route(v).n);swapped+=+(q.n!==route(w.map(x=>((x&1)<<1)|(x>>1))).n);
   const k=w.slice().sort((x,y)=>x-y).join(''),p=seen.get(k)??[];
   p[+(q.n>0)]??={w:w.join(''),...q};seen.set(k,p);
   if(!witness&&p[0]&&p[1])witness=p;
 }return {counts,reversal,all2,either3,shift,swapped,witness};
}
console.log(JSON.stringify(audit(),null,2));
