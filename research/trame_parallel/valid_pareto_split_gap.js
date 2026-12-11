const A=[-2,-1,1,2];
function front(w,n){
 const x=w.slice(0,n),T=x.reduce((s,v)=>s+v,0),V=x.reduce((s,v)=>s+Math.abs(v),0);let a=0,b=0;
 const pts=x.slice(0,-1).map(z=>{a+=z;b+=Math.abs(z);return [Math.abs(T-2*a),Math.abs(V-2*b)];});
 const ok=pts.map(([a,b])=>!pts.some(([c,d])=>c<=a&&d<=b&&(c<a||d<b)));
 const set=ok.flatMap((v,i)=>v?[i+1]:[]);
 const gap=set.length>0&&set.at(-1)-set[0]+1>set.length;
 const p0=Math.min(...pts.map(row=>row[0])),v0=Math.min(...pts.map(row=>row[1]));
 const disagreement=!pts.some(([s,t])=>s===p0&&t===v0);
 const uniqueEqualWeight=pts.filter(([s,t])=>s+t===Math.min(...pts.map(([q,r])=>q+r))).length===1;
 return {set,gap,disagreement,uniqueEqualWeight};
}
function cuts(w){
 let a=0,b=0,c=0,d=0,old=front(w,4),kind=0;
 for(let n=5;n<=w.length;n++){
  const t=front(w,n);
  if(!a&&t.gap&&!old.gap){a=n;kind=+t.uniqueEqualWeight;}
  if(!b&&t.gap)b=n;
  if(!c&&t.disagreement)c=n;
  if(!d&&t.set.length>=2)d=n;
  old=t;
 }
 return [a,b,c,d,kind];
}
function sorted(w){
 const a=w.reduce((x,y)=>x+y),b=w.reduce((x,y)=>x+Math.abs(y),0);
 const q=[];let x=0,y=0;
 for(let i=0;i<w.length-1;i++){x+=w[i];y+=Math.abs(w[i]);q.push([Math.abs(a-2*x),Math.abs(b-2*y),i+1]);}
 q.sort((r,t)=>r[0]-t[0]||r[1]-t[1]||r[2]-t[2]);
 let min=Infinity,stem=-1,acc=[];
 for(const p of q){
  if(p[1]<min){min=p[1];stem=p[0];acc.push(p[2]);}
  else if(p[1]===min&&p[0]===stem)acc.push(p[2]);
 }
 return acc.sort((a,b)=>a-b);
}
function audit(){
 let n=0,four=0,all=0,gapWithCentre=0,skips=0;
 for(let a=0;a<4**8;a++){
  const w=Array.from({length:8},(_,i)=>A[(a>>(2*i))&3]);let k=0;
  for(let m=4;m<=8;m++){
   const v=w.slice(0,m),p=sorted(v);
   const p2=sorted(v.map(x=>-x)),pr=sorted(v.slice().reverse()).map(x=>m-x).reverse();
   if(p.join()!==front(v,m).set.join()||p.join()!==p2.join()||p.join()!==pr.join())throw Error("frontier mismatch");
   const gap=p.at(-1)-p[0]+1>p.length;n++;
   if(m===4&&gap)four++;
   if(m>=5&&gap&&!k){k=m;all++;skips+=p.at(-1)-p[0]+1-p.length;if(p.includes(m>>1))gapWithCentre++;}
  }
  if(k!==cuts(w)[0])throw Error("guard mismatch");
 }
 return {checks:n,gap_at_4:four,words_with_first_after4:all,gap_with_even_cut_selected:gapWithCentre,skipped_at_first:skips};
}
console.log(JSON.stringify(audit(),null,2));