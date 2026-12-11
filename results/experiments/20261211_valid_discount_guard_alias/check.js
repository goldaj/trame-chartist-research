const W=10, val=[-2,-1,1,2], R=[.5,.75,.875], p=R.map(r=>Array.from({length:W},(_,i)=>r**i));
function audit(){
 const full=4**W, un=Array(W+1).fill(0),withGuard=un.slice(),last=un.slice(),prev=un.slice();
 let witness=null,fragile=0,all=0,maxLag=0;
 function rec(w,first,g,a,prevAgree){
  const n=w.length;
  if(n>=3){
    let x=0,y=0,z=0;
    for(let i=0;i<n;i++){const u=val[w[i]], j=n-1-i;x+=u*p[0][j];y+=u*p[1][j];z+=u*p[2][j];}
    const s=Math.sign(x),m=Math.sign(y),l=Math.sign(z),agree=s&&s===m&&s===l;
    if(s&&s===l&&m===-s){
      if(!first){first=n;last[n]++;
        if(Math.min(Math.abs(x),Math.abs(y),Math.abs(z))<1/64)fragile++;
        if(!a)witness??={w:w.join(''),n,x,y,z};
        if(prevAgree)prev[n]++;
      }
      if(a&&!g){g=n;maxLag=Math.max(maxLag,n-a);}
    }
    if(agree&&!a)a=n;prevAgree=agree;
  }
  if(n===W){un[first]++;withGuard[g]++;all+=+(first!==g);return;}
  for(let i=0;i<4;i++){w.push(i);rec(w,first,g,a,prevAgree);w.pop();}
 }
 rec([],0,0,0,false);
 return {full,un,withGuard,different:all,last,prev,fragile,maxLag,witness};
}
console.log(JSON.stringify(audit(),null,2));
