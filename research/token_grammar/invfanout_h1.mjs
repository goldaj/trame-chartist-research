import {readFileSync} from "node:fs";
const H=3600000, lo=Date.UTC(2017,0,1), hi=Date.UTC(2022,0,1);
function gate(e){return Math.ceil((e+H)/H)*H}
function audit(txt) {
  const count=()=>({rows:0,endsOffClock:0,strictHour:0,shortBy60s:0,longBy60s:0,blockZero:0,txZero:0,blockDisordered:0,txDisordered:0,positiveGaps:0,gapsOver1h:0,overlaps:0,backwardStarts:0,syntheticGateHoursEarly:0,minSpan:null,maxSpan:null,maxGap:0,maxOverlap:0,minSpread:null,maxSpread:null,firstStart:null,lastEnd:null});
  const all=count(), years={}; let prev;
  for (const line of txt.split(/\r?\n/)){
    if(!/^\d/.test(line))continue;
    const c=line.split("\t"); if(c.length!==17)throw Error("unexpected columns");
    const [s,e,n,tx50,tx90,tx99,b50,b90,b99]=[0,1,2,4,6,8,10,12,14].map(k=>Number(c[k]));
    if(s<lo || e>=hi)continue;
    if(![s,e,n,tx50,tx90,tx99,b50,b90,b99].every(Number.isSafeInteger)||
       c[3]!=="0.5"||c[5]!=="0.9"||c[7]!=="0.99"||c[9]!=="0.5"||c[11]!=="0.9"||c[13]!=="0.99"||e<=s||n<0)throw Error("bad row");
    const k=new Date(s).getUTCFullYear(),span=e-s,gap=prev?s-prev.e:0;
    for(const o of [all,years[k]??=count()]){
      o.rows++;o.endsOffClock+=+(e%H!==0);o.strictHour+=+(span===H);
      o.shortBy60s+=+(span<H-60000);o.longBy60s+=+(span>H+60000);
      o.blockZero+=+(b50===0||b90===0||b99===0);o.txZero+=+(tx50===0||tx90===0||tx99===0);
      o.blockDisordered+=+(!(0<=b50&&b50<=b90&&b90<=b99));o.txDisordered+=+(!(0<=tx50&&tx50<=tx90&&tx90<=tx99));
      o.positiveGaps+=+(gap>0);o.gapsOver1h+=+(gap>H);o.overlaps+=+(gap<0);
      o.backwardStarts+=+(prev&&s<prev.s?1:0);o.maxGap=Math.max(o.maxGap,gap);o.maxOverlap=Math.max(o.maxOverlap,-gap);
      o.syntheticGateHoursEarly+=(gate(e)-(Math.floor(e/H)*H+H))/H;
      o.minSpan=Math.min(o.minSpan??span,span);o.maxSpan=Math.max(o.maxSpan??span,span);
      o.firstStart??=new Date(s).toISOString();o.lastEnd=new Date(e).toISOString();
      if(b50>0&&b90>=b50){const spread=b90-b50;o.minSpread=Math.min(o.minSpread??spread,spread);o.maxSpread=Math.max(o.maxSpread??spread,spread);}
    }
    prev={s,e};
  }
  return {all,years};
}
if(gate(2*H+1)!==4*H||gate(2*H)!==3*H)throw Error("gate fixture");
const fixture=audit(`${lo}\t${lo+H+1}\t1\t0.5\t0\t0.9\t0\t0.99\t0\t0.5\t0\t0.9\t0\t0.99\t0\ta\tb`);
if(fixture.all.blockZero!==1||fixture.all.txZero!==1)throw Error("percentile fixture");

function continuity(txt){
  const pl=txt.split(/\r?\n/).filter(x=>/^\d/.test(x)).map(x=>x.split("\t").slice(0,2).map(Number)).filter(([s,e])=>s>=lo&&e<hi);
  const out={};
  for(let y=2017;y<=2021;y++){
    const a=Date.UTC(y,0,1),b=Date.UTC(y+1,0,1);
    const c=pl.filter(([s,e])=>s<b&&e>a).map(([s,e])=>[Math.max(a,s),Math.min(b,e)]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
    let end=a,covered=0,largeGaps=0,maxGap=0;
    for(const [s,e] of c){const gap=Math.max(0,s-end);largeGaps+=+(gap>H);maxGap=Math.max(gap,maxGap);covered+=Math.max(0,e-Math.max(s,end));end=Math.max(e,end);}
    maxGap=Math.max(maxGap,b-end);largeGaps+=+(b-end>H);
    const d=pl.filter(([s])=>s>=a&&s<b);
    out[y]={coveredHours:covered/H,fractionCovered:covered/(b-a),gapsOver1h:largeGaps,maxGapHours:maxGap/H,duplicateExactInterval:d.length-new Set(d.map(x=>x.join(":"))).size,gateCollisions:d.length-new Set(d.map(x=>gate(x[1]))).size};
  }
  return out;
}

function duplicateValues(txt){
  const map=new Map(), conflict=new Set();let repeats=0,same=0;
  for(const line of txt.split(/\r?\n/)){
    if(!/^\d/.test(line))continue;
    const c=line.split("\t");if(+c[0]<lo||+c[1]>=hi)continue;
    const key=c.slice(0,2).join(":");const val=c.slice(2,15).join(":");
    if(map.has(key)){repeats++;if(map.get(key)===val)same++;else conflict.add(key);}
    else map.set(key,val);
  }
  return {uniqueWindows:map.size,repeatedIntervals:repeats,identicalNumericRepeat:same,ambiguousIntervals:conflict.size};
}

const [root,sample,observer]=process.argv.slice(2).map(p=>readFileSync(p,"utf8"));
const result={source_blob:"4f88ed126b5b36c525656765306dad77a29d5db3",source_lines:"1–36043",observer_i_blob:"a38dcc484330da3ec194a3fe266b49d7adec032d",root:audit(root),root_slice_25:audit(sample).all,observer_i_first_20:audit(observer.split(/\r?\n/).slice(0,20).join("\n")).all,root_union:continuity(root),first_gate_example_utc:new Date(gate(1585684628037)).toISOString(),duplicates:duplicateValues(root)};
console.log(JSON.stringify(result,null,2));
