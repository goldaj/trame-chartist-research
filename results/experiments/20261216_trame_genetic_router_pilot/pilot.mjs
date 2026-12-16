// Run with Node.js >=18: node pilot.mjs
function rng(seed){
 let x=seed|0;if(!x)x=0x6d2b79f5;
 return ()=>{x^=x<<13;x^=x>>>17;x^=x<<5;return (x>>>0)/4294967296};
}
const pick=(rng,n)=>Math.floor(rng()*n);
const atom=(i,a)=>({i,a});
function canon(a,b){if(a.i===b.i)return null;return a.i<b.i?[a,b]:[b,a]}
const key=g=>g.map(a=>2*a.i+a.a).join('/');
const genes=[];
for(let i=0;i<16;i++)for(let j=i+1;j<16;j++)for(let a=0;a<2;a++)for(let b=0;b<2;b++)genes.push(canon(atom(i,a),atom(j,b)));
const simple=Array.from({length:32},(_,i)=>[atom(i>>1,i&1)]);
const planted=key(canon(atom(2,1),atom(11,0)));
function make(seed,size,world){
 const random=rng(seed),blocks=[];
 for(let b=0;b<4;b++){
  const rows=[];
  for(let i=0;i<size;i++){
   const x=pick(random,65536),y=pick(random,2);
   const p=((x>>2&1)===1&&(x>>11&1)===0);
   const a=y^Number(random()<.30),c=y^Number(random()<(world==='null'?.30:p?.12:.48));
   rows.push({x,y,a,c});
  }blocks.push(rows);
 }
 return blocks;
}
function evalG(g,blocks){
 const s=blocks.map(rows=>{
  const all=[0,0],hit=[0,0];
  for(const z of rows){
   const b=g.length&&g.every(q=>(z.x>>q.i&1)===q.a);
   const p=b?z.c:z.a;all[z.y]++;hit[z.y]+=Number(p===z.y);
  }
  if(!all[0]||!all[1])throw new Error('Empty class');
  return (hit[0]/all[0]+hit[1]/all[1])/2;
 });
 const mean=s.reduce((a,b)=>a+b)/s.length;
 return {mean,fit:mean-.25*(Math.max(...s)-Math.min(...s))};
}
function cmp(a,b){return b.fit-a.fit||(a.k<b.k?-1:a.k>b.k?1:0)}
function optimize(seed,dev,mode){
 const random=rng(seed^0x39c59a0b), seen=new Map,pop=[];
 function test(g){const k=key(g),score=evalG(g,dev);const row={k,g,...score};seen.set(k,row);pop.push(row);pop.sort(cmp);if(pop.length>12)pop.pop();}
 function immigrant(){for(let i=0;i<4096;i++){const g=genes[pick(random,genes.length)];if(!seen.has(key(g)))return g;}return genes.find(g=>!seen.has(key(g)));}
 function tournament(){return Array.from({length:3},()=>pop[pick(random,pop.length)]).sort(cmp)[0].g;}
 while(seen.size<12)test(immigrant());
 while(seen.size<96){
  let g=null;
  if(mode==='gen'&&random()>=.25){
   for(let j=0;j<20&&!g;j++){
    const a=tournament(),b=tournament(),c=[a[pick(random,2)],b[pick(random,2)]];
    c[pick(random,2)]=atom(pick(random,16),pick(random,2));
    const h=canon(...c);if(h&&!seen.has(key(h)))g=h;
   }
  }
  test(g??immigrant());
 }
 if(seen.size!==96)throw Error('Budget mismatch');
 return pop[0];
}
function bench(){
 if(genes.length!==480||new Set(genes.map(key)).size!==480)throw Error('Bad space');
 const out={};
 for(const world of ['plant','null']){
  const rows=[];
  for(let seed=1;seed<=16;seed++){
   const dev=make(seed^0x72a64410,256,world);
   const g=optimize(seed,dev,'gen'),r=optimize(seed,dev,'random');
   const a={g:[],...evalG([],dev)};
   const s=simple.map(g=>({g,k:key(g),...evalG(g,dev)})).sort(cmp)[0];
   // Test data are generated only after all choices have been frozen.
   const test=make(seed^0x132b2c3d,1024,world);
   const d={seed};
   for(const [k,v] of Object.entries({gen:g,random:r,base:a,simple:s})){
    d[k]={key:key(v.g),dev:v.mean,test:evalG(v.g,test).mean};
   }
   rows.push(d);
  }
  const metrics={};
  for(const mode of ['gen','random','base','simple']){
   metrics[mode]={dev:rows.reduce((s,x)=>s+x[mode].dev,0)/rows.length,
    test:rows.reduce((s,x)=>s+x[mode].test,0)/rows.length,
    found:rows.filter(x=>x[mode].key===planted).length};
  }
  out[world]={metrics,genWins:rows.filter(x=>x.gen.test>x.random.test).length,
   ties:rows.filter(x=>x.gen.test===x.random.test).length,rows};
 }
 return out;
}
console.log(JSON.stringify(bench(),null,2));
