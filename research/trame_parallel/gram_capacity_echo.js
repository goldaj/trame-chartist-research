function detect(w){let slow=[0,0],fast=[0,0],starts=[0,0],old=[null,null],same=0,any=0,disjoint=0;
for(let j=1;j<=w.length;j++){for(let o=0;o<2;o++){const bit=+w[j-1]===o,pre=slow[o]-fast[o];slow[o]=Math.max(0,Math.min(2,slow[o]+(bit?1:-1)));fast[o]=Math.max(0,Math.min(1,fast[o]+(bit?1:-1)));let q=slow[o]-fast[o];
if(q<0||q>1)throw Error("capacity gap");if(q&&!pre)starts[o]=j;if(!q&&pre)old[o]=[starts[o],j];}
const [a,b]=old;if(a&&b&&Math.max(a[1],b[1])===j){if(!any)any=j;if(a[1]<b[0]||b[1]<a[0]){if(!disjoint)disjoint=j;if(!same&&a[1]-a[0]===b[1]-b[0])same=j;}}}
return [same,disjoint,any];}
function audit(){let n=0,s=0,d=0,a=0,witness=null;const m=new Map();for(let l=4;l<=14;l++)for(let i=0;i<2**l;i++){const w=i.toString(2).padStart(l,"0"),f=detect(w);n++;s+=Boolean(f[0]);d+=Boolean(f[1]);a+=Boolean(f[2]);if(String(f)!==String(detect(w.replace(/[01]/g,q=>q==="0"?"1":"0"))))throw Error("phase");for(let j=4;j<=l;j++)if(String(detect(w.slice(0,j)))!==String(f.map(k=>k<=j?k:0)))throw Error("prefix");
const key=[l,w[0],w.at(-1),w.split("1").length-1,f[1],f[2]].join(":");let p=m.get(key);if(!witness&&p&&p.f[0]!==f[0])witness={A:p,B:{w,f},key};if(!p)m.set(key,{w,f});}return {n,s,d,a,witness};}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
