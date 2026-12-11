// GRAM: causal competition between contiguous and interleaved palindrome parsers.
function parse(w){
 const c=Array(w.length+1).fill(Infinity),p=Array(w.length+1).fill(0);c[0]=0;
 let max=1;
 for(let j=1;j<=w.length;j++)for(let i=0;i<j;i++){
   let palindrome=true;
   for(let l=i,r=j-1;l<r;l++,r--)if(w[l]!==w[r]){palindrome=false;break}
   if(!palindrome)continue;
   max=Math.max(max,j-i);
   const v=c[i]+1,k=p[i]+(j-i>=2?1:0);
   if(v<c[j]||(v===c[j]&&k>p[j])){c[j]=v;p[j]=k}
 }
 return [c.at(-1),p.at(-1),max]
}
const evOdd=w=>w.filter((_,i)=>!(i%2)).concat(w.filter((_,i)=>i%2));
function examine(w){let a=parse(w),b=parse(evOdd(w));return [a,b]}
function cut(w){
 for(let n=6;n<=Math.min(w.length,10);n+=2){
    let [a,b]=examine(w.slice(0,n));
    if(a[1]>=2&&b[1]>=2&&Math.abs(a[0]-b[0])>=2)return [n,Math.sign(a[0]-b[0])];
 }
 return [0,0]
}
function audit(){
 const bins={},groups={},seen={}; let collision=null,violations=0;
 for(let i=0;i<3**10;i++){
    let w=i.toString(3).padStart(10,'0').split('');let [n,side]=cut(w);
    bins[n]=(bins[n]??0)+1;groups[n+','+side]=(groups[n+','+side]??0)+1;
    if(n){let a=w.slice(0,n);let key=[n,a[0],a.at(-1),[...a].sort().join(''),parse(a)[2]].join(':');
     if(!collision&&seen[key]?.side===-side)collision=[seen[key],{w:a.join(''),side,parse:examine(a)}];
     seen[key]={w:a.join(''),side,parse:examine(a)};
     for(let v of ['0000','1111','2222'])if(String(cut(a.concat(v.split(''))))!==String([n,side]))violations++;
    }
 }
 if(!collision||violations)throw Error('missing separation or noncausal');
 return {fixtures:3**10,bins,groups,collision,violations};
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));
