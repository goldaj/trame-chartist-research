// GRAM: a confirmed pulse admits a new equal-cost rhythm.
const W=16,GRID=[2,3,4,5].flatMap(p=>Array.from({length:p},(_,q)=>[p,q]));
const expected=([p,q],i)=>Number(i%p===q);
const rawfit=w=>{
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
const cache=new Map();const fit=w=>{if(!cache.has(w))cache.set(w,rawfit(w));return cache.get(w)};
function cut(w){
 for(let j=7;j<=Math.min(W,w.length);j++){
   const a=fit(w.slice(0,j-1)),b=fit(w.slice(0,j)),x=Number(w[j-1]);
   if(a.mask===(1<<x)&&b.mask===3&&a.err===b.err&&b.win.some(g=>!a.win.some(h=>g[0]===h[0]&&g[1]===h[1]))&&b.win.some(g=>b.win.some(h=>g[0]!==h[0]&&expected(g,j)!==expected(h,j))))return [j,x,a,b];
 }
 return [0,0,null,null]
}

function auditAdmission(){
 const bins={},pulse={},examples={};let closure=0,necessary=0,already=0,checked=0;
 for(let i=0;i<1<<W;i++){
    const w=i.toString(2).padStart(W,'0'), [n,x,a,b]=cut(w);
    bins[n]=(bins[n]??0)+1;
    if(!n)continue;closure++;
    pulse[x]=(pulse[x]??0)+1;
    const id=g=>g.join(',');
    const old=new Set(a.win.map(id)),kept=b.win.filter(g=>old.has(id(g))),fresh=b.win.filter(g=>!old.has(id(g)));
    if(kept.length!==a.win.length||!fresh.length)throw Error('lost old optimum');
    for(let g of fresh){
       const prior=w.slice(0,n-1),count=[...prior].filter(x=>x==='1').length;
       const grid=[...prior].map((_,j)=>expected(g,j));
       const d=grid.reduce((a,b)=>a+b,0)-count;
       const cost=grid.reduce((s,x,j)=>s+Number(x!==+prior[j]),0);
       if(d!==2*x-1||expected(g,n-1)===x||cost!==a.err-1)throw Error('admission certificate');
       checked++;
    }
    const split=kept.some(g=>kept.some(h=>g[0]!==h[0]&&expected(g,n)!==expected(h,n)));
    if(split)already++;else necessary++;
    if(!examples[x])examples[x]={w:w.slice(0,n),a,b,kept,fresh};
 }
 if(Object.entries(bins).filter(([k])=>+k>0&&+k<=12).reduce((s,[_,n])=>s+n,0)!==321*16)throw Error('baseline mismatch');
 return {fixtures:1<<W,bins,pulse,closure,necessary,already,checked,examples};
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(auditAdmission(),null,2));
