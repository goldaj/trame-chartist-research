const nmax=8, angles=[1,3,5,7];
function hull(mask){let a=angles.filter((_,i)=>(mask>>i)&1);return a.length>0&&a.every((x,j)=>(a[j+1]??(a[0]+8))-x<4);}
function occupied(n,p,q,d){return Math.min(d,p-d,q-d,n-p-q+d)>0;}
let totals={words:0,prefixes:0,words_closed:0,margin_cases:0,margin_cases_possible:0,margin_cases_guaranteed:0}, S=new Map(),fixture={};
for(let i=0;i<4**nmax;i++){
 let k=i,mask=0,p=0,q=0,d=0,w=[],first=0;
 for(let n=1;n<=nmax;n++){
   let x=k%4;k=Math.floor(k/4);w.push(x);mask|=1<<x;p+=+(x===0||x===3);q+=+(x===0||x===1);d+=+(x===0);
   let g=hull(mask),a=occupied(n,p,q,d);if(g!==a)throw Error("table");
   if(g&&!first)first=n;
   if(n>=4){let key=[n,p,q].join(",");if(!S.has(key))S.set(key,new Set());S.get(key).add(d);}
   totals.prefixes++;
 }
 if(p===4&&q===4){if(first&&!fixture.close)fixture.close=w;if(!first&&!fixture.open)fixture.open=w;}
 totals.words++;totals.words_closed+=+!!first;
}
for(let [s,V] of S){
 let [n,p,q]=s.split(",").map(Number),l=Math.max(0,p+q-n),u=Math.min(p,q);
 if(V.size!==u-l+1||[...V].some(d=>d<l||d>u))throw Error("range");
 const best=[...V].some(d=>occupied(n,p,q,d)),worst=[...V].every(d=>occupied(n,p,q,d));
 if(worst||best!==(p>=2&&q>=2&&p<=n-2&&q<=n-2&&Math.max(l,1,p+q-n+1)<=Math.min(u,p-1,q-1)))throw Error("margin");
 totals.margin_cases++;totals.margin_cases_possible+=+best;totals.margin_cases_guaranteed+=+worst;
}
console.log(JSON.stringify({totals,fixture,codes:["NE","NO","SO","SE"]},null,2));
