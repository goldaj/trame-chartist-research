function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:+a[1],h:+a[2],l:+a[3],c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}


function det(a,s){return (a[0]+s)*(a[3]+s)-(a[1]+s)*(a[2]+s)}
function valid(a){return a[0]+a[2]>0&&a[1]+a[3]>0}
function minArb(a,s,brute=false){let D=det(a,s),sg=Math.sign(D);if(!sg)return [0,null];let best=Infinity,strict=Infinity;
 let cells=brute?[0,1,2,3]:sg>0?[0,3]:[1,2];let b=a.slice();
 function rec(j,k){if(k>strict&&k>best)return;if(j===cells.length){if(valid(b)){let z=sg*det(b,s);if(z<=0)best=Math.min(best,k);if(z<0)strict=Math.min(strict,k)}return}
 let i=cells[j];for(let q=0;q<=a[i];q++){b[i]=a[i]-q;rec(j+1,k+q)}b[i]=a[i]}
 rec(0,0);return [Number.isFinite(best)?best:null,Number.isFinite(strict)?strict:null]}
let fixtures=0;for(let i=0;i<5**4;i++){let q=i,a=[];for(let j=0;j<4;j++){a.push(q%5);q=Math.floor(q/5)}if(!valid(a))continue;for(let s of [0,2]){if(det(a,s)===0)continue;A(String(minArb(a,s,true))===String(minArb(a,s,false)),"arbitrary exact");fixtures++}}
let rr=rows.filter(z=>z.d<Date.UTC(2020,0,1)),u=rr.map((r,i)=>i?+(r.c>rr[i-1].c):0),obs=[];for(let t=10;t<rr.length-1;t++)obs.push({d:rr[t+1].d,i:2*u[t]+u[t+1]});
let out=[];
for(let hi of [2015,2016,2017,2018,2019,2020]){let a=obs.filter(z=>z.d<Date.UTC(hi,0,1)),n=a.length,p=Array.from({length:4},()=>new Int32Array(n+1));for(let i=0;i<n;i++)for(let j=0;j<4;j++)p[j][i+1]=p[j][i]+ +(a[i].i===j);let cnt=p.map(q=>q[n]);
 for(let s of [0,2]){let D=det(cnt,s),sg=Math.sign(D),arb=minArb(cnt,s),prefix=null,block=null;
 function remain(i,k){return cnt.map((x,j)=>x-(p[j][i+k]-p[j][i]))}
 if(!sg){prefix=block={n:0,tie:true}}else{
 for(let k=1;k<=n-2;k++){let b=remain(0,k);if(valid(b)&&sg*det(b,s)<=0){prefix={n:k,tie:det(b,s)===0};break}}
 outer:for(let k=Math.max(1,arb[0]??n-1);k<=n-2;k++)for(let i=0;i+k<=n;i++){let b=remain(i,k),D1=det(b,s);if(valid(b)&&sg*D1<=0){block={n:k,tie:D1===0};break outer}}
 }
 A(!block||arb[0]===null||block.n>=arb[0],"lower bound");A(!block||!prefix||block.n<=prefix.n,"block contains prefix");out.push({hi,n,s,D,orientation:sg,arbitrary:arb[0],strict:arb[1],prefix,block})
 }}
return{fixtures,windows:out}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
