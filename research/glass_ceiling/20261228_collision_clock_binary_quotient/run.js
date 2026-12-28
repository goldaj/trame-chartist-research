function run(){
const A=(x,m)=>{if(!x)throw Error(m)};const sum=w=>w.reduce((a,b)=>a+b,0);function pair(w,mode){let s=new Set(),repeat=false;for(let i=1;i<w.length;i++){let a=w[i-1]+1,b=w[i]+1,k=mode==="undirected"?3*Math.min(a,b)+Math.max(a,b):mode==="vertex"?b:3*a+b;if(s.has(k))repeat=true;s.add(k)}return {repeat,distinct:s.size}}
function first(w,mode){for(let n=3;n<=8;n++){if(mode==="fixed"?n===4:n===8||pair(w.slice(0,n),mode).repeat)return n}}
function bin(k){return k<=2?0:k<=4?1:2}
let out=[],checks=0;
for(let alphabet of [[-1,1],[-1,0,1]]){let total=alphabet.length**8,stats=Object.fromEntries(["directed","undirected","vertex","fixed"].map(m=>[m,{hist:Array(9).fill(0),cap_no_repeat:0,states:new Set(),collapsed:new Set(),groups:new Map(),ambiguity_witness:null}])),directed_longer_und=0,directed_longer_vertex=0,und_vertex_incomparability=[0,0],witnesses={};
for(let u=0;u<total;u++){let w=[],k=u;for(let i=0;i<8;i++){w.push(alphabet[k%alphabet.length]);k=Math.floor(k/alphabet.length)}
let ns={};for(let m of Object.keys(stats)){let n=first(w,m),v=w.slice(0,n),q=pair(v,"directed"),s=Math.sign(sum(v)),b=bin(q.distinct),row=stats[m];ns[m]=n;row.hist[n]++;row.cap_no_repeat+=+(n===8&&!pair(v,m).repeat);row.states.add([n,s,b].join(","));row.collapsed.add([n,s].join(","));let key=[n,s].join(","),z=row.groups.get(key)??{bins:new Set(),example:v};if(z.bins.size&&!z.bins.has(b)&&!row.ambiguity_witness)row.ambiguity_witness=[z.example,v];z.bins.add(b);row.groups.set(key,z);
if(m==="directed"){A(q.distinct===n-(pair(v,m).repeat?2:1),"directed identity");checks++;if(alphabet.length===2){A(n<=6&&q.distinct===n-2,"binary bound");checks++}}
}
A(ns.directed>=ns.undirected&&ns.directed>=ns.vertex,"first closure inclusion");checks+=2;
directed_longer_und+=+(ns.directed>ns.undirected);directed_longer_vertex+=+(ns.directed>ns.vertex);
if(ns.undirected>ns.vertex){und_vertex_incomparability[0]++;witnesses.und_later??=w.slice(0,Math.max(ns.undirected,ns.vertex))}
if(ns.undirected<ns.vertex){und_vertex_incomparability[1]++;witnesses.vertex_later??=w.slice(0,Math.max(ns.undirected,ns.vertex))}
}
out.push({alphabet,total,stats:Object.fromEntries(Object.entries(stats).map(([m,r])=>[m,{hist:r.hist,cap_no_repeat:r.cap_no_repeat,token_states:r.states.size,collapsed_states:r.collapsed.size,ambiguous_groups:[...r.groups.values()].filter(z=>z.bins.size>1).length,witness:r.ambiguity_witness}])),directed_longer_und,directed_longer_vertex,und_vertex_incomparability,witnesses})
}
return {checks,out}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
