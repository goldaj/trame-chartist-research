function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const names=["LAST","COUNT8","Q","L","B","Q-COUNT","Q-LQ","Q-HALF","Q-ROT","Q-REV","Q-LAG7","Q-OLDER"],sizes=[2,18,8,8,8,24,32,32,8,8,8,8];
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:Math.round(Number(a[4])*100)}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);function bucket(a,b){A(Number.isSafeInteger(3*a)&&Number.isSafeInteger(2*b)&&a>=0&&a<=b,"safe ratio");return b===0?3:3*a<b?0:3*a>2*b?2:1}
function mass(v,p,mag=v.map(Math.abs)){let weights=mag.map(x=>p===2?x*x:p===1?x:+(x>0));A(weights.every(Number.isSafeInteger),"safe weights");let a=weights.reduce((s,x,i)=>s+(v[i]>0?x:0),0),b=weights.reduce((s,x,i)=>s+(v[i]!==0?x:0),0);return bucket(a,b)}
function placed(v,reverse){let m=v.filter(x=>x!==0).map(Math.abs);if(!m.length)return v.map(()=>0);let q=reverse?m.slice().reverse():m.slice(1).concat(m[0]),i=0;return v.map(x=>x===0?0:q[i++])}
let fixtures=0;for(let i=0;i<625;i++){let z=i,v=Array.from({length:4},()=>{let x=z%5-2;z=Math.floor(z/5);return x});for(let p of [0,1,2]){let k=mass(v,p);A(k===mass(v.map(x=>3*x),p),"scale");A(k===mass(v.slice().reverse(),p),"time permutation");A(mass(v.map(x=>-x),p)===(k===3?3:2-k),"sign symmetry");for(let rev of [false,true]){let m=placed(v,rev);A(eq(m.slice().sort(),v.map(Math.abs).sort()),"magnitude margin");A(mass(v,p,m)===mass(v.map(x=>x*3),p,m.map(x=>3*x)),"control scale");}fixtures++}}
const ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};
function feat(rs,i){let v=Array.from({length:8},(_,j)=>ret(rs,i-7+j)),s=+(rs[i].c>rs[i-1].c),n=v.filter(x=>x>0).length,Q=mass(v,2),L=mass(v,1),B=mass(v,0),prev=k=>Array.from({length:8},(_,j)=>ret(rs,i-k-7+j)),rot=mass(v,2,placed(v,false)),rev=mass(v,2,placed(v,true));return [s,9*s+n,4*s+Q,4*s+L,4*s+B,12*s+3*Q+Math.floor(n/3),16*s+4*Q+L,16*s+4*mass(v.slice(0,4),2)+mass(v.slice(4),2),4*s+rot,4*s+rev,4*s+mass(prev(7),2),4*s+mass(prev(8),2)]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(eq(feat(rows.slice(0,i+1),i),v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return {c,v:c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}}
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let fitters=names.map((_,j)=>fit(tr,j)),cf=names.map((_,j)=>fit(cal,j)),y=te.map(z=>z.y),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(20261229+lo),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
let ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0),score=d=>ba(d.map((v,i)=>+(v===y[i])));
function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);let bt=boots.map(w=>{let s=0;for(let i of pos)s+=w[i];for(let i of neg)s-=w[i];return s}).sort((a,b)=>a-b);return{delta:ba(dd),lower:bt[50],repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,byClass:[0,1].map(k=>({R:pos.filter(i=>y[i]===k).length,D:neg.filter(i=>y[i]===k).length}))}}
function support(j,k,c){return c.c[0][k]>=5&&c.c[1][k]>=5}
let ta=names.map((_,j)=>te.map(z=>j<2||support(j,z.v[j],fitters[j])?fitters[j].v[z.v[j]]:fitters[0].v[z.v[0]]));

let results=names.map((name,j)=>({name,ba:score(ta[j])})),out=[],diagnostics=[],tests=0;
const cut=Math.floor(tr.length/2),parts=[tr.slice(0,cut),tr.slice(cut)],rotCal=cal.map((x,t)=>({...x,y:cal[(t+7)%cal.length].y}));
A(sum(rotCal.map(z=>z.y))===sum(cal.map(z=>z.y)),"classes retained");
for(let j of [2,7]){
 let a=fit(parts[0],j),b=fit(parts[1],j),p=fit(rotCal,j),c=cf[j],g=fitters[j],par=ta[j],base=ta[0];
 function gates(k){let s=support(j,k,c),ca=s&&c.v[k]===g.v[k],ha=support(j,k,a)&&support(j,k,b)&&a.v[k]===g.v[k]&&b.v[k]===g.v[k],pl=support(j,k,p)&&p.v[k]===g.v[k];return [s,ca,ha,ca&&ha,pl]}
 const modes=["SUPPORT","CAL-AGREE","HALF-AGREE","BOTH","PLACEBO"];
 function pred(z,k){let base=fitters[0].v[z.v[0]],cell=z.v[j],ok=support(j,cell,g);return gates(cell)[k]&&ok?g.v[cell]:base}
 let byCell=new Map();
 for(let t=0;t<n;t++){let k=te[t].v[j],z=byCell.get(k);if(!z){z={cell:k,train:[g.c[0][k],g.c[1][k]],cal:[c.c[0][k],c.c[1][k]],trainHalf:[a.c[0][k],a.c[1][k],b.c[0][k],b.c[1][k]],support:support(j,k,g),last:base[t],parent:par[t],gates:gates(k),classes:[0,0],R:[0,0],D:[0,0]};byCell.set(k,z)}A(z.last===base[t]&&z.parent===par[t],"cell constant");z.classes[y[t]]++;if(par[t]!==base[t]){if(par[t]===y[t])z.R[y[t]]++;else z.D[y[t]]++}}
 let d=[...byCell.values()].sort((a,b)=>a.cell-b.cell);let orig=cmp(par,base);A(sum(d.map(x=>sum(x.R)))===orig.repairs&&sum(d.map(x=>sum(x.D)))===orig.harms,"attribution sums");A(Math.abs(sum(d.map(x=>sum([0,1].map(k=>(x.R[k]-x.D[k])/(2*cls[k])))))-orig.delta)<1e-12,"attribution BA");
 for(let k=0;k<5;k++){let v=te.map(z=>pred(z,k));A(v.every((x,t)=>x===base[t]||x===par[t]),"gate restriction");for(let t=0;t<n;t+=31){let sample=te.slice(0,t+1).map((z,l)=>({...z,y:l===t?1-z.y:z.y}));A(eq(sample.map(z=>pred(z,k)),v.slice(0,t+1)),"prefix");tests++}
 let act=te.filter(z=>support(j,z.v[j],g)&&gates(z.v[j])[k]).length,cc=cmp(v,base),expectedR=sum(d.filter(x=>x.gates[k]&&x.support).map(x=>sum(x.R))),expectedD=sum(d.filter(x=>x.gates[k]&&x.support).map(x=>sum(x.D)));A(cc.repairs===expectedR&&cc.harms===expectedD,"gated attribution");
 out.push({name:names[j]+"-"+modes[k],ba:score(v),vsLAST:cc,vsCOUNT:cmp(v,ta[1]),vsParent:cmp(v,par),covered:act,absoluteLower:boots.map(w=>v.reduce((a,x,t)=>a+w[t]*+(x===y[t]),0)).sort((a,b)=>a-b)[50]});
 }
 diagnostics.push({name:names[j],parent:orig,cells:d})
}
windows.push({lo,hi,n,train:tr.length,cal:cal.length,cls,results,variants:out,diagnostics,tests})}return{fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
