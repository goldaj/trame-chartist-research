function run(){
function cut(s,policy){
 let q=[],deep=false,outer=0;
 for(let i=0;i<s.length;i++){
   const k=s[i];
   if(k===null){q=[];deep=false;continue;}
   if(policy===0&&k[0]&&k[1])continue;
   for(const j of (policy===2?[1,0]:[0,1])){
      const x=k[j],z=j+1;if(!x)continue;
      if(x>0){
        if(q.includes(z)){q=[];deep=false;}
        if(!q.length)outer=z;
        q.push(z);deep||=q.length===2;
      }else if(!q.length||q.at(-1)!==z){q=[];deep=false;}
      else {q.pop();if(!q.length&&deep)return [i+1,outer];}
   }
 }
 return [0,0];
}
function compare(s){
 let a=cut(s,1),b=cut(s,2);
 return a[0]&&a[0]===b[0]?[a[0],a[1]===b[1]?a[1]:0]:[0,0];
}
function check(v){if(!v)throw Error("fixture failed")}
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
check(eq(compare([[1,1],[-1,-1]]),[0,0]));
check(eq(compare([[1,1],[0,-1],[-1,0]]),[0,0]));
check(eq(compare([[1,0],[0,1],[0,-1],[-1,0]]),[4,1]));
check(eq(compare([[1,0],[0,1],null,[0,-1],[-1,0]]),[0,0]));
const alpha=[-1,0,1].flatMap(a=>[-1,0,1].map(b=>[a,b]));
const C={words:9**5,skip_ties:0,a_first:0,b_first:0,consensus_clock:0,consensus_without_type:0,consensus_only:0,skip_only:0};
for(let n=0;n<C.words;n++){
 let k=n;const s=Array.from({length:5},()=>{const v=alpha[k%9];k=Math.floor(k/9);return v;});
 const a=cut(s,1),b=cut(s,2),z=compare(s),w=cut(s,0),rev=compare(s.map(x=>[x[1],x[0]]));
 check(rev[0]===z[0]&&rev[1]===(z[1]?3-z[1]:0));
 if(s.every(x=>!(x[0]&&x[1])))check(eq(a,b)&&eq(a,w));
 if(z[0])check(eq(z,compare(s.slice(0,z[0]).concat([[-1,-1]]))));
 C.skip_ties+=+(w[0]>0);C.a_first+=+(a[0]>0);C.b_first+=+(b[0]>0);C.consensus_clock+=+(z[0]>0);
 C.consensus_without_type+=+(z[0]>0&&!z[1]);C.consensus_only+=+(z[0]>0&&!w[0]);C.skip_only+=+(w[0]>0&&!z[0]);
}
return C;
}
console.log(JSON.stringify(run(), null, 2));
