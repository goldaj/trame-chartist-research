function brute(w,r,j){return Math.max(...w.slice(0,j))-Math.min(...w.slice(0,j))<=r&&Math.max(...w.slice(j))-Math.min(...w.slice(j))<=r;}
function interval(w,r){let l=3,h=w.length-3;for(let a=0;a<4;a++)for(let b=a+r+1;b<4;b++){
let fa=w.indexOf(String(a)),fb=w.indexOf(String(b));if(fa<0||fb<0)continue;
let la=w.lastIndexOf(String(a)),lb=w.lastIndexOf(String(b));
if(la<fb)l=Math.max(l,la+1),h=Math.min(h,fb);
else if(lb<fa)l=Math.max(l,lb+1),h=Math.min(h,fa);
else return [1,0];}
return [l,h];}
function audit(){let n=0,rads=[0,0,0,0],multi=0,ex=null;for(let L=6;L<=8;L++)for(let i=0;i<4**L;i++){
let w=i.toString(4).padStart(L,"0"),min=-1;
for(let r=0;r<=3;r++){let [l,h]=interval(w,r);for(let j=3;j<=L-3;j++)if(brute(w,r,j)!==(l<=j&&j<=h))throw Error(w);if(min<0&&l<=h){min=r;if(h>l)multi++;if(r===2&&!ex)ex={w,l,h};}}
n++;rads[min]++;}return {n,rads,multi,ex};}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
