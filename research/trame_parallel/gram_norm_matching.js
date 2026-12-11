// GRAM: distance comparison in a two-by-two temporal matching.
const pt=i=>[i>>2,i&3];
const dist=(a,b)=>{const x=Math.abs((a>>2)-(b>>2)),y=Math.abs((a&3)-(b&3));return [x+y,Math.max(x,y)]};
function compare(a,b,c,d){
 const u=dist(a,c),v=dist(b,d),s=dist(a,d),t=dist(b,c);
 return [u[0]+v[0]-s[0]-t[0],u[1]+v[1]-s[1]-t[1]]
}
const table=new Int8Array(16**4);
for(let i=0;i<table.length;i++){
 const [x,y]=compare(i>>12,(i>>8)&15,(i>>4)&15,i&15);
 table[i]=x*y<0?Math.sign(x):0;
}
function cut(w){
 for(let n=4;n<=Math.min(w.length,5);n++){
   let k=(w[0]<<12)|(w[1]<<8)|(w[n-2]<<4)|w[n-1];
   if(table[k])return [n,table[k]];
 }
 return [0,0]
}
function audit(){
 const bins=[0,0,0,0,0,0],orient={},seen={},signs={};let witness=null,symmetry=0,appends=0,collisions=0;
 for(let a=0;a<16;a++)for(let b=0;b<16;b++)for(let c=0;c<16;c++)for(let d=0;d<16;d++){
    const [x,y]=compare(a,b,c,d),[p,q]=compare(a,b,d,c);
    if(p!==-x||q!==-y)symmetry++;
    orient[[Math.sign(x),Math.sign(y)]]=(orient[[Math.sign(x),Math.sign(y)]]??0)+1;
    const k=JSON.stringify([[a>>2,b>>2].sort(),[a&3,b&3].sort(),[c>>2,d>>2].sort(),[c&3,d&3].sort()]);
    const r={points:[a,b,c,d].map(pt),deltas:[x,y],close:x*y<0};
    if(seen[k]&&seen[k].close!==r.close){collisions++;if(!witness)witness=[seen[k],r]}
    seen[k]=r;
    for(let e=0;e<16;e++){const [n,dir]=cut([a,b,c,d,e]);bins[n]++;if(n)signs[dir]=(signs[dir]??0)+1;}
    if(x*y<0)for(let f of [0,5,10,15])if(String(cut([a,b,c,d,f]))!==String([4,Math.sign(x)]))appends++;
 }
 if(!witness||symmetry||appends)throw Error('failed synthetic preconditions');
 return {fixtures:16**5,bins,orient,signs,witness,symmetry,appends,collisions}
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));
