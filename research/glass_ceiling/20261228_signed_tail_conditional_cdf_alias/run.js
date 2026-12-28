function run(){
const A=(x,m)=>{if(!x)throw Error(m)};let fact=n=>{let v=1;for(let i=2;i<=n;i++)v*=i;return v};const multi=(n,a,b)=>fact(n)/(fact(a)*fact(b)*fact(n-a-b));const sum=a=>a.reduce((x,y)=>x+y,0);
function comp(n){let out=[];for(let a=0;a<=n;a++)for(let b=0;b<=n-a;b++)out.push({a,b,s:n-2*a-b,w:multi(n,a,b)});return out}
let tables=new Map,comps4=comp(4),comps8=comp(8),checks=0;
for(let H of comps4)for(let L of comps4)for(let M of comps8){let a=H.a+L.a+M.a,b=H.b+L.b+M.b,k=a+","+b,row=tables.get(k)||{n:0,h:Array(9).fill(0),d:Array(17).fill(0)},w=H.w*L.w*M.w;row.n+=w;row.h[H.s+4]+=w;row.d[H.s-L.s+8]+=w;tables.set(k,row);checks++}
function q(c,i,n){let num=2*sum(c.slice(0,i))+c[i];return Math.min(2,Math.floor(3*num/(2*n)))}
let counts={binary:{hist:0,mass:0,tail_diff:0,rest_diff:0,tail_states:0,rest_states:0,tail_state_diff:0,rest_state_diff:0},ternary_with_zero:{hist:0,mass:0,tail_diff:0,rest_diff:0,tail_states:0,rest_states:0,tail_state_diff:0,rest_state_diff:0}},witness={tail:null,rest:null},tailByZeros=[];
for(let [k,row]of tables){
 let [a,b]=k.split(",").map(Number),S=16-2*a-b,j=b===0?"binary":"ternary_with_zero",o=counts[j],td=0,rd=0;
 A(row.n===multi(16,a,b)&&sum(row.h)===row.n&&sum(row.d)===row.n,"mass");
 o.hist++;o.mass+=row.n;
 for(let i=0;i<row.d.length;i++)if(row.d[i]){let raw=1+Math.sign(i-8),cdf=q(row.d,i,row.n);o.tail_states++;if(raw!==cdf){o.tail_state_diff++;td+=row.d[i];if(!witness.tail)witness.tail={hist:k,D:i-8,raw,cdf,mass:row.d[i],total:row.n}}}
 for(let i=0;i<row.h.length;i++)if(row.h[i]){let raw=1+Math.sign(4*(i-4)-S),cdf=q(row.h,i,row.n);o.rest_states++;if(raw!==cdf){o.rest_state_diff++;rd+=row.h[i];if(!witness.rest)witness.rest={hist:k,H:i-4,raw,cdf,mass:row.h[i],total:row.n}}}
 o.tail_diff+=td;o.rest_diff+=rd;let v=tailByZeros[b]??{mass:0,tail_diff:0,rest_diff:0};v.mass+=row.n;v.tail_diff+=td;v.rest_diff+=rd;tailByZeros[b]=v;
}
A(counts.binary.mass===2**16&&counts.binary.mass+counts.ternary_with_zero.mass===3**16,"total");
return {compositions:checks,histograms:tables.size,counts,witness,tailByZeros}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
