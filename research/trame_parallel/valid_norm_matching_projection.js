// VALID: express both two-by-two assignment differences using projected interval overlap.
const pt=i=>[i>>2,i&3];
const match=(w,f)=>f(w[0],w[2])+f(w[1],w[3])-f(w[0],w[3])-f(w[1],w[2]);
const dist=(a,b)=>a.map((x,i)=>Math.abs(x-b[i]));
const L1=(a,b)=>dist(a,b).reduce((x,y)=>x+y,0);
const Linf=(a,b)=>Math.max(...dist(a,b));
function overlap([a,b,c,d]){
 const width=Math.max(0,Math.min(Math.max(a,b),Math.max(c,d))-Math.max(Math.min(a,b),Math.min(c,d)));
 return -Math.sign((b-a)*(d-c))*width
}
function audit(){
 let n=0,same=0,distinct=0,allMoving=0,axis1=0,axisBoth=0,rot1=0,rotBoth=0,bins={},example=null;
 for(let i=0;i<16**4;i++){
    const w=Array.from([12,8,4,0],k=>pt((i>>k)&15));
    const a=overlap(w.map(p=>p[0])),b=overlap(w.map(p=>p[1]));
    const c=overlap(w.map(p=>p[0]+p[1])),d=overlap(w.map(p=>p[0]-p[1]));
    const x=match(w,L1),y=match(w,Linf);
    if(x!==2*(a+b)||y!==c+d)throw Error('identity failed');
    if(x*y>=0)continue;
    n++;
    const key=[Math.abs(x),Math.abs(y)].join(',');
    bins[key]=(bins[key]??0)+1;
    if(new Set(w.map(p=>p.join(','))).size===4)distinct++;else same++;
    if([0,1].every(k=>w[0][k]!==w[1][k]&&w[2][k]!==w[3][k])){allMoving++;if(!example)example={w,x,y,a,b,c,d}}
    if(a&&b)axisBoth++;else axis1++;
    if(c&&d)rotBoth++;else rot1++;
 }
 if(n!==320)throw Error('opposition count differs');
 return {fixtures:16**4,opposite:n,same,distinct,allMoving,axis1,axisBoth,rot1,rotBoth,bins,example}
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));
