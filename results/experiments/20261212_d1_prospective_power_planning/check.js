const a=1.6448536269514722,b=.8416212335729143,p0=.60;
const required=p=>(p>p0?((a*Math.sqrt(p0*(1-p0))+b*Math.sqrt(p*(1-p)))/(p-p0))**2:Infinity);
const scenarios=[.6058333333333333,.62,.64,.65,.67,.70];
const row=scenarios.map(p=>({p,iid:Math.ceil(required(p)),stress:Math.ceil(required(p)*1.6/.9)}));
if(row.some((r,i)=>i>0&&r.iid>=row[i-1].iid)||required(p0)!==Infinity)throw Error('check');
console.log(JSON.stringify(row));
