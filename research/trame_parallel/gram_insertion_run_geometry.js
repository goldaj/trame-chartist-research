function brute(a,b){let js=[];for(let j=0;j<b.length;j++)if(a===b.slice(0,j)+b.slice(j+1))js.push(j);return js;}
function fast(a,b){let k=0;while(k<a.length&&a[k]===b[k])k++;if(a.slice(k)!==b.slice(k+1))return [];
let lo=k;while(lo>0&&b[lo-1]===b[k])lo--;return Array.from({length:k-lo+1},(_,i)=>i+lo);}
function audit(){let n=0,strict=0,different=0,same=0,ex=null;for(let l=3;l<=6;l++){const z=3**l,q=3**(l+1);for(let i=0;i<z;i++){const a=i.toString(3).padStart(l,"0");for(let j=0;j<q;j++){
const b=j.toString(3).padStart(l+1,"0"),x=brute(a,b),y=fast(a,b);n++;if(String(x)!==String(y))throw Error(a+" "+b);
if(x.length===1&&x[0]>0&&x[0]<l){strict++;let k=x[0];if(b[k-1]!==b[k+1]){different++;if(!ex)ex={a,b,k};}else same++;}}}}
return {n,strict,different,same,ex};}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
