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
function audit(){
 const ans={n:0,one_disjoint:0,two_disjoint:0,coexist_one:0,coexist_two:0,first_pair_equal_disjoint:0,aligned_inclusion_checks:0};let witness;
 for(let n=0;n<3**7;n++){
  let t=n;const w=Array.from({length:7},()=>{const j=t%3;t=Math.floor(t/3);return j;});
  let c=0,d=0;
  for(let k=3;k<=7;k++){
   const p=w.slice(0,k),[a,b,g]=[0,1,2].map(j=>support(p,j));
   const aligned=support(p,0,1);
   if(aligned){ans.aligned_inclusion_checks++;if(aligned&~b)throw Error('aligned inclusion');}
   if(a&&b&&!(a&b)&&!c)c=k;
   if(g&&b&&!(g&b)&&!d)d=k;
   if(k===7){ans.coexist_one+=!!(a&&b);ans.coexist_two+=!!(g&&b);}
  }
  ans.n++;ans.one_disjoint+=!!c;ans.two_disjoint+=!!d;
  if(c&&w[1]===w[0])ans.first_pair_equal_disjoint++;
  if(!witness&&d)witness={w,d,support:[0,1,2].map(j=>support(w.slice(0,d),j))};
 }
 return {...ans,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
