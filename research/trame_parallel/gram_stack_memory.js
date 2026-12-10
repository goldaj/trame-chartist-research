function cut(w){
  const s=[],hist=[0,0,0,0,0];
  let max=0,wall=0,event=0,k=0;
  for(const x of w){
    k++;hist[x+2]++;
    if(x){
      if(s.length&&s.at(-1)===-x)s.pop();else s.push(x);
      max=Math.max(max,s.length);
      event+=s.length;
    }
    wall+=s.length;
    if(x&&s.length===0&&max>=2)return {k,hist,max,wall,event};
  }
  return null;
}
function audit(){
  const n=8,map=new Map();
  let closes=0,prefixes=new Set(),cells={wall:0,event:0},fixtures={};
  for(let i=0;i<5**n;i++){
    let u=i;const w=Array.from({length:n},()=>{const z=u%5-2;u=Math.floor(u/5);return z});
    const v=cut(w);
    if(!v)continue;
    closes++;
    if(i%97===0){
      if(JSON.stringify(v)!==JSON.stringify({...cut(w.map(x=>-x)),hist:[...v.hist]}))throw Error('sign');
      if(cut(w.slice(0,v.k-1)))throw Error('prefix');
    }
    const p=w.slice(0,v.k),t=p.join();
    if(prefixes.has(t))continue;
    prefixes.add(t);
    const key=[v.k,v.max,...v.hist].join();
    const cell=map.get(key)||{wall:new Map(),event:new Map()};
    for(const z of ["wall","event"]){
      if(!cell[z].has(v[z]))cell[z].set(v[z],p);
      if(cell[z].size>1&&(!fixtures[z]||p.length<fixtures[z][0].length))
          fixtures[z]=[...cell[z].values()].slice(0,2);
    }
    map.set(key,cell);
  }
  for(const v of map.values())for(const k of Object.keys(cells))if(v[k].size>1)cells[k]++;
  return {words:5**n,closes,unique:prefixes.size,matched_cells:map.size,split_cells:cells,fixtures,
    fixture_features:Object.fromEntries(Object.entries(fixtures).map(([k,v])=>[k,v.map(cut)]))};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
