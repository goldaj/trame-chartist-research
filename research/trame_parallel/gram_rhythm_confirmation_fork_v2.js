// GRAM: a confirmed pulse admits a new equal-cost rhythm.
const W=12,GRID=[2,3,4,5].flatMap(p=>Array.from({length:p},(_,q)=>[p,q]));
const expected=([p,q],i)=>Number(i%p===q);
const fit=w=>{
 const ones=[...w].filter(x=>x==='1').length;
 if(ones<2)return {err:Infinity,win:[],mask:0};
 let err=Infinity,win=[],mask=0;
 for(let g of GRID){
    let hits=0,e=0;
    for(let i=0;i<w.length;i++){let b=expected(g,i);hits+=b;e+=b!==Number(w[i]);}
    if(hits!==ones)continue;
    if(e<err){err=e;win=[];mask=0;}
    if(e===err){win.push(g);mask|=1<<expected(g,w.length)}
 }
 return {err,win,mask}
};
function cut(w){
 for(let j=7;j<=Math.min(W,w.length);j++){
   const a=fit(w.slice(0,j-1)),b=fit(w.slice(0,j)),x=Number(w[j-1]);
   if(a.mask===(1<<x)&&b.mask===3&&a.err===b.err&&b.win.some(g=>!a.win.some(h=>g[0]===h[0]&&g[1]===h[1]))&&b.win.some(g=>b.win.some(h=>g[0]!==h[0]&&expected(g,j)!==expected(h,j))))return [j,x,a,b];
 }
 return [0,0,null,null]
}
function audit(){
 let bins={},pulse={},seen={},stability=0,witness=null,opens=null;
 for(let i=0;i<1<<W;i++){
    const w=i.toString(2).padStart(W,'0'), [n,x,a,b]=cut(w);
    bins[n]=(bins[n]??0)+1;
    if(n){pulse[x]=(pulse[x]??0)+1;
      const z=w.slice(0,n);
      const old=new Set(a.win.map(g=>String(g)));
      const adm=b.win.filter(g=>!old.has(String(g)));
      if(!adm.length)throw Error('no new admissible rhythm');
      if(!opens)opens={w:z,previous:a,now:b,admitted:adm};
      for(let s of ['0000','1111'])if(cut(z+s)[0]!==n)stability++;
    }
    for(let k=7;k<=W&&!witness;k++){
       if(n&&n<k)break;
       const z=w.slice(0,k), key=[k,z[0],z.at(-1),[...z].filter(c=>c==='1').length].join(',');
       let r={w:z,close:n===k};
       if(seen[key]&&seen[key].close!==r.close)witness=[seen[key],r];
       seen[key]=r;
    }
 }
 if(!opens||!witness||stability)throw Error('failed synthetic preconditions');
 return {fixtures:1<<W,bins,pulse,opens,witness,stability}
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));
