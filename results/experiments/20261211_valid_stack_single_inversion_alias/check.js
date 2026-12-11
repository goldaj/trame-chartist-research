const W=8;
function tree(w){
 if(w.length<2)return w;
 let j=w.indexOf(Math.max(...w));
 return tree(w.slice(0,j)).concat(tree(w.slice(j+1)),[w[j]]);
}
function inv(w){
 let n=0;for(let i=0;i<w.length;i++)for(let j=i+1;j<w.length;j++)n+=+(w[i]>w[j]);return n;
}
function cuts(w){
 let t=0,u=0,one=0;for(let i=3;i<=w.length;i++){
   let p=tree(w.slice(0,i)),n=inv(p);
   if(!n)continue;
   if(!one)one=i;
   if(!u&&n===1)u=i;
   if(!t&&inv(tree(p))===0)t=i;
 }
 return [t,u,one];
}
function audit(){
 const lev={};let counterexample=null,grown=null,closed=0,moved=0,unequal=0;
 for(let id=0;id<4**W;id++){
   const w=Array.from({length:W},(_,i)=>W*((id>>2*i)&3)+i), [t,u,o]=cuts(w);
   closed+=+(t>0);moved+=+(t!==o);unequal+=+(t!==u);
   if(t!==u)counterexample??={w,t,u,o};
 }
 for(let n=3;n<=8;n++){
   const a=Array.from({length:n},(_,i)=>i), out={all:0,closed:0,unequal:0,changes_to_origin:0};
   function rec(k){
     if(k===n){const [t,u,o]=cuts(a);
       out.all++;out.closed+=+(t>0);out.unequal+=+(t!==u);out.changes_to_origin+=+(t!==o);
       if(t!==u)grown??={w:a.slice(),t,u,o};
       return;
     }
     for(let i=k;i<n;i++){[a[k],a[i]]=[a[i],a[k]];rec(k+1);[a[k],a[i]]=[a[i],a[k]];}
   }
   rec(0);lev[n]=out;
 }
 return {four_letter:{checked:4**W,closed,moved,unequal,counterexample},permutations:lev,first_perm:grown};
}

console.log(JSON.stringify(audit(),null,2));
