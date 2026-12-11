// VALID: independently retain all optimum intervals and check the common-core update.
function calc(w,sgn){
 const prefix=[0];for(let x of w)prefix.push(prefix.at(-1)+sgn*(+x-1));
 const all=[];
 for(let i=0;i<w.length;i++)for(let j=i+2;j<=w.length;j++){
    const d=prefix[j]-prefix[i];if(d>0)all.push([i,j,d,d*2520/(j-i)]);
 }
 if(!all.length)return null;
 return [2,3].map(k=>{
    const value=Math.max(...all.map(x=>x[k])),I=all.filter(x=>x[k]===value);
    const start=Math.max(...I.map(x=>x[0])),end=Math.min(...I.map(x=>x[1]));
    return {value,I,start,end,valid:start<end}
 })
}
const both=([a,b])=>Math.max(a.start,b.start)<Math.min(a.end,b.end);
function audit(){
 let n=0,steps=0,pre=0,flatOverlap=0,loss=0,nonflat=0,checks=0,witness={},flatByFamily={};
 const reasons={both_empty:0,amp_empty:0,rate_empty:0,neither_empty:0};
 for(let k=5;k<=9;k++)for(let i=0;i<3**k;i++){
   const w=i.toString(3).padStart(k,'0');n++;
   for(let sg of [1,-1]){
     steps++;const a=calc(w.slice(0,-1),sg),b=calc(w,sg);
     if(!a||!b)continue;
     for(let q=0;q<2;q++){
       if(a[q].value!==b[q].value)continue;
       checks++;
       const newStarts=b[q].I.filter(x=>x[1]===k).map(x=>x[0]);
       if(b[q].end!==a[q].end||b[q].start!==Math.max(a[q].start,...newStarts))throw Error('flat witness update');
     }
     if(!both(a))continue;
     pre++;const flat=a.every((x,j)=>x.value===b[j].value);
     if(flat)flatOverlap++;
     if(both(b))continue;
     if(!flat){nonflat++;continue}
     loss++;const [u,v]=b;
     const key=!u.valid?(!v.valid?'both_empty':'amp_empty'):(!v.valid?'rate_empty':'neither_empty');
     reasons[key]++;if(!witness[key])witness[key]={w,sign:sg,old:a,new:b};
     const cats=a.map((x,j)=>b[j].I.length>x.I.length?1:0).join('');
     flatByFamily[cats]=(flatByFamily[cats]??0)+1;
   }
 }
 if(reasons.neither_empty||!loss)throw Error('original count not reproduced or no near events');
 return {distinct_prefixes:n,steps,pre,flatOverlap,loss,nonflat,checks,reasons,flatByFamily,witness};
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));
