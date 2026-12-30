function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
const names=["LAST","COUNT8","ACCEL","UP-DIR","DOWN-DIR","ASSOC","JOINT","ASSOC-ROT","ASSOC-REV","ASSOC-LAG7"],sizes=[2,18,8,8,8,8,32,8,8,8];
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),c:Math.round(Number(a[4])*100)}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);function bucket(a,b){A(Number.isSafeInteger(3*a)&&Number.isSafeInteger(2*b)&&a>=0&&a<=b,"safe ratio");return b===0?3:3*a<b?0:3*a>2*b?2:1}
function sg3(a){return 1+Math.sign(a)}
function compare(a,b){return a<b?0:a>b?2:1}
function shape(v,m=v.map(Math.abs)){
let counts=Array.from({length:3},()=>[0,0,0]);
for(let i=1;i<v.length;i++)counts[sg3(m[i]-m[i-1])][sg3(v[i])]++;
let [down,tie,up]=counts,nd=sum(down),nu=sum(up),sd=down[2]-down[0],su=up[2]-up[0];
return {acc:compare(nu,nd),up:nu?sg3(su):3,down:nd?sg3(sd):3,assoc:nu&&nd?sg3(su*nd-sd*nu):3};
}
let fixtures=0;for(let i=0;i<78125;i++){let z=i,v=Array.from({length:7},()=>{let x=z%5-2;z=Math.floor(z/5);return x});
let a=shape(v),b=shape(v.map(x=>-x)),c=shape(v.map(x=>3*x));
A(eq(a,c),"scale");A(a.acc===b.acc,"acc invariant");
for(let k of ["up","down","assoc"])A(b[k]===(a[k]===3?3:2-a[k]),"inversion");
let u=[],d=[];for(let j=1;j<v.length;j++){let delta=Math.abs(v[j])-Math.abs(v[j-1]);if(delta>0)u.push(Math.sign(v[j]));if(delta<0)d.push(Math.sign(v[j]))}
A(a.up===(u.length?sg3(sum(u)):3)&&a.down===(d.length?sg3(sum(d)):3)&&a.acc===sg3(u.length-d.length),"reference");
A(a.assoc===(u.length&&d.length?sg3(sum(u)*d.length-sum(d)*u.length):3),"cross reference");
fixtures++}
const ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};
function feat(rs,i){let v=Array.from({length:8},(_,j)=>ret(rs,i-7+j)),s=+(rs[i].c>rs[i-1].c),n=v.filter(x=>x>0).length,m=v.map(Math.abs),a=shape(v),b=shape(v,m.slice(1).concat(m[0])),c=shape(v,m.slice().reverse()),d=shape(v,Array.from({length:8},(_,j)=>Math.abs(ret(rs,i-14+j))));return [s,9*s+n,4*s+a.acc,4*s+a.up,4*s+a.down,4*s+a.assoc,16*s+4*a.acc+a.assoc,4*s+b.assoc,4*s+c.assoc,4*s+d.assoc]}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(eq(feat(rows.slice(0,i+1),i),v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return {c,v:c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}}
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let fitters=names.map((_,j)=>fit(tr,j)),cf=names.map((_,j)=>fit(cal,j)),y=te.map(z=>z.y),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(20261229+lo),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
let ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0),score=d=>ba(d.map((v,i)=>+(v===y[i])));
function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);let bt=boots.map(w=>{let s=0;for(let i of pos)s+=w[i];for(let i of neg)s-=w[i];return s}).sort((a,b)=>a-b);return{delta:ba(dd),lower:bt[50],repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,byClass:[0,1].map(k=>({R:pos.filter(i=>y[i]===k).length,D:neg.filter(i=>y[i]===k).length}))}}
function support(j,k,c){return c.c[0][k]>=5&&c.c[1][k]>=5}
let ta=names.map((_,j)=>te.map(z=>j<2||support(j,z.v[j],fitters[j])?fitters[j].v[z.v[j]]:fitters[0].v[z.v[0]]));
let results=names.map((name,j)=>{if(j<2)return{name,ba:score(ta[j])};let cells=new Map();for(let i=0;i<n;i++){let k=te[i].v[j],a=cells.get(k)||[0,0,0];a[y[i]]++;a[2]+=+(ta[0][i]===y[i])/(2*cls[y[i]]);cells.set(k,a)}let oracle=0,restricted=0,covered=0,coveredDual=0;for(let [k,c] of cells){let best=Math.max(c[0]/(2*cls[0]),c[1]/(2*cls[1]));oracle+=best;let ok=support(j,k,fitters[j]),dual=ok&&support(j,k,cf[j]);covered+=ok?c[0]+c[1]:0;coveredDual+=dual?c[0]+c[1]:0;restricted+=dual?best:c[2]}A(restricted<=oracle+1e-12&&oracle<=1+1e-12,"ceiling");return{name,ba:score(ta[j]),absoluteLower:boots.map(w=>ta[j].reduce((a,v,i)=>a+w[i]*+(v===y[i]),0)).sort((a,b)=>a-b)[50],vsLAST:cmp(ta[j],ta[0]),vsCOUNT:cmp(ta[j],ta[1]),vsACCEL:cmp(ta[j],ta[2]),vsUP:cmp(ta[j],ta[3]),vsDOWN:cmp(ta[j],ta[4]),vsASSOC:cmp(ta[j],ta[5]),vsROT:cmp(ta[j],ta[7]),vsREV:cmp(ta[j],ta[8]),vsLAG:cmp(ta[j],ta[9]),covered,coveredDual,cells:cells.size,oracle,restricted,unseen:te.filter(z=>fitters[j].c[0][z.v[j]]+fitters[j].c[1][z.v[j]]===0).length,codeDiffASSOC:te.filter(z=>z.v[j]!==z.v[5]).length}});
let ablation=[],diagnostic=[];const mid=Math.floor(tr.length/2),parts=[tr.slice(0,mid),tr.slice(mid)],half=parts.map(p=>names.map((_,j)=>fit(p,j)));A(parts[0].at(-1).d<parts[1][0].d,"half chron");
for(let j of [5,6,7,9]){
 const full=fitters[j],c=cf[j],ha=half[0][j],hb=half[1][j],cells=[];
 const gates=Array.from({length:sizes[j]},(_,k)=>{let sup=support(j,k,c),two=ha.v[k]===full.v[k]&&hb.v[k]===full.v[k],cal=c.v[k]===full.v[k];return [sup,two,cal,sup&&two&&cal]});
 for(let k=0;k<sizes[j];k++){let ci=ix.filter(i=>te[i].v[j]===k),pp=ci.filter(i=>ta[j][i]!==ta[0][i]),repair=[0,1].map(y0=>pp.filter(i=>y[i]===y0&&ta[j][i]===y[i]).length),damage=[0,1].map(y0=>pp.filter(i=>y[i]===y0&&ta[j][i]!==y[i]).length);if(ci.length)cells.push({k,train:[full.c[0][k],full.c[1][k]],half1:[ha.c[0][k],ha.c[1][k]],half2:[hb.c[0][k],hb.c[1][k]],cal:[c.c[0][k],c.c[1][k]],test:[0,1].map(z=>ci.filter(i=>y[i]===z).length),fit:[full.v[k],ha.v[k],hb.v[k],c.v[k]],gates:gates[k],repair,damage,contribution:repair.reduce((a,x,z)=>a+(x-damage[z])/(2*cls[z]),0)});}
 A(Math.abs(sum(cells.map(x=>x.contribution))-(score(ta[j])-score(ta[0])))<1e-10,"cell recompose");diagnostic.push({name:names[j],cells});
 for(let g=0;g<4;g++){let pass=te.map(z=>support(j,z.v[j],full)&&gates[z.v[j]][g]),p=te.map((z,i)=>pass[i]?ta[j][i]:ta[0][i]);let comp=cmp(p,ta[0]);A(Math.abs(comp.delta-(score(p)-score(ta[0])))<1e-10,"score recompose");A(p.every((v,i)=>v===ta[0][i]||v===ta[j][i]),"gate subset");ablation.push({name:names[j],gate:["SUPPORT","HALVES","CAL","ALL"][g],ba:score(p),absoluteLower:boots.map(w=>p.reduce((a,v,i)=>a+w[i]*+(v===y[i]),0)).sort((a,b)=>a-b)[50],covered:pass.filter(Boolean).length,removed:cmp(p,ta[j]),vsLAST:comp,vsCOUNT:cmp(p,ta[1]),vsASSOC:cmp(p,ta[5]),vsROT:cmp(p,ta[7]),vsREV:cmp(p,ta[8]),vsLAG:cmp(p,ta[9])})}
}
windows.push({lo,hi,n,train:tr.length,cal:cal.length,cls,results,ablation,diagnostic})}return{fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
