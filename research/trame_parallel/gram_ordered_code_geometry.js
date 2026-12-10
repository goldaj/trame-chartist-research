function exact(h){const trees=[[1,2,3,3],[1,3,3,2],[2,2,2,2],[2,3,3,1],[3,3,2,1]];const q=h.slice().sort((a,b)=>b-a);return Math.min(...trees.map(t=>t.reduce((s,x,i)=>s+x*h[i],0)))-Math.min(2*(q[0]+q[1]+q[2]+q[3]),q[0]+2*q[1]+3*(q[2]+q[3]));}
function status(h){const [a,b,c,d]=h,n=a+b+c+d,raw=h.slice().sort((a,b)=>b-a),f=2*raw[0]+raw[1],dp=Math.max(2*a+b,2*a+d,2*d+a,2*d+c);return f>n&&f>dp;}
function audit(){let n=0,penalty=0,edge=0,tied=0,inner=0,eg=null,win=null;for(let a=1;a<=30;a++)for(let b=1;b<=30;b++)for(let c=1;c<=30;c++)for(let d=1;d<=30;d++){const h=[a,b,c,d];n++;const p=exact(h),s=status(h);if((p>0)!==s)throw Error(h);
if(!s)continue;penalty++;const max=Math.max(...h),z=h.filter(v=>v===max).length,inside=Math.max(b,c),outside=Math.max(a,d);if(z>1)tied++;
else if(outside>inside){edge++;if(!eg&&2*max<=a+b+c+d)eg={h,p};}else{inner++;if(!win&&2*max<=a+b+c+d)win={h,p};}}
return {n,penalty,edge,tied,inner,eg,win};}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
