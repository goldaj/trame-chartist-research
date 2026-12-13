const A=x=>{if(!x)throw Error("fixture");};
function step(k,c,word="+-+") {if(k===3)return 3; return k+(c===word[k]?1:0);}
function greedy(s,n=1) {
 let k=0;
 for(let i=0;i<s.length;i++){
   k=step(k,s[i]);
   if(k===3){if(--n===0)return i+1;k=0;}
 }
 return 0;
}
function flip(c) {return c==="+"?"-":"+";}
function exact(s,word="+-+") {
  let cost=[0, Infinity, Infinity];
  for(let i=0;i<s.length;i++) {
   let next=[Infinity, Infinity, Infinity];
   for(let j=0;j<3;j++)
    for(const c of ["+","-"]) {
      let u=step(j,c,word);
      if(u!==3)next[u]=Math.min(next[u],cost[j]+(c!==s[i]));
    }
   cost=next;
   if(Math.min(...cost)>1)return i+1;
  }
  return 0;
}
function oracle(s){
 if(!greedy(s))return false;
 for(let j=0;j<s.length;j++)if(!greedy(s.slice(0,j)+flip(s[j])+s.slice(j+1)))return false;
 return true;
}
A(exact("+-+-+")===5&&greedy("+-+-+",2)===0&&exact("+++--")===0);
const r={words:4096,prefix_checks:0,plain:0,robust:0,disjoint:0,robust_not_disjoint:0,robust_earlier_than_disjoint:0,delay_plain_sum:0,delay_disjoint_sum:0};
for(let m=0;m<r.words;m++){
 const s=Array.from({length:12},(_,i)=>(m>>i)&1?"+":"-").join("");
 const a=greedy(s), b=exact(s), c=greedy(s,2);
 r.plain+=+(!!a);r.robust+=+(!!b);r.disjoint+=+(!!c);
 if(b){r.delay_plain_sum+=b-a;if(!c)r.robust_not_disjoint++;else {A(c>=b);r.delay_disjoint_sum+=c-b;r.robust_earlier_than_disjoint+=+(c>b);}}
 if(c)A(b);
 const mirror=Array.from(s,flip).join("");
 // Compare the explicit dual transition function.
 A(b===exact(mirror,"-+-"));
 for(let i=0;i<=12;i++){
  const p=s.slice(0,i), q=exact(p);
  A(Boolean(q)===oracle(p));
  A(q===(b&&b<=i?b:0));
  r.prefix_checks++;
 }
}
console.log(JSON.stringify(r,null,2));