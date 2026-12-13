function main(){
function calc(w){
 const x=[0,0,0],area=[0,0,0],par=[0,0,0],cnt=Array(6).fill(0),p=[0,1,2,3];
 const planes=[[0,1],[0,2],[1,2]];
 let switches=0,prev=-1,first=w[0]>>1;
 for(let j=0;j<w.length;j++){
  const k=w[j],a=k>>1,s=k%2?-1:1;
  for(let h=0;h<3;h++){
   const [l,r]=planes[h];area[h]+= a===r?x[l]*s:a===l?-x[r]*s:0;
  }
  x[a]+=s;cnt[k]++;par[a]+=j%2?1:-1;switches+=prev>=0&&prev!==a;prev=a;
  [p[a],p[a+1]]=[p[a+1],p[a]];
  if(x.every(z=>z===0)){
   const vis=new Set(),typ=[];
   for(let z=0;z<4;z++){
    if(vis.has(z))continue;
    let c=0,i=z;
    do{vis.add(i);i=p[i];c++;}while(i!==z);
    typ.push(c);
   }
   const key1=JSON.stringify([j+1,cnt,par]), key2=JSON.stringify([j+1,cnt,par,area,first,prev,switches]);
   return {len:j+1,key1,key2,ty:typ.sort().join(""),p};
  }
 }
 return null;
}
const count={short:0,ten:0},gs=[new Map(),new Map(),new Map()],langs={};const examples=[null,null,null];
function evalWord(w){
 const r=calc(w);
 if(r===null||r.len!==w.length)throw Error("boundary");

 if(w.length<10){count.short++;return;}
 count.ten++;langs[r.ty]=(langs[r.ty]||0)+1;
 if(calc(w.slice().reverse()).ty!==r.ty)throw Error("inverse changed cycle type");
 const tr=Array(9).fill(0);
 for(let i=1;i<w.length;i++)tr[3*(w[i-1]>>1)+(w[i]>>1)]++;
 const keys=[r.key1,r.key2,JSON.stringify([JSON.parse(r.key2),tr])];
 for(let j=0;j<3;j++){
  const k=keys[j];
  if(!gs[j].has(k))gs[j].set(k,new Map());
  const a=gs[j].get(k);
  if(!a.has(r.ty)&&a.size&&!examples[j]){
    const witnesses=[...a.values(),w.slice()];
    let rot=0,skip=0;
    for(const src of witnesses){
     const s=calc(src);
     for(let i=1;i<src.length;i++){
      const v=calc(src.slice(i).concat(src.slice(0,i)));
      if(v.len!==s.len){skip++;continue;}
      if(v.ty!==s.ty)throw Error("admissible rotation changed cycle type");
      rot++;
     }
    }
    examples[j]={summary:JSON.parse(k),witnesses,admissibleRotations:rot,skippedRotations:skip};
  }
  if(!a.has(r.ty))a.set(r.ty,w.slice());
 }
}
function go(w,x,y,z){
 if(w.length&&(x===0&&y===0&&z===0)){evalWord(w);return;}
 if(w.length+Math.abs(x)+Math.abs(y)+Math.abs(z)>10||w.length===10)return;
 for(let k=0;k<6;k++){
  const d=k%2?-1:1,ax=k>>1;
  go([...w,k],x+(ax===0?d:0),y+(ax===1?d:0),z+(ax===2?d:0));
 }
}
go([],0,0,0);
if(count.short!==23790)throw Error("short frozen count not reproduced");
return {count,typeCounts:langs,groups:gs.map(g=>g.size),groupsWithCollision:gs.map(g=>[...g.values()].filter(x=>x.size>1).length),examples};
}
console.log(JSON.stringify(main(),null,2));
