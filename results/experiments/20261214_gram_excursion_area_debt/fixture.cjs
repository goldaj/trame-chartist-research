function parse(q,hard){
 let p=0,a=0,plus=false,minus=false;const out=[];
 for(let i=0;i<q.length;i++){
    p+=q[i];a+=p;plus||=p>0;minus||=p<0;
    if(p===0&&(!hard||(a===0&&plus&&minus))){
       out.push(i+1);p=0;a=0;plus=false;minus=false;
    }
 }
 return out;
}
let groups=new Map(), firstBase={}, firstHard={}, total=[0,0], gates=[0,0], comparisons=0, rare=[];
for(let w=0;w<4096;w++){
 const q=Array.from({length:12},(_,i)=>(w>>i)&1?1:-1),b=parse(q,false),c=parse(q,true);
 for(const [j,p,m] of [[0,b,firstBase],[1,c,firstHard]]){
    const t=p[0]??0;m[t]=(m[t]||0)+1;total[j]+=p.length;gates[j]+=Number(!!p.length);
 }
 if(c.some(x=>!b.includes(x)))throw Error('not subpartition');
 if(JSON.stringify(c)!==JSON.stringify(parse(q.map(x=>-x),true)))throw Error('mirror');
 for(let i=0;i<=12;i++){
    if(JSON.stringify(c.filter(x=>x<=i))!==JSON.stringify(parse(q.slice(0,i),true)))throw Error('prefix');
    comparisons++;
 }
 const id=[q.filter(x=>x===1).length,q.slice(1).filter((x,i)=>x!==q[i]).length,b[0]??0].join(',');
 const d=groups.get(id)??new Map();
 if(!d.has(c[0]??0))d.set(c[0]??0,q.map(x=>x>0?'+':'-').join(''));
 groups.set(id,d);
}
const different=[...groups].filter(([k,v])=>v.size>1);
console.log(JSON.stringify({gates,total,firstBase,firstHard,comparisons,groups:groups.size,different:different.length,ex:[different[0][0],[...different[0][1]].slice(0,3)]}));
