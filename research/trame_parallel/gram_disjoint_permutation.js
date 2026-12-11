// GRAM: stop when reordered readings each swap a different pair.
function support(w){
 const a=[0,1,2,3];
 for(const x of w){const i=+x;[a[i],a[i+1]]=[a[i+1],a[i]]}
 return a.reduce((m,x,i)=>m|((x!==i?1:0)<<i),0)
}
const shuffle=w=>w.filter((_,i)=>!(i%2)).concat(w.filter((_,i)=>i%2));
const transposition=m=>[3,5,6,9,10,12].includes(m);
function cut(w){
 for(let n=5;n<=Math.min(w.length,9);n+=2){
    let z=w.slice(0,n),a=support(z),b=support(shuffle(z));
    if(transposition(a)&&transposition(b)&&!(a&b))return [n,a,b];
 }
 return [0,0,0];
}
function audit(){
 let bins={},groups={},pairs={},seen={},causal=0,commuting=0,parity=0,collision=null;
 for(let i=0;i<3**9;i++){
    let w=i.toString(3).padStart(9,'0').split('');let [n,a,b]=cut(w);
    bins[n]=(bins[n]??0)+1;
    if(n){pairs[a+','+b]=(pairs[a+','+b]??0)+1;
      for(let v of ['0000','1111','2222'])if(String(cut(w.slice(0,n).concat(v.split(''))))!==String([n,a,b]))causal++;
    }
    for(let k=5;k<=9;k+=2){
      let z=w.slice(0,k),u=support(z),v=support(shuffle(z));
      if(!u||!v)parity++;
      // Both readers applying commuting toggles see the same odd-count mask.
      const toggle=z=>z.reduce((m,x)=>m^(1<<+x),0);
      if(toggle(z)!==toggle(shuffle(z)))commuting++;
      if(!transposition(u)||!transposition(v)||n&&n<k)continue;
      let key=[k,z[0],z.at(-1),[...z].sort().join(''),u].join(':');
      let same=Boolean(u&v), r={w:z.join(''),u,v,cut:n===k};
      if(same===r.cut)throw Error('logic');
      if(!collision&&seen[key]&&seen[key].cut!==r.cut)collision=[seen[key],r];
      seen[key]=r;
    }
 }
 if(!collision||causal||commuting||parity)throw Error('failed synthetic preconditions');
 return {fixtures:3**9,bins,pairs,collision,causal,commuting,parity};
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));
