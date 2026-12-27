function run(){let symbols=[[-1,-1],[-1,1],[1,-1],[1,1]];function A(x){if(!x)throw Error("fixture")}function state(w){let p=0,q=0,a=0;for(let i=0;i<w.length;i++){let [u,v]=symbols[w[i]];for(let j=0;j<i;j++){let [x,y]=symbols[w[j]];a+=x*v-y*u}p+=u;q+=v}return [p,q,a]}let app=0,insert=0,ex=null,out=[];
for(let n=0;n<=8;n++){let sig=new Set(),sign=new Set(),last=new Set(),seen=new Map();for(let i=0;i<4**n;i++){let w=Array.from({length:n},(_,k)=>(i>>(2*(n-k-1)))&3),s=state(w),z=s.join(","),u=n?symbols[w.at(-1)][0]:0;sig.add(z);sign.add([s[0],s[1],Math.sign(s[2])].join(","));last.add([z,u].join(","));
if(!ex&&seen.has(z)&&seen.get(z).u!==u)ex={n,a:seen.get(z).w.map(i=>symbols[i]),b:w.map(i=>symbols[i]),state:s};else if(!seen.has(z))seen.set(z,{u,w});
if(n<=7)for(let k=0;k<4;k++){let [a,b]=symbols[k],next=state([...w,k]);A(next[0]===s[0]+a&&next[1]===s[1]+b&&next[2]===s[2]+s[0]*b-s[1]*a);app++}
if(n<=6)for(let pos=0;pos<=n;pos++)for(let k=0;k<4;k++){let next=state([...w.slice(0,pos),k,3-k,...w.slice(pos)]);A(next.join(",")===z);insert++}}
out.push({n,words:4**n,signature:sig.size,signArea:sign.size,signatureLast:last.size})}
return {fixtures:"PASS",app,insert,example:ex,out}}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));