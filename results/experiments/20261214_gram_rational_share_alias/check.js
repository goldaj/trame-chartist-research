const vals=[-2,-1,1,2],sg=Math.sign;
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function run(w){
 let u=0,s=0,prev=null,path=[];
 for(let i=0;i<w.length;i++){
  const h=w[i];u+=Math.max(0,h);s+=Math.abs(h);
  const simple=0<u&&u<s&&s/gcd(u,s)<=4;
  if(simple){
   if(path.length&&i+1>=4){
    const err=path.map(([a,b])=>a*s-b*u);
    return {f:i+1,err,area:sg(err.reduce((a,b)=>a+b,0)),last:sg(h),finish:[u,s],start:prev};
   }
   prev=[u,s];path=[];
  }else if(prev)path.push([u,s]);
 }
 return null;
}
const cnt={paths:0,emits:0,oneSide:0,crossing:0,areaZero:0,nonAlias:0,equalsLast:0,oppLast:0,crossingNonAlias:0};
const fixtures={};
function gen(w){
 if(w.length<8){for(const x of vals)gen([...w,x]);return;}
 cnt.paths++;const d=run(w);if(!d)return;cnt.emits++;
 const pos=d.err.some(x=>x>0),neg=d.err.some(x=>x<0),cross=pos&&neg;
 if(sg(d.err.at(-1))!==-d.last)throw Error('last exact');
 if(cross)cnt.crossing++;
 else{cnt.oneSide++;if(d.area!==-d.last)throw Error('one-side exact');}
 if(d.area===0)cnt.areaZero++;
 if(d.area===d.last)cnt.equalsLast++;
 if(d.area===-d.last)cnt.oppLast++;
 else {cnt.nonAlias++;cnt.crossingNonAlias+=+cross;fixtures.nonAlias??={w,d};}
 if(cross&&d.area===-d.last)fixtures.crossingWithAlias??={w,d};
 if(JSON.stringify(run(w.slice(0,d.f)))!==JSON.stringify(d))throw Error('prefix');
}
gen([]);console.log(JSON.stringify({cnt,fixtures},null,2));