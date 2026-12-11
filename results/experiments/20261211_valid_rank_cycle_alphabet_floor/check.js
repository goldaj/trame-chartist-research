function multisets(L,n){let out=[];function go(w,min){if(w.length===n){out.push(w.slice());return;}for(let v=min;v<L;v++){w.push(v);go(w,v);w.pop();}}go([],0);return out;}
function cmp(a,b){let s=0;for(let x of a)for(let y of b)s+=Math.sign(x-y);return s;}
function perms(a){let out=[];function go(w,p){if(!p.length){out.push(w);return;}for(let j=0;j<p.length;j++)if(!j||p[j]!==p[j-1])go(w.concat(p[j]),p.slice(0,j).concat(p.slice(j+1)));}go([],a);return out;}
function reachable(a,b,c,k){if(k===6)return null;
 for(let A of perms(a))for(let B of perms(b))for(let C of perms(c)){
    const w=Array.from({length:k},(_,i)=>[A,B,C][i%3][Math.floor(i/3)]);
    let pre=null;
    for(let n=6;n<k;n++){
       const q=[0,1,2].map(j=>w.slice(0,n).filter((_,i)=>i%3===j));
       const p=q.map((x,j)=>Math.sign(cmp(x,q[(j+1)%3])));
       if(p.every(x=>x!==0)&&!(p[0]===p[1]&&p[1]===p[2]))pre??=n;
    }
    if(pre!==null)return {w,pre};
 }return null;
}
function audit(){
 let lines=[], first=null;
 for(let L=3;L<=6;L++){
   const choices=[0,0,multisets(L,2),multisets(L,3)];
   for(let k=6;k<=9;k++){
     const [a,b,c]=[0,1,2].map(j=>choices[Math.floor((k+2-j)/3)]);
     let count=0,witness=null,causal=null;
     for(let A of a)for(let B of b)for(let C of c){
       const x=Math.sign(cmp(A,B));if(!x||Math.sign(cmp(B,C))!==x||Math.sign(cmp(C,A))!==x)continue;
       count++;witness??=[A,B,C];causal??=reachable(A,B,C,k);
     }
     if(causal)first??={L,k,...causal};
     lines.push({L,k,total:a.length*b.length*c.length,count,witness,causal});
   }
 }return {lines,first};
}
console.log(JSON.stringify(audit(),null,2));
