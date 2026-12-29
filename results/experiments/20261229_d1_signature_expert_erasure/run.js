function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

















const names=["LAST","COUNT","RANK","LAST-RANK","LOCAL-CENTER","JOINT-CENTER","LAST-LOCAL-CENTER","LAST-JOINT-CENTER","LAST-LOCAL-AGE","LAST-JOINT-AGE","LAST-LOCAL-ROT","LAST-LOCAL-LAG"],sizes=[2,18,25,50,25,25,50,50,18,18,50,50];
function band(p){return Math.min(2,Math.floor(3*p))}
function rank(v,a){return (a.filter(x=>x<v).length+.5*a.filter(x=>x===v).length)/a.length}
function state(w,joint){let s=w[0].map(x=>[...x]),age=[1,1],cuts=[0,0],total=0;for(let i=1;i<w.length;i++){let q=s.map((x,j)=>[Math.max(x[0],w[i][j][0]),Math.min(x[1],w[i][j][1])]),bad=q.map(x=>x[0]>x[1]);if(bad.some(Boolean))total++;for(let j=0;j<2;j++){if(bad[j]||(joint&&bad.some(Boolean))){s[j]=[...w[i][j]];age[j]=1;cuts[j]++}else{s[j]=q[j];age[j]++}}}return {s,age,cuts,total,center:5*(s[0][0]+s[0][1])+s[1][0]+s[1][1],ages:3*(age[0]===1?0:age[0]<=3?1:2)+(age[1]===1?0:age[1]<=3?1:2)}}
function word(i,rs){let a=[];for(let k=i-8;k<=i;k++){let x=rs[k],h=rs.slice(k-16,k);a.push([band(rank((x.h-x.l)/x.c,h.map(z=>(z.h-z.l)/z.c))),band(rank(x.v,h.map(z=>z.v)))])}return a.slice(1).map((x,i)=>x.map((v,j)=>[Math.min(a[i][j],v),Math.max(a[i][j],v)]))}
function f(i,rs){let a=Array.from({length:8},(_,k)=>+(rs[i-7+k].c>rs[i-8+k].c)),last=a[7],w=word(i,rs),l=state(w,false),j=state(w,true),rot=state(w.map((x,k)=>[x[0],w[(k+1)%8][1]]),false),lag=state(word(i-7,rs),false),r=5*(w[7][0][0]+w[7][0][1])+w[7][1][0]+w[7][1][1];return {k:[last,9*last+sum(a),r,25*last+r,l.center,j.center,25*last+l.center,25*last+j.center,9*last+l.ages,9*last+j.ages,25*last+rot.center,25*last+lag.center],l,j}}
let int=[];for(let a=0;a<3;a++)for(let b=a;b<3;b++)int.push([a,b]);let fixtures=0;for(let a of int)for(let b of int)for(let c of int)for(let d of int){let w=[[a,b],[c,d]],l=state(w,false),j=state(w,true);A(l.s.every(x=>x[0]<=x[1])&&j.s.every(x=>x[0]<=x[1]),"interval");A(l.age.every((x,k)=>x>=j.age[k]),"two instants");fixtures++}const z=state([[[0,0],[0,0]],[[0,1],[1,1]],[[1,1],[0,1]]],false),y=state([[[0,0],[0,0]],[[0,1],[1,1]],[[1,1],[0,1]]],true);A(z.total===2&&y.total===1,"asynchrony");fixtures++;
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let {k,l,j}=f(i,rows);A(k.every((v,p)=>v>=0&&v<sizes[p]),"alphabet");if(i%31===0){A(JSON.stringify(f(i,rows))===JSON.stringify(f(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k,l,j})}
function fit(tr){return sizes.map((sz,j)=>{let a=Array.from({length:2},()=>Array(sz).fill(0)),n=[0,0];for(let z of tr){a[z.y][z.k[j]]++;n[z.y]++}return Array.from({length:sz},(_,k)=>{let u=(a[0][k]+4/sz)/(n[0]+4),v=(a[1][k]+4/sz)/(n[1]+4);return v/(u+v)})})}


let windows=[];let extraFixtures=0;const expertIds=[0,1,2,3,6,7,8],names2=["LAST","EXACT","COARSE","GLOBAL","LAG","ANY","ALL","MAJ","EXACT-ALL","ROT-ALL","ROT-MAJ"];
const bitcount=x=>{let n=0;while(x){x&=x-1;n++}return n};
A(bitcount(0b110)===bitcount(0b1010)&&0b110!==0b1010&&!(0b110&1)&&!(0b1010&1),"fixture identities");extraFixtures++;
for(let a=0;a<128;a++)for(let j=1;j<=6;j++){let mask=127^(1<<j);A((a&mask)===((a^(1<<j))&mask),"erased bit");for(let k=0;k<=6;k++)if(k!==j)A((a&mask)!==((a^(1<<k))&mask),"other bit");extraFixtures++}
for(let lo=2015;lo<=2020;lo++){
 const hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),mid=Date.UTC(lo-1,6,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),calA=cases.filter(x=>x.d>=bound&&x.d<mid),calB=cases.filter(x=>x.d>=mid&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end),fit0=fit(tr);A(tr.at(-1).d<calA[0].d&&calA.at(-1).d<calB[0].d&&calB.at(-1).d<te[0].d,"split");
 let p=tr.filter(z=>z.y===1).length/tr.length;
 function obs(z){let v=expertIds.map(j=>+(fit0[j][z.k[j]]>.5)),b=v[0],count=sum(v),sig=sum(v.map((x,j)=>x*(1<<j)));return {d:z.d,y:z.y,b,count,sig,coarse:8*b+count,eligible:count>0&&count<7,gain:(b!==z.y?1:-1)*.5/(z.y?p:1-p)}}
 let aa=calA.map(obs),bb=calB.map(obs),tt=te.map(obs);
 function learn(a,b,key){let raw=[],qual=[],cells=[...new Set(a.filter(z=>z.eligible).map(key))];for(let k of cells){let aa=a.filter(z=>z.eligible&&key(z)===k),bb=b.filter(z=>z.eligible&&key(z)===k);if(aa.length>=12&&sum(aa.map(z=>z.gain))>0){raw.push(k);if(bb.length>=6&&sum(bb.map(z=>z.gain))>0)qual.push(k)}}return{raw,qual,cells:cells.length}}
 const k=z=>z.sig,g=z=>z.coarse;
 let ex=learn(aa,bb,k),co=learn(aa,bb,g),gl=learn(aa,bb,()=>0);
 function rotate(group){let o=group.map(z=>({...z}));for(let k of new Set(group.map(g))){let ii=group.map((z,i)=>g(z)===k?i:-1).filter(i=>i>=0);for(let i=0;i<ii.length;i++)o[ii[i]].sig=group[ii[(i+ii.length-1)%ii.length]].sig}for(let z of o){A((z.sig&1)===z.b&&bitcount(z.sig)===z.count,"rotation");extraFixtures++}return o}
 let ra=rotate(aa),rb=rotate(bb),ro=learn(ra,rb,k),rotChanges=[ra.filter((z,i)=>z.sig!==aa[i].sig).length,rb.filter((z,i)=>z.sig!==bb[i].sig).length];
 function pred(z,table,key){return z.b^+(z.eligible&&table.includes(key))}
 const ids=[1,2,3,4,5,6],key=j=>z=>z.sig&(127^(1<<j)),proj=ids.map(j=>learn(aa,bb,key(j))),rp=ids.map(j=>learn(ra,rb,key(j)));
 function support(z,t){return z.eligible?sum(ids.map((j,i)=>+t[i].qual.includes(key(j)(z)))):0}
 let base=tt.map(z=>z.b),real=tt.map(z=>support(z,proj)),rot=tt.map(z=>support(z,rp)),exact=tt.map(z=>pred(z,ex.qual,z.sig)),preds=[base,exact,tt.map(z=>pred(z,co.qual,z.coarse)),tt.map(z=>pred(z,gl.qual,0)),tt.map((z,i)=>{let prev=i?tt[i-1]:bb.at(-1);return pred(z,ex.qual,z.d-prev.d===86400000?prev.sig:-1)}),tt.map((z,i)=>z.b^+(real[i]>=1)),tt.map((z,i)=>z.b^+(real[i]===6)),tt.map((z,i)=>z.b^+(real[i]>=4)),tt.map((z,i)=>z.b^+(real[i]===6&&exact[i]!==z.b)),tt.map((z,i)=>z.b^+(rot[i]===6)),tt.map((z,i)=>z.b^+(rot[i]>=4))];
 for(let i=0;i<tt.length;i++){A(tt[i].eligible||preds.every(d=>d[i]===base[i]),"no opposite");A(!(preds[6][i]!==base[i])||preds[7][i]!==base[i],"all maj");A(!(preds[7][i]!==base[i])||preds[5][i]!==base[i],"maj any");A(!(preds[8][i]!==base[i])||(preds[6][i]!==base[i]&&exact[i]!==base[i]),"intersection");if(i%17===0){A(real[i]===support(tt[i],proj),"prefix selection");extraFixtures++}}
 let labels=tt.map(z=>z.y),ix=labels.map((_,i)=>i),rd=rng(20261229+lo),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<labels.length){let k=Math.floor(rd()*labels.length);for(let j=0;j<30&&ii.length<labels.length;j++)ii.push((k+j)%labels.length)}return ii});
 function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[labels[i]]++;k[labels[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
 const results=preds.map((d,j)=>{let ok=d.map((v,i)=>+(v===labels[i]));function cmp(b){let diff=ok.map((v,i)=>v-+(preds[b][i]===labels[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(x=>x===1).length,harms:diff.filter(x=>x===-1).length,flips:d.filter((x,i)=>x!==preds[b][i]).length}}return{name:names2[j],ba:ba(ok,ix),vsLAST:cmp(0),vsEXACT:cmp(1),vsCOARSE:cmp(2),vsROTALL:cmp(9),vsROTMAJ:cmp(10)}});
 const oracleAll=ba(tt.map((z,i)=>+(z.b===z.y||real[i]===6)),ix),oracleMaj=ba(tt.map((z,i)=>+(z.b===z.y||real[i]>=4)),ix);
 windows.push({lo,hi,n:tt.length,train:tr.length,calA:aa.length,calB:bb.length,cells:{exact:ex.cells,coarse:co.cells,rawExact:ex.raw.length,qualExact:ex.qual.length,rawCoarse:co.raw.length,qualCoarse:co.qual.length,qualGlobal:gl.qual.length,qualRot:ro.qual.length},rotChanges,eligible:tt.filter(z=>z.eligible).length,projectionCells:proj.map(z=>z.qual.length),rotProjectionCells:rp.map(z=>z.qual.length),supportHistogram:Array.from({length:7},(_,i)=>real.filter(x=>x===i).length),rotHistogram:Array.from({length:7},(_,i)=>rot.filter(x=>x===i).length),oracleAll,oracleMaj,results})
}
return{origins:cases.length,fixtures:fixtures+extraFixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));