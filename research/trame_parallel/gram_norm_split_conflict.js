// GRAM: absolute and square reconstruction losses locate different cuts.
const UNIT=27720;
function minima(w){
 const n=w.length, A=[],B=[];
 const err=z=>{let ss=0,s=0;for(let x of z){s+=x;ss+=x*x}const m=[...z].sort((a,b)=>a-b)[(z.length-1)>>1];return [z.reduce((v,x)=>v+Math.abs(x-m),0),(z.length*ss-s*s)*(UNIT/z.length)]};
 for(let j=2;j<=n-2;j++){
    const [a,b]=err(w.slice(0,j)),[c,d]=err(w.slice(j));
    A.push(a+c);B.push(b+d);
 }
 const arg=v=>v.flatMap((x,i)=>x===Math.min(...v)?[i+2]:[]);
 return [arg(A),arg(B),Math.min(...A),Math.min(...B)];
}
function side(A,B){return A.at(-1)<B[0]?-1:(B.at(-1)<A[0]?1:0)}
function cut(w){
 for(let n=6;n<=Math.min(w.length,10);n++){
   let [A,B,a,b]=minima(w.slice(0,n)),d=side(A,B);
   if(d)return [n,d,A,B,a,b];
 }
 return [0,0,[],[],0,0]
}
function audit(){
 let bins={},signs={},seen={},causal=0,mirror=0,fixture=null;
 for(let i=0;i<3**10;i++){
    const w=i.toString(3).padStart(10,'0').split('').map(Number);
    const [n,d,A,B,a,b]=cut(w);
    bins[n]=(bins[n]??0)+1;
    if(!n)continue;
    signs[d]=(signs[d]??0)+1;
    const z=w.slice(0,n),r=[...z].reverse(),[c,e,f,g]=minima(r);
    if(side(c,e)!==-d||a!==f||b!==g)mirror++;
    const key=[n,z[0],z.at(-1),[...z].sort().join(''),a,b].join(':');
    if(!fixture&&seen[key]?.d===-d)fixture=[seen[key],{w:z.join(''),d,A,B,a,b}];
    seen[key]={w:z.join(''),d,A,B,a,b};
    for(let k of [0,1,2])if(JSON.stringify(cut(z.concat([k,k])))!==JSON.stringify([n,d,A,B,a,b]))causal++;
 }
 if(!fixture||causal||mirror)throw Error('failed synthetic preconditions');
 return {fixtures:3**10,bins,signs,fixture,causal,mirror};
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));
