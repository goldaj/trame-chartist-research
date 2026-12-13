const A=x=>{if(!x)throw Error("fixture");};
const P=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function e(rank,j){
  return rank.indexOf(j)<rank.indexOf((j+1)%3)?1:-1;
}
function walk(X,S){
 const raw=[0,0,0],when=[-1,-1,-1],view=[];let first=0,sign=0,ages;
 for(let i=0;i<X.length;i++){
    const j=S[i%3];raw[j]=e(X[i],j);when[j]=i;
    const cy=raw[0]&&raw.every(v=>v===raw[0])?raw[0]:0;
    view.push(cy);if(cy&&!first){first=i+1;sign=cy;ages=when.map(k=>i-k);}
    A(![0,1,2].map(j=>e(X[i],j)).every(a=>a===e(X[i],0)));
 }
 return {first,sign,next:!!(first&&first<X.length&&view[first]),ages};
}
const S=[0,1,2],T=[0,2,1];
A(walk([P[0],P[3],P[4]],S).first===3);
const r={words:6**5,primary:0,calendar:0,exact_same_date:0,both_present:0,dates_changed:0,early:{},observed_followup:0,still_cyclic_next:0,assured_age_2:0,sign_imbalance:0};
for(let w=0;w<r.words;w++){
 let k=w;const X=Array.from({length:5},()=>{const j=k%6;k=Math.floor(k/6);return P[j];});
 const a=walk(X,S),b=walk(X,T),f=walk(X.map(z=>z.slice().reverse()),S);
 A(a.first===f.first&&a.sign===-f.sign);
 A(walk(X.map(()=>X[0]),S).first===0);
 for(let i=1;i<=5;i++){
  const p=walk(X.slice(0,i),S);
  A(p.first===(a.first&&a.first<=i?a.first:0));
 }
 if(a.first){
  r.primary++;r.early[a.first]=(r.early[a.first]||0)+1;r.sign_imbalance+=a.sign;
  r.assured_age_2+=Number(Math.max(...a.ages)===2);
  if(a.first<5){r.observed_followup++;r.still_cyclic_next+=Number(a.next);}
 }
 if(b.first)r.calendar++;
 if(a.first&&b.first){r.both_present++;r.exact_same_date+=Number(a.first===b.first);}
 if(a.first!==b.first)r.dates_changed++;
}
console.log(JSON.stringify(r,null,2));