function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};
let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:+a[4]}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");


const sum=a=>a.reduce((s,v)=>s+v,0),sg=(a,b)=>a<b?0:a===b?1:2,steps=[.0001,.001,.01],ph=[0,.5];
function q(a,b,g,p){return sg(Math.floor(Math.log(a)/g+p),Math.floor(Math.log(b)/g+p))}
function keys(a,b){return [+(a>b),sg(a,b),...steps.flatMap(g=>ph.map(p=>q(a,b,g,p)))]}
for(let g of steps)for(let p of ph){for(let z of [1.4,2.1,4.7,30.23]){let a=Math.exp(z*g),b=Math.exp((z+.22)*g);A(q(a,b,g,p)===q(a*Math.exp(g),b*Math.exp(g),g,p),"phase shift");A(q(a,a,g,p)===1,"tie")}}
let cases=[];for(let t=373;t<rows.length-2;t++){let x=keys(rows[t+1].c,rows[t].c),y=keys(rows[t+2].c,rows[t+1].c);cases.push({d:rows[t+2].d,y:y[0],keys:x,diag:y})}
const names=["LAST","EXACT-TERNARY","LOG-1-P0","LOG-1-P05","LOG-10-P0","LOG-10-P05","LOG-100-P0","LOG-100-P05"],size=[2,3,3,3,3,3,3,3],windows=[];
for(const [lo,hi] of [[2015,2016],[2016,2017],[2017,2018],[2018,2019],[2019,2020],[2020,2022]]){let tr=cases.filter(x=>x.d<Date.UTC(lo,0,1)),te=cases.filter(x=>x.d>=Date.UTC(lo,0,1)&&x.d<Date.UTC(hi,0,1)),y=te.map(x=>x.y),counts=size.map(n=>[0,1].map(()=>Array(n).fill(.5)));for(let x of tr)x.keys.forEach((k,j)=>counts[j][x.y][k]++);let f=counts.map(a=>a.map(v=>v.map(x=>x/sum(v))));A(tr.at(-1).d<te[0].d,"split");let dec=names.map((_,j)=>te.map(x=>+(f[j][1][x.keys[j]]>f[j][0][x.keys[j]]))),ix=te.map((_,i)=>i),ba=(d,ix)=>{let n=[0,0],k=[0,0];for(let i of ix){n[y[i]]++;k[y[i]]+=d[i]}return(k[0]/n[0]+k[1]/n[1])/2};let seed=20261227+lo;function rng(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}let boots=Array.from({length:1000},()=>{let ix=[];while(ix.length<te.length){let j=Math.floor(rng()*te.length);for(let z=0;z<30&&ix.length<te.length;z++)ix.push((j+z)%te.length)}return ix});
function cmp(d,b){let delta=d.map((v,i)=>+(v===y[i])-+(b[i]===y[i])),bt=boots.map(ii=>ba(delta,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(delta,ix),lower:bt[Math.floor(bt.length*.05)],flips:d.filter((v,i)=>v!==b[i]).length,repairs:delta.filter(v=>v===1).length,harms:delta.filter(v=>v===-1).length}}
let results=dec.map((d,j)=>({name:names[j],ba:ba(d.map((v,i)=>+(v===y[i])),ix),vsLAST:cmp(d,dec[0]),vsEXACT:cmp(d,dec[1]),zero:j?te.filter(x=>x.keys[j]===1).length:null,now_disagreement:j?te.filter(x=>+(x.keys[j]===2)!==x.keys[0]).length:null,label_disagreement:j?te.filter(x=>+(x.diag[j]===2)!==x.y).length:null}));windows.push({lo,hi,train:tr.length,test:te.length,results});}
return {fixtures:"PASS",data_fnv1a64:h.toString(16),windows}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));