const W=8;
function route(w){
 const l=[],h=[0,0,0,0];
 let n=0,app=0,ung=0,opp=0,count=0,lag=0,last=null;
 for(let i=0;i<w.length;i++){
   const k=i+1,x=w[i],p=l.indexOf(x);h[x]++;
   if(p<0)l.push(x);else if(p>0)[l[p-1],l[p]]=[l[p],l[p-1]];
   if(l.length<3||(!l.some(z=>z<2)||!l.some(z=>z>=2)))continue;
   const a=x>>1,b=l[0]>>1,c=h[2]+h[3]-h[0]-h[1];
   if(c&&(c>0)!==!!a&&!count)count=k;
   if(a!==b){if(!ung)ung=k;if(app&&!n){n=k;lag=k-app;last={a,b,head:l[0],pos:p};}}
   else if(!app)app=k;
 }
 return {n,app,ung,count,lag,last};
}
function other(w){
 let n=0,frozen=0,repeat=0,s=0,fs=0,move=0,novel=0,hist=0,hs=0;
 const letters=[], h=[0,0,0,0];
 for(let i=0;i<w.length;i++){
   const k=i+1,x=w[i],p=letters.indexOf(x); h[x]++;
   if(p<0)letters.push(x);
   else if(p>0)[letters[p],letters[p-1]]=[letters[p-1],letters[p]];
   if(letters.length<3||h[0]+h[1]===0||h[2]+h[3]===0)continue;
   const a=x>>1, b=letters[0]>>1, c=w[0]>>1,m=Math.sign(h[2]+h[3]-h[0]-h[1]);
   if(s&&a!==b){if(!n){n=k;move=+(b!==c);novel=+(p<0);}if(p>=0&&!repeat)repeat=k;}
   if(fs&&a!==c&&!frozen)frozen=k;
   if(hs&&m&&2*a-1!==m&&!hist)hist=k;
   if(a===b)s=k;if(a===c)fs=k;if(m===2*a-1)hs=k;
 }
 return {n,frozen,repeat,move,novel,hist};
}
function audit(){
 let dif=0,hist=0,change=0,onlyRepeats=0,sign=0,field=0,witness=null,all=0;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=route(w),p=other(w);
   dif+=+(q.n!==p.n);change+=+(p.n!==p.frozen);onlyRepeats+=+(p.n!==p.repeat);sign+=+(q.n!==route(w.map(x=>3-x)).n);
   hist+=+(p.n!==p.hist);field+=p.move;all+=+(p.n>0);if(p.n!==p.frozen&&p.n&&p.repeat)witness??={w:w.join(''),...p};
 }return {dif,hist,change,onlyRepeats,sign,field,witness,all};
}
console.log(JSON.stringify(audit(),null,2));
