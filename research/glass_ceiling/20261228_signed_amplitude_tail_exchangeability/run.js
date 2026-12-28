function run(){
const A=(x,m)=>{if(!x)throw Error(m)};const fact=n=>{let p=1;for(let i=2;i<=n;i++)p*=i;return p};const comb=(n,k)=>fact(n)/(fact(k)*fact(n-k));const multi=(n,a,b)=>comb(n,a)*comb(n-a,b);const sg=x=>Math.sign(x);
function calculate(n,k){
 let states=new Map(),hists=new Map(),checks=0;
 function compositions(m){let o=[];for(let neg=0;neg<=m;neg++)for(let zero=0;zero<=m-neg;zero++){let pos=m-neg-zero;o.push({neg,zero,pos,sum:pos-neg,count:multi(m,neg,zero)})}return o}
 let h=compositions(k),m=compositions(n-2*k);
 for(let H of h)for(let L of h)for(let M of m){let S=H.sum+L.sum+M.sum,b=sg(S),tail=sg(H.sum-L.sum),rest=sg(n*H.sum-k*S),hist=[H.neg+L.neg+M.neg,H.zero+L.zero+M.zero,H.pos+L.pos+M.pos].join(","),key=[b,tail,rest].join(","),w=H.count*L.count*M.count;
 states.set(key,(states.get(key)||0)+w);
 let row=hists.get(hist)||{n:0,v:new Map(),tail:[0,0,0],rest:[0,0,0]};row.n+=w;row.v.set(key,(row.v.get(key)||0)+w);row.tail[tail+1]+=w;row.rest[rest+1]+=w;hists.set(hist,row);checks++
 }
 let total=0,ambiguous=0,asymmRest=0,tailPos=0,tailZero=0,tailNeg=0,restImbalances=[];for(let [hist,row]of hists){let [neg,zero,pos]=hist.split(",").map(Number);A(row.n===multi(n,neg,zero),"multinomial");A(row.tail[0]===row.tail[2],"tail exchange");total+=row.n;tailNeg+=row.tail[0];tailZero+=row.tail[1];tailPos+=row.tail[2];if(row.v.size>1)ambiguous++;if(row.rest[0]!==row.rest[2]){asymmRest++;restImbalances.push({hist,tail:row.tail,rest:row.rest,mass:row.n,imbalance:(row.rest[2]-row.rest[0])/row.n})}}
 A(total===3**n,"total");
 let best=restImbalances.sort((a,b)=>Math.abs(b.imbalance)-Math.abs(a.imbalance)||a.hist.localeCompare(b.hist))[0];
 return {n,k,total,checks,histograms:hists.size,ambiguous,asymmRest,tail:[tailNeg,tailZero,tailPos],rest_max:best,states:Object.fromEntries([...states].sort())}
}
let small=calculate(8,2),large=calculate(16,4),brute={};for(let i=0;i<3**8;i++){let s=[],q=i;for(let j=0;j<8;j++){s.push(q%3-1);q=Math.floor(q/3)}let H=s[0]+s[1],L=s[6]+s[7],S=s.reduce((a,b)=>a+b,0),key=[sg(S),sg(H-L),sg(8*H-2*S)].join(",");brute[key]=(brute[key]||0)+1}
A(Object.keys(brute).length===Object.keys(small.states).length&&Object.keys(brute).every(k=>brute[k]===small.states[k]),"brute parity");
return {small,large,brute_checks:3**8}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
