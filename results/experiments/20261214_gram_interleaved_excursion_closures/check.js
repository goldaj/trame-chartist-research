function parse(s){const x=[0,0],open=[null,null],out=[];
for(let i=0;i<s.length;i++){if(!s[i])continue;const j=Math.abs(s[i])-1,k=1-j;
 if(x[j]===0)open[j]={start:i,other:open[k]};
 x[j]+=Math.sign(s[i]); if(x[j]===0){const f=open[j];out.push({i,j,d:i-f.start,wrapped:f.other!==null&&f.other===open[k]});open[j]=null;}
}return out;}
const a=[2,1,-1,-2,0],b=[1,2,-2,-1,0];let checked=0,wrapped=0,closures=0;
const wire=(q)=>JSON.stringify(q);
for(let z=0;z<3125;z++){const s=Array.from({length:5},(_,i)=>Math.floor(z/5**i)%5-2),out=parse(s);
for(let n=0;n<6;n++){if(wire(parse(s.slice(0,n)))!==wire(out.filter(x=>x.i<n)))throw Error('prefix');checked++;}
closures+=out.length; wrapped+=out.filter(x=>x.wrapped).length;
}
const a0=parse(a),b0=parse(b); 
if(a0[0].d!==b0[0].d||a0[1].d!==b0[1].d||a0[0].j===b0[0].j||!a0[0].wrapped||!b0[0].wrapped)throw Error('identity');
const c=[2,1,-2,-1,0],d=[1,2,-1,-2,0];
if(parse(c).some(x=>x.wrapped)||parse(d).some(x=>x.wrapped))throw Error('cross');
const e=[2,0,-2,1,-1],f=[2,1,-1,-2,0];
// Match same durations and signs by supplying a 6th tick in the disjoint fixture.
const g=[2,0,0,-2,1,-1];
const sync=q=>wire(parse(q).map(({j,d})=>[j,d]).sort());
if(sync(f)!==sync(g)||!parse(f).some(x=>x.wrapped)||parse(g).some(x=>x.wrapped))throw Error('duration witness');
console.log(JSON.stringify({checked,wrapped,closures,witness:{nestBA:a0,nestAB:b0,crossBA:parse(c),crossAB:parse(d),sameDurations:parse(g)}}));
