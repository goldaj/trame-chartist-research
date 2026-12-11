const greater=(a,b)=>a[0]*b[1]>b[0]*a[1];
function supported(p,pts){
 let lo=[0,1],hi=[1,1];
 for(let q of pts){let dy=p[1]-q[1],s=p[0]-q[0]-dy;
    if(!s){if(dy>0)return false;continue;}
    if(s>0){const u=[-dy,s];if(greater(hi,u))hi=u;}
    else{const l=[dy,-s];if(greater(l,lo))lo=l;}
 }
 return !greater(lo,hi)&&hi[0]>0&&lo[0]<lo[1];
}
function inspect(a,b){
 let x=a.reduce((s,x)=>s+x,0),y=b.reduce((s,x)=>s+x,0),u=0,v=0,p=[];
 for(let i=0;i<a.length-1;i++){u+=a[i];v+=b[i];p.push([Math.abs(x-2*u),Math.abs(y-2*v)]);}
 const bad=p.map((q,i)=>({q,i})).filter(({q})=>!p.some(r=>r[0]<=q[0]&&r[1]<=q[1]&&(r[0]<q[0]||r[1]<q[1]))&&!supported(q,p));
 return {p,bad};
}
function gcd(a,b){return b?gcd(b,a%b):a;}
function gap(q,ps){let a=0,b=1;for(let p of ps)for(let r of ps)if(p[0]<q[0]&&q[0]<r[0]){let y=(q[1]-p[1])*(r[0]-p[0])-(r[1]-p[1])*(q[0]-p[0]),x=r[0]-p[0];if(y*b>a*x){a=y;b=x;}}let g=gcd(a,b);return [a/g,b/g];}
function audit(){
 const M=256,words=Array.from({length:M},(_,i)=>i.toString(4).padStart(4,'0').split('').map(x=>Number(x)+1));let eligible=0,h={},q={},examples={};
 for(let a of words)for(let b of words){let r=inspect(a,b);if(!r.bad.length)continue;const x=gap(r.bad[0].q,r.p),y=gap(r.bad[0].q.slice().reverse(),r.p.map(p=>p.slice().reverse()));eligible++;h[x.join('/')]=(h[x.join('/')]||0)+1;q[y.join('/')]=(q[y.join('/')]||0)+1;examples[x.join('/')]??={a,b,...r};}
 return {eligible,h,q,examples};
}

console.log(JSON.stringify(audit(),null,2));
