const cost=a=>{const f=[0,0,0];for(const j of a)f[j]++;return a.length-Math.max(...f);};
function cuts(w){
 let t=[0,0,0],old=0,left=0,last=0;
 for(let k=5;k<=w.length;k++){
  const c=[];for(let i=2;i<=k-2;i++)c.push(cost(w.slice(0,i))+cost(w.slice(i,k)));
  const best=Math.min(...c),a=c.reduce((m,v,i)=>v===best?m|(1<<i):m,0);
  const x=a&-a;
  const pp=0b1010101, pq=0b0101010;
  const parity=(a&pp)&&(a&pq)?0:(a&pp)?1:-1;
  if(old&&!(old&a)&&!t[0])t[0]=k;
  if(left&&left!==x&&!t[1])t[1]=k;
  if(parity){if(last&&last!==parity&&!t[2])t[2]=k;last=parity;}
  old=a;left=x;
 }
 return t;
}
function audit(){
 const ans={n:0,loss_all:0,left_moves:0,parity:0,different:0,delay:0,only_left:0};let witness;
 for(let n=0;n<3**9;n++){
  let t=n;const w=Array.from({length:9},()=>{const j=t%3;t=Math.floor(t/3);return j;});
  const c=cuts(w);
  if(c[0]&&(!c[1]||c[1]>c[0]))throw Error("left witness");
  for(let k=5;k<=9;k++)if(cuts(w.slice(0,k)).some((x,i)=>x!==(c[i]<=k?c[i]:0)))throw Error("prefix");
  ans.n++;ans.loss_all+=c[0]>0;ans.left_moves+=c[1]>0;ans.parity+=c[2]>0;ans.different+=c[0]!==c[1];ans.delay+=c[0]>c[1];ans.only_left+=!c[0]&&!!c[1];
  if(c[0]>c[1]&&!witness)witness={w,c};
 }
 if(ans.parity!==918)throw Error('parity reference');
 return {...ans,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
