function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

















function code(word,last){let z=word.findLastIndex(Boolean),a=z<0?8:7-z,age=a===8?4:a===0?0:a<=2?1:a<=4?2:3;return 20*last+5*(z<0?0:word[z])+age}
function possible(dist,d,last,rotate=false){
 // Threshold is real in [.9d,1.1d]. Equality counts as a touch.
 // All transition points and all open intervals are represented.
 let lo=18*d,hi=22*d,nominal=20*d;dist=dist.map(v=>v.map(x=>Math.round(x*20)));let cut=[...new Set([lo,hi,...dist.flat().filter(x=>x>=lo&&x<=hi)])].sort((a,b)=>a-b);
 function at(v){let w=dist.map(([l,h])=>+(l>=v)+2*+(h>=v));if(rotate)w=[...w.slice(1),w[0]];return code(w,last)}
 let knots=[...cut,...cut.slice(1).map((b,j)=>(b+cut[j])/2)],all=[...new Set(knots.map(at))].sort((a,b)=>a-b),ends=[...new Set([at(lo),at(nominal),at(hi)])].sort((a,b)=>a-b),nom=at(nominal);
 A(ends.every(x=>all.includes(x))&&all.includes(nom),"support subset");let mass=Array(40).fill(0);for(let j=1;j<cut.length;j++)mass[at((cut[j-1]+cut[j])/2)]+=cut[j]-cut[j-1];A(sum(mass)===hi-lo&&mass.every((v,k)=>!v||all.includes(k)),"mass support");return{nom,all,ends,mass,total:hi-lo}
}
function f(i,rs){
 let last=+(rs[i].c>rs[i-1].c),a=Array.from({length:8},(_,k)=>+(rs[i-7+k].c>rs[i-8+k].c)),j=i-8,mid=rs[j].c,rr=rs.slice(j-15,j+1).map(z=>z.h-z.l).sort((a,b)=>a-b),d=Math.max(1,(rr[7]+rr[8])/2),dist=rs.slice(j+1,i+1).map(z=>[mid-z.l,z.h-mid]);
 return{last,count:9*last+sum(a),real:possible(dist,d,last),rot:possible(dist,d,last,true)}
}
let fixtures=0,interior=0;for(let i=0;i<6561;i++){let x=i,w=[];for(let j=0;j<4;j++){w.push([9+x%3]);x=Math.floor(x/3);w[j].push(9+x%3);x=Math.floor(x/3)}let z=[...w,...w];let a=possible(z,10,1),b=possible(z,10,1,true);for(let t of [9,9.25,9.5,9.75,10,10.25,10.5,10.75,11])A(a.all.includes(code(z.map(([l,h])=>+(l>=t)+2*+(h>=t)),1)),"grid");A(b.all.every(k=>k>=20&&k<40),"range");fixtures++}
// Construct intermediate class that the endpoints and nominal need not cover.
let z=[[9.8,0],[0,9.6],[0,0],[9.2,0],[0,0],[0,0],[0,0],[0,0]];let witness=possible(z,10,0);A(witness.all.some(k=>!witness.ends.includes(k)),"interior witness");fixtures++;
let terminal=possible([[9,0],...Array.from({length:7},()=>[0,0])],10,0);A(terminal.all.length===2&&terminal.mass.filter(Boolean).length===1,"zero mass endpoint");fixtures++;
function vote(a,table,base){let n=sum(a.mass.map((v,k)=>v*table[k]));return 2*n===a.total?base:+(2*n>a.total)}
let m0={mass:[1,1],total:2};A(vote(m0,[0,1],0)===0&&vote(m0,[0,1],1)===1,"tie");fixtures++;
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let v=f(i,rows);if(i%31===0){A(JSON.stringify(v)===JSON.stringify(f(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),...v})}
function fit(tr,key,size,kind,field){
 let n=[0,0],c=Array.from({length:2},()=>Array(size).fill(0));
 for(const z of tr){n[z.y]++;let v=field?z[field][key]:z[key],k=Array.isArray(v)?v:[v];if(key==="mass"){for(let j=0;j<v.length;j++)c[z.y][j]+=v[j]/z[field].total}else for(let q of k)c[z.y][q]+=1/k.length}
 A(c.every((a,y)=>Math.abs(sum(a)-n[y])<1e-8),"mass");
 return Array.from({length:size},(_,k)=>{let u=(c[0][k]+4/size)/(n[0]+4),v=(c[1][k]+4/size)/(n[1]+4);return +(v>u)})
}
let windows=[];for(let lo=2015;lo<=2020;lo++){
 const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");
 let p=fit(tr,"last",2),base=te.map(z=>p[z.last]),count=fit(tr,"count",18),nn=["LAST","COUNT"],all=[base,te.map(z=>count[z.count])],diag={};
 for(let field of ["real","rot"]){let m=fit(tr,"nom",40,null,field),u=fit(tr,"all",40,null,field),lm=fit(tr,"mass",40,null,field),d={multi:0,extraInterior:0,gateConflict:0,nominalFitChanges:0,zeroMassCodes:0,zeroMassOrigins:0,weightedFitChanges:0,pointOnlyConflict:0};
  const raw=te.map(z=>m[z[field].nom]);nn.push(field+"-RAW");all.push(raw);
  for(let mode of ["END","ALL","SHARED-NOM","SHARED-ALL"]){nn.push(field+"-"+mode);all.push(te.map((z,i)=>{let a=z[field],tab=mode.startsWith("SHARED")?u:m,vals=mode==="END"?a.ends:mode==="SHARED-NOM"?[a.nom]:a.all;let k=vals.map(x=>tab[x]);return k.every(v=>v===k[0])?k[0]:base[i]}))}
  nn.push(field+"-LENGTH-NOM",field+"-LENGTH-VOTE",field+"-RAW-LENGTH-VOTE",field+"-LENGTH-ALL");all.push(te.map(z=>lm[z[field].nom]),te.map((z,i)=>vote(z[field],lm,base[i])),te.map((z,i)=>vote(z[field],m,base[i])),te.map((z,i)=>{let a=z[field],q=a.all.filter(k=>a.mass[k]>0).map(k=>lm[k]);return q.every(v=>v===q[0])?q[0]:base[i]}));
  for(let i=0;i<te.length;i++){let a=te[i][field];let z=a.all.filter(k=>!a.mass[k]),q=a.all.filter(k=>a.mass[k]>0).map(k=>lm[k]);d.zeroMassCodes+=z.length;d.zeroMassOrigins+=+(z.length>0);d.weightedFitChanges+=+(lm[a.nom]!==u[a.nom]);d.pointOnlyConflict+=+(q.every(v=>v===q[0])&&!a.all.every(k=>lm[k]===q[0]));d.multi+=+(a.all.length>1);d.extraInterior+=+(a.all.length>a.ends.length);d.gateConflict+=+(a.ends.every(k=>m[k]===m[a.nom])&&!a.all.every(k=>m[k]===m[a.nom]));d.nominalFitChanges+=+(u[a.nom]!==m[a.nom])}
  diag[field]=d
 }
 let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
 function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
 let results=all.map((d,j)=>{let ok=d.map((v,i)=>+(v===y[i]));function compare(b){let dd=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(dd,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(dd,ix),lower:bt[Math.floor(bt.length*.05)],repairs:dd.filter(v=>v===1).length,harms:dd.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:nn[j],ba:ba(ok,ix),vsLAST:compare(0),vsRAW:compare(j<2?j:j<11?2:11),vsALL:compare(j<2?j:j<11?4:13),vsSHAREDALL:compare(j<2?j:j<11?6:15),vsROT:compare(j<2?j:11+(j-2)%9)}});windows.push({lo,hi,n:te.length,train:tr.length,diag,results});
 }return{fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
