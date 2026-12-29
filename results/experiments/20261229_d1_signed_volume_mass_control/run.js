function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

















const names=["LAST","COUNT","PRICE","VOLUME","FLAT","CONTRAST","CONTRAST-FLAT","LAST-CONTRAST","LAST-CONTRAST-FLAT","COND-ROT","GLOBAL-ROT"],sizes=[2,18,5,5,4,5,20,10,40,40,40];
function band(x){return x<-.25?0:x<0?1:x===0?2:x<=.25?3:4}
function mb(x){return x===0?0:x<=.125?1:x<=.25?2:3}
function residual(r,v){
 let a=sum(r.map(Math.abs)),w=sum(v);
 if(a===0||w===0)return[0,0,w?1:0,0];
 let p=sum(r)/a,b=sum(r.map((x,j)=>Math.sign(x)*v[j]))/w,f=sum(r.map((x,j)=>x===0?v[j]:0))/w;
 let plus=sum(r.map((x,j)=>x>0?Math.abs(x)/a-v[j]/w:0)),minus=sum(r.map((x,j)=>x<0?Math.abs(x)/a-v[j]/w:0));
 A(Math.abs(plus+minus-f)<1e-10,"mass identity");A(Math.abs(plus-minus-(p-b))<1e-10,"contrast");
 return[p,b,f,p-b]
}
function f(i,rs){
 let r=Array.from({length:8},(_,k)=>(rs[i-7+k].c-rs[i-8+k].c)/rs[i-8+k].c),v=rs.slice(i-7,i+1).map(z=>z.v);
 let inds=r.map((x,j)=>x===0?-1:j).filter(j=>j>=0),u=v.slice();inds.forEach((j,k)=>u[j]=v[inds[(k+inds.length-1)%inds.length]]);
 let x=residual(r,v),cr=residual(r,u),gr=residual(r,[v[7],...v.slice(0,7)]);
 A(Math.abs(x[2]-cr[2])<1e-12,"conditional mass");
 let last=+(r[7]>0),count=sum(r.map(t=>+(t>0))),m=mb(x[2]),k=band(x[3]),k2=band(cr[3]),k3=band(gr[3]);
 return[last,9*last+count,band(x[0]),band(x[1]),m,k,4*k+m,5*last+k,20*last+4*k+m,20*last+4*k2+m,20*last+4*k3+mb(gr[2])]
}
let fixtures=0;for(let z=0;z<729;z++){let r=Array.from({length:6},(_,i)=>Math.floor(z/3**i)%3-1);for(let n=1;n<64;n++){let v=r.map((_,i)=>(n>>i)&1);if(!r.some(Boolean))continue;let x=residual(r,v),inds=r.map((x,j)=>x?j:-1).filter(j=>j>=0),u=v.slice();inds.forEach((j,k)=>u[j]=v[inds[(k+inds.length-1)%inds.length]]);A(Math.abs(x[2]-residual(r,u)[2])<1e-12,"fixture");fixtures++}}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let k=f(i,rows);A(k.every((v,j)=>v>=0&&v<sizes[j]),"alphabet");if(i%31===0){A(JSON.stringify(k)===JSON.stringify(f(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}


let windows=[];for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end),fit0=fit(tr);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");
let all=names.map((_,j)=>te.map(z=>+(fit0[j][z.k[j]]>.5))),active=all.map(d=>d.filter((x,i)=>x!==all[0][i]).length);
let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
const results=all.map((d,j)=>{let ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),active:active[j],vsLAST:compare(0),vsCOUNT:compare(1),vsPRICE:compare(2),vsFLAT:compare(4),vsCOND:compare(9),vsGLOBAL:compare(10)}});
let flat=te.filter(z=>z.k[4]!==0).length,changesCond=te.filter(z=>z.k[8]!==z.k[9]).length,changesGlobal=te.filter(z=>z.k[8]!==z.k[10]).length;
let base=all[0].map((v,i)=>+(v===y[i])),oracle=ba(base.map((v,i)=>+(v||all.slice(1,9).some(d=>d[i]===y[i]))),ix);
windows.push({lo,hi,n:y.length,train:tr.length,unused:cal.length,flat,changesCond,changesGlobal,results,oracle})}
return{origins:cases.length,fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
