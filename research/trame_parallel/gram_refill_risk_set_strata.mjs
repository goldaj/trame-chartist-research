const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
function summarize(rows,cut){
 const mat=Array.from({length:2},()=>Array.from({length:2},()=>({win:0,loss:0,censor:0,pending:0})));
 for(const {side,stratum,armed,closed,outcome} of rows){
  if(armed>=cut)continue;
  const m=mat[side][stratum];
  m[closed==null||closed>=cut?"pending":outcome]++;
 }
 const mean=a=>a.some(x=>x===null)?null:a.reduce((s,v)=>s+v,0)/a.length;
 const side=mat.map(s=>{
  const r=s.reduce((a,b)=>({win:a.win+b.win,loss:a.loss+b.loss}),{win:0,loss:0});
  const w=(z)=>z.win+z.loss+z.censor+z.pending;
  return {pooled:r.win+r.loss?r.win/(r.win+r.loss):null,
   stratified:mean(s.map(z=>z.win+z.loss?z.win/(z.win+z.loss):null)),
   lower:mean(s.map(z=>w(z)?z.win/w(z):null)),
   upper:mean(s.map(z=>w(z)?(z.win+z.censor+z.pending)/w(z):null))};
 });
 return {mat,side,delta_stratified:side.some(s=>s.stratified===null)?null:side[0].stratified-side[1].stratified,
  bounds:side.some(s=>s.lower===null)?null:[side[0].lower-side[1].upper,side[0].upper-side[1].lower]};
}
function row(side,stratum,n,w){
 return Array.from({length:n},(_,i)=>({side,stratum,armed:1,closed:2,outcome:i<w?"win":"loss"}));
}
let a=[...row(0,0,100,20),...row(0,1,10,9),...row(1,0,10,1),...row(1,1,100,80)];
let r=summarize(a,3);
if(!(r.side[0].pooled<r.side[1].pooled&&r.delta_stratified>0))throw Error("Simpson");
let b=a.concat(Array.from({length:30},(_,i)=>({side:i%2,stratum:0,armed:1,closed:i%3===0?2:4,outcome:"censor"})));
let t=summarize(b,3);
if(!(t.bounds[0]<0&&t.bounds[1]>0))throw Error("unknown outcome");
if(!eq(t,summarize([...b].reverse(),3))||!eq(t,summarize([...b,{side:0,stratum:0,armed:5,closed:6,outcome:"win"}],3)))throw Error("prefix");
const incomplete=summarize(a.filter(z=>z.side!==0||z.stratum!==1),3);
if(incomplete.delta_stratified!==null)throw Error("missing stratum");
console.log(JSON.stringify({complete:r,with_censoring:t,empty_stratum_is_missing:true},null,2));