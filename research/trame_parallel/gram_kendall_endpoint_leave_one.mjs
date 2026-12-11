const sign=Math.sign;
function K(x){let s=0;for(let i=0;i<x.length;i++)for(let j=i+1;j<x.length;j++)s+=sign(x[j]-x[i]);return s;}
function test(x){let d=sign(x.at(-1)-x[0]);if(!d)return null;let k=K(x);if(sign(k)!==-d)return null;
let ks=x.map((_,i)=>K(x.filter((_,j)=>i!==j)));
return {k,d,ks,strong:ks.every(w=>sign(w)===-d)};}
function audit(){let hist={},example={},weakOnly=0,weak=0,strong=0,gap={},errors=0;
for(let z=0;z<2187;z++){let x=z.toString(3).padStart(7,'0').split('').map(Number);let p=null,q=null;
for(let n=4;n<=7;n++){let t=test(x.slice(0,n));if(t&&!p)p=n;if(t?.strong&&!q)q=n;}
let y=x.map(i=>2-i),r=null;for(let n=4;n<=7;n++)if(test(y.slice(0,n))?.strong){r=n;break;}
if(r!==q)errors++;if(p){weak++;if(!q)weakOnly++;}
if(q){strong++;hist[q]=(hist[q]||0)+1;gap[q-p]=(gap[q-p]||0)+1;example[q]??=x.slice(0,q).join('');}}
return {words:2187,strong,weak,weakOnly,hist,gap,example,errors};}

console.log(JSON.stringify(audit(), null, 2));
