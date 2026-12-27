function run(){
let A=(s,m)=>{if(!s)throw Error(m)};
const pairs=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)pairs.push([i,j]);
let rows=Array.from({length:8},(_,k)=>[0,(k>>2)&1,(k>>1)&1,k&1]),masks=new Set,degreeComp=new Set,triDeg=new Set,relCount=0,ws=0n,graphWitness={},graphsByDistance={};
const fact=n=>{let r=1n;for(let k=2n;k<=BigInt(n);k++)r*=k;return r};let f8=fact(8);
function fields(mask){let a=Array.from({length:4},()=>new Set());for(let k=0;k<6;k++)if((mask>>k)&1){let [i,j]=pairs[k];a[i].add(j);a[j].add(i)};let f=[];for(let i=0;i<4;i++){let d=a[i].size,seen=new Set([i]),stack=[i];while(stack.length){let k=stack.pop();for(let j of a[k])if(!seen.has(j)){seen.add(j);stack.push(j)}}let tr=0;for(let j of a[i])for(let k of a[i])if(j<k&&a[j].has(k))tr++;let c=seen.size-1;A(d<=c&&c<=3,"degree-component");f.push([d,c,tr])}return f}
function rec(p,left){if(p.length===7){let h=[...p,left];relCount++;let d=pairs.map(([i,j])=>h.reduce((s,n,k)=>s+n*+(rows[k][i]!==rows[k][j]),0));let mask=d.reduce((s,v,k)=>s+((v<=2?1:0)<<k),0);let perm=f8;for(let n of h)perm/=fact(n); // factorial denominators divide product; sequential division exact as partial product divides total
ws+=perm;masks.add(mask);
if(!graphWitness[mask])graphWitness[mask]=h;
for(let [deg,cmp,t] of fields(mask)){degreeComp.add(deg+","+cmp);triDeg.add(deg+","+t)}
return}for(let n=0;n<=left;n++)rec([...p,n],left-n)}
rec([],8);A(relCount===6435,"composition");A(ws===8n**8n,"ordered relative histories");
let allMasks=new Set(Array.from({length:64},(_,i)=>i));let allDC=new Set;for(let m of allMasks)for(let [d,c] of fields(m))allDC.add(d+","+c);
let orderChecks=0,reflectionChecks=0;
function direct(w){let d=pairs.map(([i,j])=>w.filter(a=>a[i]!==a[j]).length);return d.reduce((s,v,k)=>s+((v<=2?1:0)<<k),0)}
for(let [mask,h] of Object.entries(graphWitness)){let w=h.flatMap((n,i)=>Array.from({length:n},()=>rows[i].slice()));A(direct(w)===+mask&&direct(w.slice().reverse())===+mask&&direct([...w.slice(3),...w.slice(0,3)])===+mask,"order");orderChecks+=3;for(let r=0;r<256;r++){let q=w.map((a,i)=>a.map(v=>v^((r>>i)&1)));A(direct(q)===+mask,"reflection");reflectionChecks++}}
return {relative_histograms:relCount,ordered_relative_histories:String(ws),raw_histories:String(16n**8n),possible_graphs:masks.size,impossible_graphs:[...allMasks].filter(k=>!masks.has(k)),degree_component_pairs:[...degreeComp].sort(),all_abstract_degree_component_pairs:[...allDC].sort(),degree_triangle_pairs:[...triDeg].sort(),joint_states_with_last:2*degreeComp.size,nominal_joint_states:32,impossible_nominal_mass:(32-2*degreeComp.size)/32,orderChecks,reflectionChecks}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
