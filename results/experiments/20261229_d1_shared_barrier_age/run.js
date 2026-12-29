function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

















const names=["LAST","COUNT","LAST-SIDE","LAST-AGE","LAST-SIDE-AGE","LAST-ROT-AGE","LAST-LAG-AGE","LAST-UNIQUE-AGE","LAST-UNKNOWN-AGE"],sizes=[2,18,8,10,40,40,40,10,10];
function age(w,keep){let t=w.findLastIndex(keep);let a=t<0?8:7-t;return a===8?4:a===0?0:a<=2?1:a<=4?2:3}
// 0 none, 1 low, 2 high, 3 unknown order of two barriers.
function parse(word){let first=0,last=0,amb=0,recovered=0,lo=0,hi=0;for(let s of word){if(!s)continue;lo+=+((s&1)!==0);hi+=+((s&2)!==0);if(!first)first=s;if(last===3&&(s===1||s===2))recovered=1;if(s===3)amb=1;last=s}return{first,last,amb,recovered,lo,hi}}
function f(i,rs){
 let a=Array.from({length:8},(_,k)=>+(rs[i-7+k].c>rs[i-8+k].c));
 // Anchors set once before window; threshold median of the preceding 16 absolute ranges.
 function word(end){let j=end-8,mid=rs[j].c,rr=rs.slice(j-15,j+1).map(z=>z.h-z.l).sort((a,b)=>a-b),d=Math.max(1,(rr[7]+rr[8])/2),low=mid-d,high=mid+d;return rs.slice(j+1,end+1).map(z=>(z.l<=low?1:0)+(z.h>=high?2:0))}
 let w=word(i),x=parse(w),lag=parse(word(i-7));
 let r=[...w.slice(1),w[0]],l=word(i-7),last=a[7],aa=age(w,s=>s!==0),ra=age(r,s=>s!==0),la=age(l,s=>s!==0),u=age(w,s=>s===1||s===2),z=age(w,s=>s===3);
 return{features:[last,9*last+sum(a),4*last+x.last,5*last+aa,20*last+5*x.last+aa,20*last+5*parse(r).last+ra,20*last+5*lag.last+la,5*last+u,5*last+z],x:{...x,aa,ra,la,u,z}}
}
let fixtures=0;for(let z=0;z<65536;z++){let w=Array.from({length:8},(_,i)=>(z>>(2*i))&3),p=parse(w);let non=w.filter(Boolean);A(p.first===(non[0]||0)&&p.last===(non.at(-1)||0),"endpoints");A(p.lo===w.filter(x=>(x&1)!==0).length&&p.hi===w.filter(x=>(x&2)!==0).length,"counts");for(let j=0;j<w.length;j++){let q=parse(w.slice(0,j));A(q.last===(w.slice(0,j).filter(Boolean).at(-1)||0),"causal")}A(age(w,s=>s!==0)===age(w.map(v=>v===1?2:v===2?1:v),s=>s!==0),"mirror age");A(age(w,s=>s===1||s===2)>=age(w,s=>s!==0),"unique age");fixtures++}
A(parse([3,0,2]).first===3&&parse([3,0,2]).last===2&&parse([3,0,2]).recovered===1,"resync");
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let {features:k,x}=f(i,rows);A(k.every((v,j)=>v>=0&&v<sizes[j]),"alphabet");if(i%31===0){A(JSON.stringify(f(i,rows))===JSON.stringify(f(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k,x})}

function weightFit(tr,mode){
 const n=[0,0],count=Array.from({length:2},()=>Array(10).fill(0));
 for(const z of tr){n[z.y]++;if(mode===0)count[z.y][z.k[3]]++;else if(mode===1)count[z.y][z.k[7]]++;else {count[z.y][z.k[3]]+=.5;count[z.y][z.k[7]]+=.5}}
 A(count.every((a,y)=>sum(a)===n[y]),"class mass");return Array.from({length:10},(_,k)=>{let u=(count[0][k]+.4)/(n[0]+4),v=(count[1][k]+.4)/(n[1]+4);return v/(u+v)})
}
function baseFit(tr){let n=[0,0],counts=[[0,0],[0,0]];for(let z of tr){n[z.y]++;counts[z.y][z.k[0]]++}return [0,1].map(k=>{let u=(counts[0][k]+2)/(n[0]+4),v=(counts[1][k]+2)/(n[1]+4);return v/(u+v)})}
let windows=[];for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end);A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");
 let p=baseFit(tr),f=[0,1,2].map(m=>weightFit(tr,m)),names=["LAST","ANY-ANY","UNIQUE-UNIQUE","ANY-UNIQUE","UNIQUE-ANY","SHARED-ANY","SHARED-UNIQUE"];
 let probs=[te.map(z=>p[z.k[0]]),...[0,1,0,1,2,2].map((j,i)=>te.map(z=>f[j][z.k[[3,7,7,3,3,7][i]]]))],all=probs.map(pp=>pp.map(x=>+(x>.5))),y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo),boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
 function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
 let diff=te.filter(z=>z.k[3]!==z.k[7]).length,trainDiff=tr.filter(z=>z.k[3]!==z.k[7]).length,sd=all[5].filter((v,i)=>v!==all[6][i]).length;A(sd<=diff,"shared flip outside diff");
 let results=all.map((d,j)=>{let ok=d.map((v,i)=>+(v===y[i]));function compare(b){let dd=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(dd,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(dd,ix),lower:bt[Math.floor(bt.length*.05)],repairs:dd.filter(v=>v===1).length,harms:dd.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:names[j],ba:ba(ok,ix),vsLAST:compare(0),vsANY:compare(1),vsUNIQUE:compare(2),vsSHAREDANY:compare(5),vsSHAREDUNIQUE:compare(6)}});
 let diag={diff,trainDiff,fitOnlySameAny:all[1].filter((v,i)=>v!==all[4][i]).length,fitOnlySameUnique:all[2].filter((v,i)=>v!==all[3][i]).length,withinAny:all[1].filter((v,i)=>v!==all[3][i]).length,withinUnique:all[2].filter((v,i)=>v!==all[4][i]).length,withinShared:sd};A(diag.withinAny<=diff&&diag.withinUnique<=diff,"within same fit");
 windows.push({lo,hi,n:te.length,train:tr.length,diag,results})}return{fixtures,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
