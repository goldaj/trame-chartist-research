function run(){
const A=(q,m)=>{if(!q)throw Error(m)};
const vals=[1,2,4],types=vals.flatMap(a=>vals.map(b=>[a,b]));
function twiceMedian(xs){let a=xs.slice().sort((x,y)=>x-y);return a[3]+a[4]}
const groups=new Map(),cell=new Map();let hist=0,comparisons=0,checks=0,witness=null;
function visit(counts,left){if(counts.length<types.length-1){for(let k=0;k<=left;k++)visit([...counts,k],left-k);return}
let n=[...counts,left],r=[],v=[],q=[],mr=[0,0,0],mv=[0,0,0],pairs=[];
for(let i=0;i<9;i++){let [a,b]=types[i];for(let j=0;j<n[i];j++){r.push(a);v.push(b);q.push(4*a/b);pairs.push([a,b])}mr[Math.floor(i/3)]+=n[i];mv[i%3]+=n[i]}
A(r.length===8&&v.length===8,"size");hist++;let a=twiceMedian(r),b=twiceMedian(v),d=twiceMedian(q);
for(let [x,y] of types){let R=+(2*x>a),V=+(2*y>b),Q=+(8*x/y>d);let k=[R,V,Q].join(",");cell.set(k,(cell.get(k)||0)+1);
let gk=[...mr,...mv,x,y].join(","),g=groups.get(gk)||{mask:0,R,V,min:d,max:d,n:0,example:null};A(g.R===R&&g.V===V,"fixed marginals");
g.mask|=1<<Q;g.min=Math.min(g.min,d);g.max=Math.max(g.max,d);g.n++;if(g.example===null)g.example={pairs,Q,median_scaled:d};
if(g.mask===3&&witness===null)witness={first:g.example,second:{pairs,Q,median_scaled:d},current:[x,y],R,V};groups.set(gk,g);comparisons++;
// A consistent positive common rescaling of each channel preserves all three labels.
A(R===+(2*2*x>2*a)&&V===+(2*4*y>4*b)&&Q===+(2*8*x/y>d*2),"scale");checks++;
}}
visit([],8);
let ambig=[0,0,0,0],num=[0,0,0,0],all=0;
for(let g of groups.values()){let k=2*g.R+g.V;num[k]++;ambig[k]+=g.mask===3;all+=g.n}
A(all===comparisons&&hist===12870&&comparisons===hist*9,"coverage");
return {hist,comparisons,checks,groups:groups.size,ambiguous:ambig.reduce((a,b)=>a+b),groups_by_RV:num,ambiguous_by_RV:ambig,cells:Object.fromEntries(cell),witness}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
