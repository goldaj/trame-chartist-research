// GRAM: loss of shared mandatory bars without a change in optimal scores.
const U=2520;
const memo=new Map();
function states(w){
 if(memo.has(w))return memo.get(w);
 const p=[0];for(let x of w)p.push(p.at(-1)+Number(x)-1);
 const r=[[-1,-1,0,0,0,0],[-1,-1,0,0,0,0]];
 function take(z,idx,gain,mask){
    if(gain>z[idx]){z[idx]=gain;z[idx+2]=mask;z[idx+4]=1}
    else if(gain===z[idx]){z[idx+2]&=mask;z[idx+4]++}
 }
 for(let a=0;a<w.length;a++)for(let b=a+2;b<=w.length;b++){
    let d=p[b]-p[a], mask=(1<<b)-(1<<a);
    if(!d)continue;
    const z=r[d>0?0:1],g=Math.abs(d);
    take(z,0,g,mask);take(z,1,g*U/(b-a),mask);
 }
 memo.set(w,r);return r
}
function event(w){
 const a=states(w.slice(0,-1)),b=states(w),found=[];
 for(let d=0;d<2;d++){
    const [x,y,m,k]=a[d],[v,u,g,h,c,e]=b[d];
    if(x>0&&x===v&&y===u&&(m&k)&&g&&h&&!(g&h)){
       if((g&m)!==g||(h&k)!==h||c+e<=a[d][4]+a[d][5])throw Error('not a tie expansion');
       found.push(d);
    }
 }
 return found.length===1 ? (found[0]===0?1:-1):0
}
function cut(w){
 for(let n=5;n<=Math.min(w.length,9);n++){
   let d=event(w.slice(0,n));if(d)return [n,d]
 }
 return [0,0]
}
function audit(){
 const bins={},signs={};let closure=null,causal=0,reflection=0;
 for(let i=0;i<3**9;i++){
    const w=i.toString(3).padStart(9,'0'), [n,d]=cut(w);
    bins[n]=(bins[n]??0)+1;
    const f=[...w].map(x=>2-Number(x)).join(''), [k,e]=cut(f);
    if(k!==n||e!==-d)reflection++;
    if(!n)continue;
    signs[d]=(signs[d]??0)+1;
    const z=w.slice(0,n);
    if(!closure)closure={w:z,symbol:d,before:states(z.slice(0,-1))[d>0?0:1],after:states(z)[d>0?0:1]};
    for(let ext of ['0000','1111','2222'])if(String(cut(z+ext))!==String([n,d]))causal++;
 }
 if(!closure||reflection||causal)throw Error('no valid tie-only witness');
 return {fixtures:3**9,bins,signs,closure,reflection,causal}
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));
