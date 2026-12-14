'use strict';
const assert=require('node:assert/strict');
function parse(x,phase,type){
 const out=[];let s=0,n=0,clock=0;
 for(let i=phase+1;i<x.length;i+=2){
    const d=x[i]-x[i-1];s+=d;n++;
    clock+=type==='detail'?d:type==='pace'?Math.abs(d):0;
    if(Math.abs(clock)>=4||n===3){out.push([i+1,Math.sign(s)]);s=n=clock=0;}
 }
 return out;
}
function online(a,b,n){
 const qa=[],qb=[],out=[];
 for(let t=1;t<=n;t++){
   while(qa.length&&qa[0][0]<t-1)qa.shift();
   while(qb.length&&qb[0][0]<t-1)qb.shift();
   for(const v of a)if(v[0]===t)qa.push(v);
   for(const v of b)if(v[0]===t)qb.push(v);
   if(qa.length&&qb.length){
      const x=qa.shift(),y=qb.shift();
      assert.equal(t,Math.max(x[0],y[0]));
      out.push([t,x[0],y[0],x[1]===y[1]?x[1]:0]);
   }
 }
 return out;
}
function optimum(a,b){
 const D=Array.from({length:a.length+1},()=>Array(b.length+1).fill(0));
 for(let i=1;i<=a.length;i++)for(let j=1;j<=b.length;j++)
   D[i][j]=Math.max(D[i-1][j],D[i][j-1],D[i-1][j-1]+Number(Math.abs(a[i-1][0]-b[j-1][0])<=1));
 return D[a.length][b.length];
}

// State: next phase, previous sign, [sum,count] twice, unmatched previous output.
function seed(first){return [0,first,0,0,0,0,null];}
function step(st,v){
 const k=2+2*st[0], q=st.slice();
 q[k]+=v-st[1];q[k+1]++;
 const d=Math.abs(q[k])>=4||q[k+1]===3 ? Math.sign(q[k]) : null;
 if(d!==null)q[k]=q[k+1]=0;
 const both=d!==null&&st[6]!==null;
 const pair=both ? (st[0]===0?[d,st[6]]:[st[6],d]) : null;
 q[6]=both?null:d;q[0]^=1;q[1]=v;
 return [q,pair];
}
function run(word){
 let s=seed(word[0]),out=[];
 for(let t=2;t<=word.length;t++){
    const [q,p]=step(s,word[t-1]);s=q;
    if(p)out.push([t,p[0]===p[1]?p[0]:0,p[0]===-p[1]?p[0]:0]);
 }
 return out;
}
const stats={checks:0,twelve:{matched:0,equal:0,aligned:0},states:0,edges:0,shortest_equal:null,shortest_aligned:null};
for(let l=1;l<=12;l++)for(let n=0;n<2**l;n++){
 const word=Array.from({length:l},(_,i)=>(n>>i)&1?1:-1);
 const a=parse(word,0,'detail'), b=parse(word,1,'detail');
 const pairs=online(a,b,l), f=run(word);
 assert.deepEqual(f.map(z=>z.slice(0,2)),pairs.map(z=>[z[0],z[3]]));
 assert.deepEqual(f.map(z=>[z[0],z[2]]),online(a,b.map(([t,s])=>[t,-s]),l).map(z=>[z[0],z[3]]));
 stats.checks++;
 if(l===12){stats.twelve.matched+=f.length;stats.twelve.equal+=f.filter(z=>z[1]!==0).length;stats.twelve.aligned+=f.filter(z=>z[2]!==0).length;}
}
const q=[[-1],[1]].map(w=>[seed(w[0]),w]);
const seen=new Set(q.map(([s])=>JSON.stringify(s)));
for(let i=0;i<q.length;i++){
 const [s,w]=q[i];
 for(const c of [-1,1]){
    const [z,p]=step(s,c);
    const word=[...w,c];
    if(p&&p[0]!==0){
       if(!stats.shortest_equal&&p[0]===p[1])stats.shortest_equal=word;
       if(!stats.shortest_aligned&&p[0]===-p[1])stats.shortest_aligned=word;
    }
    const key=JSON.stringify(z);
    if(!seen.has(key)){seen.add(key);q.push([z,word]);}
    stats.edges++;
 }
 assert.ok(q.length<4096);
}
stats.states=q.length;
console.log(JSON.stringify(stats,null,2));
