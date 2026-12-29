function run(raw){
const A=(x,m)=>{if(!x)throw Error(m)};let h=0xcbf29ce484222325n;for(let i=0;i<raw.length;i++)h=((h^BigInt(raw.charCodeAt(i)))*0x100000001b3n)&0xffffffffffffffffn;A(h.toString(16)==="8bc16902c74ab2e0","hash");
function cents(s){A(/^\d+(?:\.\d{1,2})?$/.test(s),"decimal");let [a,b=""]=s.split(".");return 100*Number(a)+Number((b+"00").slice(0,2))}
const rows=raw.trimEnd().split("\n").slice(1).map(l=>{let a=l.split(",");return {d:Date.parse(a[0].replace(" ","T")),o:cents(a[1]),h:cents(a[2]),l:cents(a[3]),c:cents(a[4]),v:Math.round(Number(a[5])*1e8)}});A(rows.length===3653&&rows[0].d===Date.UTC(2012,0,1)&&rows.at(-1).d===Date.UTC(2021,11,31),"dates");A(rows.every((r,i)=>Number.isSafeInteger(r.v)&&r.v>=0&&r.l>0&&r.l<=Math.min(r.o,r.c)&&Math.max(r.o,r.c)<=r.h&&(!i||r.d-rows[i-1].d===86400000)),"grid");

const sum=a=>a.reduce((x,y)=>x+y,0);function rng(seed){return()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296}}

















const names=["LAST","COUNT","TOUCH-COUNT","AMBIG","LAST-TOUCH","FIRST-LAST","LAST-RESYNC","LAST-NAIVE","LAST-AMBIG","LAG-RESYNC"],sizes=[2,18,81,4,8,16,8,8,8,8];
// 0 none, 1 low, 2 high, 3 unknown order of two barriers.
function parse(word){let first=0,last=0,amb=0,recovered=0,lo=0,hi=0;for(let s of word){if(!s)continue;lo+=+((s&1)!==0);hi+=+((s&2)!==0);if(!first)first=s;if(last===3&&(s===1||s===2))recovered=1;if(s===3)amb=1;last=s}return{first,last,amb,recovered,lo,hi}}
function f(i,rs){
 let a=Array.from({length:8},(_,k)=>+(rs[i-7+k].c>rs[i-8+k].c));
 // Anchors set once before window; threshold median of the preceding 16 absolute ranges.
 function word(end){let j=end-8,mid=rs[j].c,rr=rs.slice(j-15,j+1).map(z=>z.h-z.l).sort((a,b)=>a-b),d=Math.max(1,(rr[7]+rr[8])/2),low=mid-d,high=mid+d;return rs.slice(j+1,end+1).map(z=>(z.l<=low?1:0)+(z.h>=high?2:0))}
 let w=word(i),x=parse(w),lag=parse(word(i-7));
 let n=w.map((s,k)=>s===3?(a[k]?2:1):s),naive=parse(n),last=a[7];
 return{features:[last,9*last+sum(a),9*x.lo+x.hi,2*x.amb+x.recovered,4*last+(x.lo===0&&x.hi===0?0:x.hi>x.lo?2:x.lo>x.hi?1:3),4*x.first+x.last,4*last+x.last,4*last+naive.last,4*last+2*x.amb+x.recovered,4*last+lag.last],x}
}
let fixtures=0;for(let z=0;z<65536;z++){let w=Array.from({length:8},(_,i)=>(z>>(2*i))&3),p=parse(w);let non=w.filter(Boolean);A(p.first===(non[0]||0)&&p.last===(non.at(-1)||0),"endpoints");A(p.lo===w.filter(x=>(x&1)!==0).length&&p.hi===w.filter(x=>(x&2)!==0).length,"counts");for(let j=0;j<w.length;j++){let q=parse(w.slice(0,j));A(q.last===(w.slice(0,j).filter(Boolean).at(-1)||0),"causal")}fixtures++}
A(parse([3,0,2]).first===3&&parse([3,0,2]).last===2&&parse([3,0,2]).recovered===1,"resync");
let cases=[],prefix=0;for(let i=32;i<rows.length-1;i++){let {features:k,x}=f(i,rows);A(k.every((v,j)=>v>=0&&v<sizes[j]),"alphabet");if(i%31===0){A(JSON.stringify(f(i,rows))===JSON.stringify(f(i,rows.slice(0,i+1))),"prefix");prefix++}cases.push({d:rows[i+1].d,y:+(rows[i+1].c>rows[i].c),k,x})}

