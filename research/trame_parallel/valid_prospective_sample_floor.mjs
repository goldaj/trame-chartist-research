const Z=1.6448536269514722,Z80=.8416212335729143,p0=.60;
function lower(n,p){
 const q=Z*Z/n;
 return (p+q/2-Z*Math.sqrt(p*(1-p)/n+q/(4*n)))/(1+q);
}
function row(p){
 if(p<=p0)return {assumed:p,floor:null,power80:null};
 const gap=p-p0;
 const n=Math.ceil(Z*Z*p0*(1-p0)/(gap*gap));
 if(!(lower(n,p)>=p0&&lower(n-1,p)<p0))throw Error("Wilson derivation");
 const k=Math.ceil(Math.pow(Z*Math.sqrt(p0*(1-p0))+Z80*Math.sqrt(p*(1-p)),2)/(gap*gap));
 return {assumed:p,floor:n,power80:k,scenarios:[1,2,4].map(d=>({design_factor:d,origins:k*d,h1_calendar_days:k*d/24,d1_days:k*d}))};
}
const rows=[.60,.61,.62,.63,.65].map(row);
if(!rows.slice(2).every((x,i)=>x.floor<rows[i+1].floor&&x.power80<rows[i+1].power80))throw Error("monotone");
console.log(JSON.stringify({scenarios_only:true,unit:"effective origins",rows},null,2));