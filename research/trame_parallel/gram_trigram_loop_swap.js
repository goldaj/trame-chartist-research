// GRAM: counterfactual chronology with invariant trigram multiset.
const moment=w=>[...w].reduce((s,x,i)=>s+(2*i-w.length+1)*(Number(x)-1),0);
const bagn=(w,n)=>Array.from({length:w.length-n+1},(_,i)=>w.slice(i,i+n)).sort().join('/');
function assess(w){
    if(w[0]!=='1')return [0,0,''];
    const a=w.split('1');if(a.length<5)return [0,0,''];
    const [u,v,z]=a.slice(1,4),p='1'+[u,v,z].join('1')+'1';
    if(!u||!v||!z||u===z||u[0]!==z[0]||u.at(-1)!==z.at(-1))return [0,0,''];
    const q='1'+[z,v,u].join('1')+'1',m=moment(p),k=moment(q);
    if(p.length!==q.length||[1,2,3].some(n=>bagn(p,n)!==bagn(q,n)))throw Error('bag mismatch');
    return [p.length,m*k<0?Math.sign(m):0,q]
}
function audit(){
    const bins={},signs={};let total=0,closures=0,synthetic=0,fixture=null,causal=0;
    for(let i=0;i<3**11;i++){
        const w=i.toString(3).padStart(11,'0');
        const [n,d,q]=assess(w);if(!n)continue;
        total++;
        if(!d)continue;
        closures++;bins[n]=(bins[n]??0)+1;signs[d]=(signs[d]??0)+1;
        const p=w.slice(0,n),v=assess(q);
        if(v[0]!==n||v[1]!==-d||v[2]!==p)throw Error('involution');
        if(!fixture)fixture={p,q,m:moment(p),k:moment(q)};
        for(let z of ['0000','1111','2222'])if(String(assess(p+z))!==String([n,d,q]))causal++;
        if(p===w)synthetic++;
    }
    if(!fixture||causal)throw Error('failed synthetic preconditions');
    return {fixtures:3**11,eligible:total,closures,bins,signs,endsAtLength11:synthetic,fixture,causal};
}
if(typeof require!=='undefined'&&typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));
