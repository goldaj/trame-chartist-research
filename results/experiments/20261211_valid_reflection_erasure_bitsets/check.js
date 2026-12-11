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
function masks(w,encode){
 const a=w.map(encode), k=a.length;let m=0;
 for(let i=0;i<=k;i++){
   let x=0,y=k-1, ok=true;
   while(x<y){if(x===i)x++;if(y===i)y--;if(x>=y)break;if(a[x++]!==a[y--]){ok=false;break;}}
   if(ok)m|=1<<i;
 }
 return m;
}
function special(w){let shared=0,first=0,noGuard=0,noEmpty=0,relation=null;for(let i=3;i<=w.length;i++){
 const p=w.slice(0,i), a=masks(p,x=>x>>1), b=masks(p,x=>+(x===0||x===3)), ab=a&b;
 if(ab&&!shared)shared=i;
 if(!a||!b||ab)continue;
 if(!noGuard)noGuard=i;
 if(shared&&!first){first=i;relation={a,b};}
 if(shared&&!noEmpty&&((a|b)&(1<<i))===0)noEmpty=i;
 }return {first,noGuard,noEmpty,relation};}
function audit(){
 let dif=0,ug=0,dropEmpty=0,closed=0,onePair=0, maxJoint=0,largest=null;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>(id>>2*i)&3),q=route(w),p=special(w);
   dif+=+(q.n!==p.first);ug+=+(p.first!==p.noGuard);dropEmpty+=+(p.first!==p.noEmpty);
   if(p.first){
     closed++;const a=p.relation.a,b=p.relation.b;onePair+=+((a&(a-1))===0&&(b&(b-1))===0);
     if(q.last[2]>maxJoint){maxJoint=q.last[2];largest={word:w.join(''),candidate:q.last,n:q.n,admissible_masks:p.relation};}
   }
 }return {dif,ug,dropEmpty,closed,onePair,maxJoint,largest};
}
console.log(JSON.stringify(audit(),null,2));
