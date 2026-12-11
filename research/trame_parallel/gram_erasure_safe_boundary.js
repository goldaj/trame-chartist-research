function run(){
function one(x){
 let s=0;for(let i=0;i<x.length;i++){s+=x[i];if(Math.abs(s)>=3)return [i+1,Math.sign(s)];}
 return [0,0];
}
function robust(w){
 let S=[[0,0,0]];
 for(let i=0;i<w.length;i++){
    const T=new Map(),l=w[i]===null?[-1,0,1]:[w[i]];
    for(const z of S)for(const d of l){
      const p=z[1]?z:[z[0]+d,Math.abs(z[0]+d)>=3?i+1:0,Math.abs(z[0]+d)>=3?Math.sign(z[0]+d):0];
      T.set(p.join("/"),p);
    }
    S=[...T.values()];
    if(S.every(a=>a[1]===i+1&&a[2]===S[0][2]))return [i+1,S[0][2]];
    if(S.every(a=>a[1]))return [0,0];
 }
 return [0,0];
}
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const C={cases:0,possible_in_some:0,robust:0,robust_after_gap:0,imputed:0,imputed_unverified:0,witness:null};
for(let n=0;n<3**7;n++){
 let k=n;const x=Array.from({length:7},()=>{const v=k%3;k=Math.floor(k/3);return v-1;});
 for(let j=0;j<x.length;j++){
    const v=[...x];v[j]=null;
    const pool=[-1,0,1].map(z=>one(v.map((a,i)=>i===j?z:a)));
    const ref=pool.every(z=>eq(z,pool[0]))?pool[0]:[0,0],z=robust(v),y=pool[1];
    if(!eq(z,ref))throw Error("state and completions disagree");
    if(z[0]&&!eq(z,robust(v.slice(0,z[0]).concat([1,-1]))))throw Error("future moved first hit");
    C.cases++;C.robust+=+(z[0]>0);C.robust_after_gap+=+(z[0]>j+1);C.imputed+=+(y[0]>0);
    C.possible_in_some+=+pool.some(a=>a[0]>0);C.imputed_unverified+=+(y[0]>0&&!z[0]);
    if(y[0]&&!z[0]&&C.witness===null)C.witness={values:v,completions:pool};
 }
}
return C;
}
console.log(JSON.stringify(run(), null, 2));
