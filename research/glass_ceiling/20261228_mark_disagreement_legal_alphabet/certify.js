function run(){
const A=(x,m)=>{if(!x)throw Error(m)};
const mark=(a,b,c,d)=>{let s=+(c>a);return [s,4* +(s!== +(c>b))+2* +(s!== +(d>a))+ +(s!== +(d>b))]};
let scalar=[new Set(),new Set()],candle=[new Set(),new Set()],n=0,k=0,witness=[{},{}];
for(let a=0;a<6;a++)for(let b=0;b<6;b++)for(let c=0;c<6;c++)for(let d=0;d<6;d++){
 let [s,m]=mark(a,b,c,d);A(m!==6,"checkerboard");A(String(mark(3*a+5,3*b+5,3*c+5,3*d+5))===String([s,m]),"affine");scalar[s].add(m);n++;
}
let candles=[];for(let o=1;o<=5;o++)for(let c=1;c<=5;c++)for(let l=1;l<=5;l++)for(let h=1;h<=5;h++)if(l<=Math.min(o,c)&&h>=Math.max(o,c))candles.push({o,c,l,h});
for(let a of candles)for(let b of candles){let [s,m]=mark(2*a.c,a.h+a.l,2*b.c,b.h+b.l);A(m!==6,"OHLC checkerboard");A(String(mark(6*a.c+10,3*(a.h+a.l)+10,6*b.c+10,3*(b.h+b.l)+10))===String([s,m]),"OHLC affine");candle[s].add(m);if(!witness[s][m])witness[s][m]=[a,b];k++}
const legal=[...scalar[0]].sort((a,b)=>a-b);for(let z of [...scalar,...candle])A(String([...z].sort((a,b)=>a-b))===String(legal),"full legal support both signs");
const pop=m=>(m&1)+((m>>1)&1)+((m>>2)&1);function first(w){let b=0,q=0,cover=null,count=null,states=[];for(let i=0;i<w.length;i++){b|=w[i];q+=pop(w[i]);let n=i+1;if(cover===null){states.push([n,b,+(n>=2&&(b===7||n===8))]);if(n>=2&&(b===7||n===8))cover=n}if(count===null&&n>=2&&(q>=3||n===8))count=n}
return {cover,count,states}}
let states=new Set(),closures=new Set(),fixtures=0,earlier=0,examples={};function check(w){let a=first(w);A((a.count??Infinity)<=(a.cover??Infinity),"first count no later");if((a.count??Infinity)<(a.cover??Infinity)){earlier++;if(!examples.firstEarlier)examples.firstEarlier=w.slice()}for(let [n,b,e] of a.states){states.add(n+":"+b+":"+e);if(e)closures.add(n+":"+b)}fixtures++}
for(let t=0;t<legal.length**5;t++){let j=t,w=[];for(let i=0;i<5;i++){w.push(legal[j%legal.length]);j=Math.floor(j/legal.length)}check(w)}
for(let t=0;t<3**8;t++){let j=t,w=[];for(let i=0;i<8;i++){w.push([0,1,7][j%3]);j=Math.floor(j/3)}check(w)}
// Reachable mask words respecting adjacent candle marks, not independent pair fixtures.
const uniq=[...new Map(candles.map(z=>[2*z.c+":"+String(z.h+z.l),z])).values()];let chains=0,consistentWitness=null;
for(let a of uniq){for(let b of uniq){let m1=mark(2*a.c,a.h+a.l,2*b.c,b.h+b.l)[1];for(let c of uniq){let m2=mark(2*b.c,b.h+b.l,2*c.c,c.h+c.l)[1];let w=[m1,m2];let f=first(w);chains++;if(f.count!==null&&f.cover===null&&!consistentWitness)consistentWitness={candles:[a,b,c],masks:w,count:f.count,cover:f.cover}}}}
A(consistentWitness,"consistent witness");
// Abstract dynamic reachability of first-closure states (no reset), and finite valid mark graph.
let prev=new Set([0]),absStates=[];for(let age=1;age<=8;age++){let nn=new Set(),cl=new Set();for(let x of prev)for(let y of legal){let z=x|y;if(age>=2&&(z===7||age===8))cl.add(z);else nn.add(z)}absStates.push({age,open:[...nn].sort(),closed:[...cl].sort()});prev=nn}
let q=uniq.map((_,i)=>[i,0]),chainStates=[];for(let age=1;age<=8;age++){let nn=new Map(),cl=new Set(),op=new Set();for(let [i,m] of q)for(let j=0;j<uniq.length;j++){let a=uniq[i],b=uniq[j],z=m|mark(2*a.c,a.h+a.l,2*b.c,b.h+b.l)[1];if(age>=2&&(z===7||age===8))cl.add(z);else{op.add(z);nn.set(j*8+z,[j,z])}}chainStates.push({age,open:[...op].sort(),closed:[...cl].sort()});q=[...nn.values()]}
return {abstract_reachability:absStates,finite_chain_reachability:chainStates,scalar_tuples:n,ohlc_pairs:k,legal_scalar:scalar.map(z=>[...z].sort()),legal_ohlc:candle.map(z=>[...z].sort()),witness,fixtures,earlier,states:[...states].sort(),closures:[...closures].sort(),examples,unique_candles:uniq.length,adjacent_three_candle_chains:chains,consistentWitness}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
