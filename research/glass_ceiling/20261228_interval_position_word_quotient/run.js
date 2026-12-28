function run(){
const A=(q,m)=>{if(!q)throw Error(m)};
function C(n,k){if(k<0||k>n||n<0)return 0;let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return Math.round(r)}
function state(w){let a=w.filter(x=>x===2).length,b=w.filter(x=>x===0).length,s=w.slice().reverse().find(x=>x!==1)??1,r=0;for(let i=w.length-1;i>=0&&w[i]===w.at(-1);i--)r++;return [a,b,s,r]}
function formula(n,a,b,s){let i=n-a-b;if(i<0)return 0;if(a+b===0)return +(s===1);if(s===1)return 0;return C(n,i)*(s===2?C(a+b-1,a-1):C(a+b-1,a))}
let checks=0,words=0,ranks=0,summaries=[];
for(let n=1;n<=10;n++){
let count=new Map(),runq=new Set(),jointRank=new Set(),jointRankRun=new Set();
for(let u=0;u<3**n;u++){
 let v=u,w=[];for(let i=0;i<n;i++){w.push(v%3);v=Math.floor(v/3)}
 let [a,b,s,r]=state(w),i=n-a-b,key=[a,b,s].join(",");count.set(key,(count.get(key)||0)+1);runq.add([a,b,s,r].join(","));words++;
 // For fixed symbol sequence at reference close 2, construct every feasible rank.
 // Below: [3,4], close=3; above: [0.5,1], close=1; interior: [1,3], close either 1 or 3.
 for(let k=a;k<=a+i;k++){
   let left=k-a,rc=0;for(let x of w){let old=x===0?3:x===2?1:left>0?(left--,1):3;let lo=x===0?3:x===2?.5:1,hi=x===0?4:x===2?1:3;A(lo<=old&&old<=hi,"old close in envelope");A((2>hi?2:2<lo?0:1)===x,"symbol construction");rc+=old<2}
   A(rc===k,"rank feasible");jointRank.add([a,b,s,k].join(","));jointRankRun.add([a,b,s,r,k].join(","));ranks++;
 }
 // Reflection permutes counts and side, leaves suffix length unchanged.
 let q=state(w.map(x=>2-x));A(String(q)===String([b,a,2-s,r]),"reflection");
}
let mass=0,q=0,rankStates=0;
for(let a=0;a<=n;a++)for(let b=0;b<=n;b++)for(let s=0;s<3;s++){
 let f=formula(n,a,b,s);A(f===(count.get([a,b,s].join(","))||0),"multiplicity");mass+=f;q+=f>0;checks++;
 if(f>0){for(let k=0;k<=n;k++){let ok=k>=a&&k<=n-b;A(jointRank.has([a,b,s,k].join(","))===ok,"rank support");rankStates+=ok;checks++}}
}
A(mass===3**n&&q===1+n*(n+1)&&rankStates===jointRank.size,"closure");
summaries.push({n,words:3**n,nominal_counts_side:3*(n+1)**2,legal_counts_side:q,legal_counts_side_run:runq.size,legal_rank_joint:jointRank.size,legal_rank_run_joint:jointRankRun.size,rank_nominal:(n+1)*3*(n+1)**2,impossible_nominal_fraction:1-q/(3*(n+1)**2),max_multiplicity:Math.max(...count.values())});
}
return {checks,words,ranks,summaries};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
