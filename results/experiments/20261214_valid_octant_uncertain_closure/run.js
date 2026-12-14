const A=[[0],[2],[5],[0,6],[2,3],[5,8]];
const bits=x=>x===8?0:1<<x;
const hit=Array.from({length:256},(_,m)=>{
 let a=[];for(let i=0;i<8;i++)if(m&(1<<i))a.push(i);
 return a.length>0&&a.every((x,j)=>(a[j+1]??a[0]+8)-x<4);
});
function exact(w){
 let S=new Set([0]),T=new Set();
 w.forEach((xs,i)=>{
   let V=new Set();for(let m of S)for(let x of xs){let n=m|bits(x);if(hit[n])T.add(i+1);else V.add(n);}S=V;
 });if(S.size)T.add(w.length+1);return T;
}
function brute(w,i=0,m=0){
 if(hit[m])return [i];
 if(i===w.length)return [i+1];
 return w[i].flatMap(x=>brute(w,i+1,m|bits(x)));
}
function gate(w,union){
 let m=0;
 for(let i=0;i<w.length;i++){let xs=w[i].map(bits);
   m|=xs.reduce((a,b)=>union?a|b:a&b);if(hit[m])return i+1;
 }
 return w.length+1;
}
let c={words:0,impossible:0,possible_not_guaranteed:0,guaranteed:0,guaranteed_clock_varies:0,union_early:0,union_false_positive:0,intersection_late:0,intersection_missed_guarantee:0};
let fixtures={};function check(v,s){if(!v)throw Error(s);}
for(let i=0;i<6**5;i++){
 let k=i,w=Array.from({length:5},()=>{let x=A[k%6];k=Math.floor(k/6);return x});
 let S=exact(w),B=new Set(brute(w));
 check(S.size===B.size&&[...B].every(t=>S.has(t)),"exact times");
 let lo=Math.min(...S),hi=Math.max(...S),u=gate(w,true),l=gate(w,false);
 check(u<=lo&&hi<=l,"interval bounds");
 c.words++;c.impossible+=+(lo===6);c.possible_not_guaranteed+=+(lo<6&&hi===6);c.guaranteed+=+(hi<6);
 c.guaranteed_clock_varies+=+(hi<6&&hi>lo);c.union_early+=+(u<lo);c.union_false_positive+=+(u<6&&lo===6);
 c.intersection_late+=+(hi<l);c.intersection_missed_guarantee+=+(hi<6&&l===6);
 if(u<6&&lo===6&&!fixtures.union)fixtures.union={w,times:[...S],u,l};
 if(hi<6&&l===6&&!fixtures.intersection)fixtures.intersection={w,times:[...S].sort(),u,l};
}
console.log(JSON.stringify({counts:c,fixtures},null,2));
