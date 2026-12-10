function detect(w,latch){let slow=[0,0],fast=[0,0],z=[0,0],prev=[false,false],starts=[0,0],old=[null,null],same=0,any=0,disjoint=0,trace=[];
for(let j=1;j<=w.length;j++){for(let o=0;o<2;o++){const bit=+w[j-1]===o,pre=z[o];if(latch){if(bit&&prev[o])z[o]=1;if(!bit&&!prev[o])z[o]=0;prev[o]=bit;}else{slow[o]=Math.max(0,Math.min(2,slow[o]+(bit?1:-1)));fast[o]=Math.max(0,Math.min(1,fast[o]+(bit?1:-1)));z[o]=slow[o]-fast[o];}
if(z[o]&&!pre)starts[o]=j;if(!z[o]&&pre)old[o]=[starts[o],j];}
trace.push(z[0]+2*z[1]);const [a,b]=old;if(a&&b&&Math.max(a[1],b[1])===j){if(!any)any=j;if(a[1]<b[0]||b[1]<a[0]){if(!disjoint)disjoint=j;if(!same&&a[1]-a[0]===b[1]-b[0])same=j;}}}
return [same,disjoint,any,trace.join("")];}
function audit(){let n=0,s=0,min=Infinity,example=null,critical=0;for(let l=1;l<=11;l++)for(let i=0;i<3**l;i++){const w=i.toString(3).padStart(l,"0"),a=detect(w,false),b=detect(w,true);n++;if(String(a)!==String(b))throw Error(w);if(!a[0])continue;s++;const z=w.slice(0,a[0]).split("2").length-1;if(z<min){min=z;example={w,a};}
if(a[0]>0&&w[a[0]-1]==="2")critical++;}
return {n,s,min,critical,example};}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
