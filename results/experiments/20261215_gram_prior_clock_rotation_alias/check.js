function experiment(){
const bits=Array.from({length:256},(_,i)=>Array.from({length:8},(_,h)=>(i>>h)&1));
const out={cases:0,changedReference:0,fieldAliased:[0,0,0,0],aliasedWhenReferenceChanged:[0,0,0,0],entireAlias:0,entireAliasWhenChanged:0,constantBody:0,constantBodyTotalAlias:0,example:null};
const sum=(a)=>a.reduce((x,y)=>x+y,0);
for(const V of bits)for(const W of bits){
 const s=V.map(x=>2*x-1),R=W.slice(4).concat(W.slice(0,4)),changed=W.some((x,i)=>x!==R[i]);
 const F=(p)=>{const a=p.map(x=>1-x),b=a.map((x,i)=>x*s[i]);return[sum(a),sum(b),sum(a.slice(4)),sum(b.slice(4))];};
 const a=F(W),b=F(R),eq=a.map((x,i)=>x===b[i]);
 if(!eq[0])throw Error("global sum must stay invariant");
 out.cases++;out.changedReference+=+changed;
 for(let j=0;j<4;j++){out.fieldAliased[j]+=+eq[j];if(changed)out.aliasedWhenReferenceChanged[j]+=+eq[j];}
 if(eq.every(Boolean)){out.entireAlias++;if(changed){out.entireAliasWhenChanged++;if(!out.example)out.example={sign:s,prior:W,rotated:R,fields:a};}}
 if(s.every(x=>x===s[0])){out.constantBody++;out.constantBodyTotalAlias+=+eq[1];}
}
return out;
}
console.log(JSON.stringify(experiment(), null, 2));
