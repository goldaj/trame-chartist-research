function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)},eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
let hash=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)hash=((hash^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(hash.toString(16)==="8bc16902c74ab2e0","hash");
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:Math.round(Number(a[1])*100),h:Math.round(Number(a[2])*100),l:Math.round(Number(a[3])*100),c:Math.round(Number(a[4])*100)}});
A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.c)&&r.c>0&&(!i||r.d-rows[i-1].d===86400000)),"grid");
const sum=x=>x.reduce((a,b)=>a+b,0),ret=(rs,i)=>{let diff=rs[i].c-rs[i-1].c,q=Math.round(Math.abs(diff)*1e6/rs[i-1].c);return Math.sign(diff)*Math.max(diff===0?0:1,q)};
const names=["LAST","COUNT8","MID-BODY","CLOSE-BODY","MID-RANGE","CLOSE-RANGE","MID-WICK","CLOSE-WICK"],sizes=[2,18,...Array(6).fill(10)];
function term(b,v){let x=2*b.o,y=2*b.c,h=2*b.h,l=2*b.l;return [Math.sign(y-x)*+(Math.min(x,y)<v&&v<Math.max(x,y)), +(l<=v&&v<=h), +(Math.max(x,y)<v&&v<=h)- +(l<=v&&v<Math.min(x,y))]}
function ab(x){return x<=-3?0:x<0?1:x===0?2:x<3?3:4}
function shape(rs,mid){let b=rs[7],x=[0,0,0];for(let j=0;j<7;j++){let v=mid?rs[j].h+rs[j].l:2*rs[j].c,z=term(b,v);for(let k=0;k<3;k++)x[k]+=z[k]}return x}
const tr=x=>({o:3*x.o+5,l:3*x.l+5,h:3*x.h+5,c:3*x.c+5}),re=x=>({o:-x.o,l:-x.h,h:-x.l,c:-x.c});
let legal=[],geometry=0,fixtures=0,dist=[0,0,0];for(let l=-2;l<=2;l++)for(let h=l;h<=2;h++)for(let c=l;c<=h;c++)for(let o=l;o<=h;o++)legal.push({l,h,c,o});
for(let b of legal)for(let v=-4;v<=4;v++){let z=term(b,v);A(eq(z,term(tr(b),3*v+10)),"affine");A(eq(term(re(b),-v),[-z[0],z[1],-z[2]]),"reflect");A(Math.abs(z[0])+Math.abs(z[2])<=z[1],"membership");geometry++}
A(eq(term({l:0,h:4,o:1,c:3},4),[1,1,0]),"body");
A(eq(term({l:0,h:4,o:1,c:3},8),[0,1,1]),"wick");
A(eq(term({l:0,h:4,o:1,c:3},0),[0,1,-1]),"low");
A(eq(term({l:0,h:4,o:1,c:3},2),[0,1,0]),"boundary");
for(let mask=0;mask<6561;mask++){let t=mask,a=[];for(let i=0;i<8;i++){let k=t%3;t=Math.floor(t/3);a.push(legal[(mask*17+i*31+k*127)%legal.length])}let u=shape(a,true),v=shape(a,false);A(eq(u,shape(a.map(tr),true)),"shape affine");A(eq(shape(a.map(re),true),[-u[0],u[1],-u[2]]),"shape reflection");for(let j=0;j<3;j++)dist[j]+=ab(u[j])!==ab(v[j]);fixtures++}
function feat(rs,i){let v=Array.from({length:8},(_,j)=>ret(rs,i-7+j)),s=+(v[7]>0),n=sum(v.map(x=>+(x>0))),z=rs.slice(i-7,i+1),u=shape(z,true),w=shape(z,false);return [s,9*s+n,...[0,1,2].flatMap(j=>[5*s+ab(u[j]),5*s+ab(w[j])])];}
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=feat(rows,i);A(v.every((x,j)=>Number.isInteger(x)&&x>=0&&x<sizes[j]),"code");if(i%31===0){A(eq(feat(rows.slice(0,i+1),i),v),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),v})}
function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}
function fit(tr,j){let n=[0,0],c=Array.from({length:2},()=>Array(sizes[j]).fill(0));for(let z of tr){n[z.y]++;c[z.y][z.v[j]]++}A(c.every((a,y)=>sum(a)===n[y]),"mass");return {c,v:c[0].map((x,k)=>+((c[1][k]+4/sizes[j])/(n[1]+4)>(x+4/sizes[j])/(n[0]+4)))}}
const supported=(f,k)=>Math.min(f.c[0][k],f.c[1][k])>=5;
let windows=[];for(let lo=2015;lo<=2020;lo++){const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");let fitters=names.map((_,j)=>fit(tr,j)),cf=names.map((_,j)=>fit(cal,j)),y=te.map(z=>z.y),n=y.length,cls=[y.filter(x=>x===0).length,y.filter(x=>x===1).length],rd=rng(20261229+lo),ix=y.map((_,i)=>i),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<n){let k=Math.floor(rd()*n);for(let j=0;j<30&&ii.length<n;j++)ii.push((k+j)%n)}let ns=[0,0],a=new Float64Array(n);for(let i of ii){a[i]++;ns[y[i]]++}A(ns.every(x=>x>0),"nonexistent class");for(let i=0;i<n;i++)a[i]/=2*ns[y[i]];return a});
let ba=d=>d.reduce((a,x,i)=>a+x/(2*cls[y[i]]),0),score=d=>ba(d.map((v,i)=>+(v===y[i])));
function lower(dd){return boots.map(w=>dd.reduce((s,v,i)=>s+w[i]*v,0)).sort((a,b)=>a-b)[50]}
function cmp(a,b){let dd=a.map((v,i)=>+(v===y[i])- +(b[i]===y[i])),pos=ix.filter(i=>dd[i]===1),neg=ix.filter(i=>dd[i]===-1);return{delta:ba(dd),lower:lower(dd),repairs:pos.length,harms:neg.length,flips:pos.length+neg.length,byClass:[0,1].map(k=>({R:pos.filter(i=>y[i]===k).length,D:neg.filter(i=>y[i]===k).length}))}}
let pred=names.map((_,j)=>te.map(z=>j<2||supported(fitters[j],z.v[j])?fitters[j].v[z.v[j]]:fitters[0].v[z.v[0]]));
let result=names.map((name,j)=>{if(j<2)return{name,ba:score(pred[j])};let cells=new Map();for(let i=0;i<n;i++){let k=te[i].v[j],a=cells.get(k)||[0,0,0];a[y[i]]++;a[2]+=+(pred[0][i]===y[i])/(2*cls[y[i]]);cells.set(k,a)}let oracle=0,dual=0,cover=0,coverDual=0;for(let [k,c] of cells){let best=Math.max(c[0]/(2*cls[0]),c[1]/(2*cls[1]));oracle+=best;let ok=supported(fitters[j],k),d=ok&&supported(cf[j],k);cover+=ok?c[0]+c[1]:0;coverDual+=d?c[0]+c[1]:0;dual+=d?best:c[2]}A(dual<=oracle+1e-12,"ceiling");return{name,ba:score(pred[j]),absoluteLower:lower(pred[j].map((v,i)=>+(v===y[i]))),vsLAST:cmp(pred[j],pred[0]),vsCOUNT:cmp(pred[j],pred[1]),vsMatchedLevel:cmp(pred[j],pred[j%2===0?j+1:j-1]),cover,coverDual,oracle,dual,differentCodeFromLevel:te.filter(z=>z.v[j]!==z.v[j%2===0?j+1:j-1]).length,unseen:te.filter(z=>sum(fitters[j].c.map(a=>a[z.v[j]]))===0).length}});windows.push({lo,hi,n,train:tr.length,cal:cal.length,cls,result})}
return{geometry,fixtures,dist,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
