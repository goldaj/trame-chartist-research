function run(){
const A=(x,m)=>{if(!x)throw Error(m)},opp=[1,0,3,2],ref=[1,0,2,3,4],delta=[[1,1],[-1,-1],[1,-1],[-1,1],[0,0]];
function first(a,mode){let s=a[0],u=0,d=0;for(let i=0;i<a.length;i++){let x=a[i];u+=+(x===0);d+=+(x===1);let k=i+1;if(mode==="FIXED"?k===4:k===8||(k>=2&&(s===4?x!==4:x===opp[s])))return[s,x,Math.sign(u-d),Math.min(2,u),Math.min(2,d),k]}return null}
function empty(){return {type:new Set,joint:new Set,count:new Set,typeLen:new Set,jointLen:new Set,countLen:new Set,length:Array(9).fill(0)}}
function add(r,q){let [s,e,n,u,d,k]=q;for(let [name,v] of [["type",[s,e]],["joint",[s,e,n]],["count",[u,d,n]]]){r[name].add(v.join(","));r[name+"Len"].add([...v,k].join(","))}r.length[k]++}
let R=[empty(),empty()],D=[empty(),empty()],checks=0,realized=0;
for(let w=0;w<5**8;w++){let a=[],q=w;for(let i=0;i<8;i++){a.push(q%5);q=Math.floor(q/5)}let h=18,l=0;
for(let s of a){let [dh,dl]=delta[s],h0=h,l0=l;h+=dh;l+=dl;A(h>l,"valid interval");let x=Math.sign(h-h0),y=Math.sign(l-l0);let z=x===0||y===0?4:x>0?(y>0?0:2):(y>0?3:1);A(z===s,"realization");checks++}realized++;
for(let j of [0,1]){let mode=j?"FIXED":"DYN",v=first(a,mode);A(v!==null,"bounded");let [s,e,n,u,d,k]=v;add(R[j],v);let z=first(a.map(x=>ref[x]),mode);A(String(z)===String([ref[s],ref[e],-n,d,u,k]),"reflection");A(String(first(a.slice(0,k),mode))===String(v),"prefix");if(!j){if(k<8)A(s===4?e!==4:e===opp[s],"closure");if(s===0)A(n>=0,"U net");if(s===1)A(n<=0,"D net")}checks+=2}}
for(let k=2;k<=8;k++)for(let w=0;w<5**k;w++){let a=[],x=w;for(let i=0;i<k;i++){a.push(x%5);x=Math.floor(x/5)}for(let j of [0,1]){let q=first(a,j?"FIXED":"DYN");if(q&&q[5]===k)add(D[j],q)}}
let results=R.map((r,j)=>{let d=D[j],nom={type:25,joint:75,count:27,typeLen:25*(j?1:7),jointLen:75*(j?1:7),countLen:27*(j?1:7)},a={mode:j?"FIXED":"DYN",lengthCountsUniform8:r.length,closedWordsByLength:d.length};
for(let key of Object.keys(nom)){A(r[key].size===d[key].size&&[...r[key]].every(x=>d[key].has(x)),"direct enumeration");a[key]={legal:r[key].size,nominal:nom[key],impossible:nom[key]-r[key].size}}
return a});
return {realized,checks,results}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
