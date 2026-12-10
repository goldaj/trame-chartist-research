const mod=x=>((x%3)+3)%3;
const lin=(x,y,a,b)=>mod(a*x+b*y);
const fn=[(x,y,a,b)=>mod(a*x+b),lin,(x,y,a,b)=>mod(a*y+b)];
const ab=Array.from({length:9},(_,i)=>[i%3,i/3|0]);
function support(w,j,start=2){
 let m=0;const f=fn[j];
 for(const [a,b] of ab){
  let ok=true;for(let i=start;i<w.length;i++)if(f(w[i-1],w[i-2],a,b)!==w[i]){ok=false;break;}
  if(ok)m|=1<<f(w.at(-1),w.at(-2),a,b);
 }
 return m;
}
function cuts(w){
 const z=[0,0,0];
 for(let k=3;k<=w.length;k++){
  const q=[0,1,2].map(j=>{
   const p=w.slice(0,k).map(a=>mod(a+j)),a=support(p,1),b=support(p,2);
   return a&&b&&!(a&b)?1:0;
  });
  const n=q.reduce((a,b)=>a+b,0);
  [q[0]>0,n>=2,n===3].forEach((a,i)=>{if(!z[i]&&a)z[i]=k;});
 }
 return z;
}
function audit(){
 const ans={n:0,plain:0,majority:0,unanimity:0,plain_mirror_changes:0,relabel_checks:0};let witness;
 for(let n=0;n<3**7;n++){
  let t=n;const w=Array.from({length:7},()=>{const j=t%3;t=Math.floor(t/3);return j;});
  const c=cuts(w);
  for(const a of [-1,1])for(let b=0;b<3;b++){
   const h=cuts(w.map(j=>mod(a*j+b)));
   if(c[1]!==h[1]||c[2]!==h[2])throw Error("relabel");
   ans.relabel_checks++;
  }
  ans.n++;ans.plain+=c[0]>0;ans.majority+=c[1]>0;ans.unanimity+=c[2]>0;ans.plain_mirror_changes+=c[0]!==cuts(w.map(j=>mod(2-j)))[0];
  if(c[1]&&!witness)witness={w,c};
 }
 if(ans.plain!==486)throw Error('baseline');
 return {...ans,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