function eligible(z){return z.x.recovered===1&&(z.x.last===1||z.x.last===2)}
function key(z,side){return z.k[0]*20+ (2*z.x.amb+z.x.recovered)*5+side}
function arm(z,mode){if(!eligible(z))return key(z,z.x.last);return key(z,mode===0?z.x.last:mode===1?4:3-z.x.last)}
function train(tr){
 const mass=[0,0],count=Array.from({length:2},()=>Array(40).fill(0)),last=Array.from({length:2},()=>Array(2).fill(0));
 for(const z of tr){mass[z.y]++;last[z.y][z.k[0]]++;count[z.y][arm(z,0)]+=.5;count[z.y][arm(z,1)]+=.5}
 A(count.every((a,y)=>sum(a)===mass[y]),"class mass");
 function p(t,k,sz){let u=(t[0][k]+4/sz)/(mass[0]+4),v=(t[1][k]+4/sz)/(mass[1]+4);return v/(u+v)}
 return{prob:z=>p(last,z.k[0],2),at:k=>p(count,k,40),support:k=>count[0][k]+count[1][k]}
}
A(eligible({x:parse([3,0,2])})&&!eligible({x:parse([3,2,3])}),"mask final known");
A(arm({k:[1],x:parse([3,0,2])},0)!==arm({k:[1],x:parse([3,0,2])},1),"different tokens");
let windows=[];for(let lo=2015;lo<=2020;lo++){let hi=lo===2020?2022:lo+1,bound=Date.UTC(lo-1,0,1),start=Date.UTC(lo,0,1),end=Date.UTC(hi,0,1),tr=cases.filter(x=>x.d<bound),cal=cases.filter(x=>x.d>=bound&&x.d<start),te=cases.filter(x=>x.d>=start&&x.d<end),m=train(tr);
A(tr.at(-1).d<cal[0].d&&cal.at(-1).d<te[0].d,"split");
let y=te.map(z=>z.y),ix=y.map((_,i)=>i),rd=rng(20261229+lo);let boots=Array.from({length:1000},()=>{let ii=[];while(ii.length<y.length){let k=Math.floor(rd()*y.length);for(let j=0;j<30&&ii.length<y.length;j++)ii.push((k+j)%y.length)}return ii});
let mask=te.map(z=>eligible(z)&&[0,1,2].every(k=>m.support(arm(z,k))>0));
let base=te.map(z=>m.prob(z));let probs=[base,...[0,1,2].map(k=>te.map((z,i)=>mask[i]?m.at(arm(z,k)):base[i]))];
let all=probs.map(p=>p.map(v=>+(v>.5)));
function ba(v,ii){let n=[0,0],k=[0,0];for(let i of ii){n[y[i]]++;k[y[i]]+=v[i]}return(k[0]/n[0]+k[1]/n[1])/2}
let res=all.map((d,j)=>{let ok=d.map((v,i)=>+(v===y[i]));function compare(b){let diff=ok.map((v,i)=>v-+(all[b][i]===y[i])),bt=boots.map(ii=>ba(diff,ii)).filter(Number.isFinite).sort((a,b)=>a-b);return{delta:ba(diff,ix),lower:bt[Math.floor(bt.length*.05)],repairs:diff.filter(v=>v===1).length,harms:diff.filter(v=>v===-1).length,flips:d.filter((v,i)=>v!==all[b][i]).length}}return{name:["LAST","REAL","MASK","INVERT"][j],ba:ba(ok,ix),brier:sum(probs[j].map((p,i)=>(p-y[i])**2))/y.length,vsLAST:compare(0),vsMASK:compare(2),vsINVERT:compare(3)}});
let oracle=ba(ix.map(i=>+(all[0][i]===y[i]||mask[i])),ix);
windows.push({lo,hi,n:y.length,train:tr.length,cal:cal.length,eligible:te.filter(eligible).length,supported:mask.filter(Boolean).length,trainEligible:tr.filter(eligible).length,results:res,oracle})}
return{origins:cases.length,fixtures:fixtures+2,prefix,windows}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(require("fs").readFileSync(process.argv[2],"utf8")),null,2));
