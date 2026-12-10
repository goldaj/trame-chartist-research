const maps=[[1,2,0],[2,0,1],[0,0,2],[0,1,1]];
const size=x=>new Set(x).size;
function cut(word){
 let f=[0,1,2],r=f.slice(),a=0,b=0,c=0;
 for(let i=0;i<word.length;i++){
   const m=maps[word[i]];
   f=f.map(j=>m[j]);r=m.map(j=>r[j]);
   const p=size(f)===1,q=size(r)===1;
   if(!a&&p&&!q)a=i+1;if(!b&&q&&!p)b=i+1;if(!c&&p&&q)c=i+1;
 }
 return [a,b,c];
}
function audit(){
 const ans={words:0,forward_only:0,reverse_only:0,bilateral:0,any_diff:0,groups_mixed:0},gs=new Map();
 let fixture;
 function direct(w){return size([0,1,2].map(k=>w.reduce((a,j)=>maps[j][a],k)))===1;}
 for(let n=0;n<16384;n++){
   const w=Array.from({length:7},(_,i)=>(n>>(2*i))&3), z=cut(w), key=w.slice().sort().join('');
   ans.words++;ans.forward_only+=z[0]>0;ans.reverse_only+=z[1]>0;ans.bilateral+=z[2]>0;ans.any_diff+=z[0]!==z[1];
   const q=[0,0,0];
   for(let k=1;k<=7;k++){
     const v=w.slice(0,k),f=direct(v),r=direct(v.slice().reverse());
     [f&&!r,r&&!f,r&&f].forEach((a,i)=>{if(!q[i]&&a)q[i]=k;});
     if(cut(v).some((a,i)=>a!==(z[i]<=k?z[i]:0)))throw Error("prefix");
   }
   if(q.some((a,i)=>a!==z[i]))throw Error("direct");
   const a=gs.get(key)||new Map();
   if(!a.has(z[0]))a.set(z[0],w);
   if(!fixture&&a.size>1)fixture=[...a.values()];
   gs.set(key,a);
 }
 ans.groups_mixed=[...gs.values()].filter(x=>x.size>1).length;
 return {...ans,fixture:fixture.map(word=>({word,cut:cut(word)}))};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
