function tokens(path,mode="strict",window=5){
 let hist=[[],[]],out=[],before=0,gap=0;
 const ref0=[[0,1,1,2,2],[0,1,1,2,2]];
 for(let i=0;i<path.length;i++){
  const p=path[i];
  if(p===null){hist=[[],[]];before=gap=0;continue}
  if(hist[0].length>=window){
   const ref=mode==='fixed'?ref0:hist;
   const ints=ref.map((a,j)=>[a.filter(x=>x<p[j]).length,a.filter(x=>x<=p[j]).length]);
   let state=ints[0][0]>ints[1][1]?1:ints[1][0]>ints[0][1]?-1:0;
   if(mode==='mid')state=Math.sign(ints[0][0]+ints[0][1]-ints[1][0]-ints[1][1]);
   if(!state){if(before)gap++}
   else {
    if(before&&before!==state)out.push({i,from:before,to:state,type:gap?'bridge':'jump',gap})
    before=state;gap=0;
   }
  }
  for(let j=0;j<2;j++){hist[j].push(p[j]);if(hist[j].length>window)hist[j].shift();}
 }
 return out;
}
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);const A=[[0,0],[0,2],[2,0],[2,2]];let checks=0,amb=0,mid=0,fixed=0,br=0;
for(let z=0;z<65536;z++){
 const p=Array.from({length:8},(_,i)=>A[(z>>(2*i))&3]);const a=tokens(p),b=tokens(p,'mid'),d=tokens(p,'fixed');amb+=a.length;mid+=b.length;fixed+=d.length;br+=a.filter(x=>x.type==='bridge').length;
 for(let i=0;i<=8;i++){if(!eq(tokens(p.slice(0,i)),a.filter(x=>x.i<i)))throw Error('prefix');checks++;}
 if(!eq(a,tokens(p.map(([x,y])=>[7+x*x,12+5*y]))))throw Error('rank invariance');
 if(!eq(a,tokens(p.map(([x,y])=>[y,x])).map(x=>({...x,from:-x.from,to:-x.to}))))throw Error('channels');
 const r=tokens([...p,null,...p]);if(!eq(r.slice(a.length).map(x=>({...x,i:x.i-9})),a))throw Error('gap');
}
console.log(JSON.stringify({checks,strict:amb,mid,fixed,bridges:br}));

