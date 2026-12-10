function match(a,b){let js=[];for(let j=0;j<b.length;j++)if(a===b.slice(0,j)+b.slice(j+1))js.push(j);return js;}
function mark(w){let strict=0,any=0,loose=0;for(let n=7;n<=w.length;n+=2){
const k=(n-1)/2,a=w.slice(0,k),b=w.slice(k,n),p=match(a,b);if(a===a[0].repeat(k))continue;
if(p.length&&!loose)loose=n;if(p.some(j=>j>0&&j<k)&&!any)any=n;
if(p.length===1&&p[0]>0&&p[0]<k&&!strict)strict=n;
}return [strict,any,loose];}
function audit(){let n=0,s=0,a=0,witness=null,ages={};const old=new Map();for(let l=7;l<=15;l+=2)for(let i=0;i<2**l;i++){
const w=i.toString(2).padStart(l,"0"),f=mark(w);n++;s+=Boolean(f[0]);a+=Boolean(f[1]);if(f[0])ages[f[0]]=(ages[f[0]]||0)+1;
if(String(mark(w.replace(/[01]/g,q=>q==="0"?"1":"0")))!==String(f))throw Error("flip");
for(let j=7;j<=l;j+=2)if(String(mark(w.slice(0,j)))!==String(f.map(k=>k<=j?k:0)))throw Error("prefix");
const key=[l,w[0],w.at(-1),w.split("1").length-1,f[1],f[2]].join(":");let p=old.get(key);if(!witness&&p&&p.f[0]!==f[0])witness={A:p,B:{w,f},key};if(!p)old.set(key,{w,f});}return {n,s,a,ages,witness};}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
