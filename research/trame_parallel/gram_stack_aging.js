function cut(w){
  const stack=[],hist=[0,0,0,0,0],age=[0,0];
  let max=0,wall=0;
  for(let k=0;k<w.length;k++){
    const x=w[k];hist[x+2]++;
    if(x){
      if(stack.length&&stack.at(-1)[0]===-x){const [s,t]=stack.pop();age[Math.abs(s)-1]+=k-t;}
      else stack.push([x,k]);
      max=Math.max(max,stack.length);
    }
    wall+=stack.length;
    if(x&&stack.length===0&&max>=2){
      if(age[0]+age[1]!==wall)throw Error('area');
      return {k:k+1,max,wall,hist,age};
    }
  }
  return null;
}
function audit(){
  const n=8,map=new Map(),seen=new Set();let words=0,closed=0,examples={};
  for(let i=0;i<5**n;i++){
    let u=i,w=Array.from({length:n},()=>{let x=u%5-2;u=Math.floor(u/5);return x});
    words++;
    const z=cut(w);if(!z)continue;
    closed++;
    const p=w.slice(0,z.k),key=p.join();if(seen.has(key))continue;seen.add(key);
    const k=[z.k,z.max,z.wall,...z.hist].join();
    const cell=map.get(k)||[new Map(),new Map()];
    const a=z.age[0]-z.age[1],b=Math.abs(a);
    for(const [j,value] of [[0,a],[1,b]]){
      if(!cell[j].has(value))cell[j].set(value,p);
      if(cell[j].size>1&&(!examples[j]||p.length<examples[j][0].length))
          examples[j]=[...cell[j].values()].slice(0,2);
    }
    map.set(k,cell);
  }
  let split=[0,0];
  for(const z of map.values())for(let j=0;j<2;j++)split[j]+=z[j].size>1;
  return {words,closed,prefixes:seen.size,cells:map.size,split,examples,
    features:Object.fromEntries(Object.entries(examples).map(([k,v])=>[k,v.map(cut)]))};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
