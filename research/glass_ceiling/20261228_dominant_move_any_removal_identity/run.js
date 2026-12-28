function run(){
const A=(x,m)=>{if(!x)throw Error(m)};let sum=v=>v.reduce((a,b)=>a+b,0),checks=0,witness=null,counts={max:0,any:0,last:0,anyEarlier:0,maxEarlier:0,anyOnly:0,maxOnly:0,anyBeforeMax:0,strictSubsetPrefixes:0,globalWrongSign:0},hist={max:Array(9).fill(0),any:Array(9).fill(0),last:Array(9).fill(0)};
for(let i=0;i<5**8;i++){
 let w=[],k=i;for(let j=0;j<8;j++){w.push(k%5-2);k=Math.floor(k/5)}
 let n=0,pos=0,neg=0,m=0,hit={max:0,any:0,last:0};
 for(let j=0;j<8;j++){
    let x=w[j];n+=x;pos=Math.max(pos,x);neg=Math.min(neg,x);if(Math.abs(x)>Math.abs(m))m=x;
    let a=j>=1&&n*(n-m)<0,b=j>=1&&((n>0&&pos>n)||(n<0&&neg<n)),c=j>=1&&n*(n-x)<0;
    let brute=j>=1&&w.slice(0,j+1).some(v=>n*(n-v)<0);
    A(b===brute,"any identity");A(!a||b,"global subset");A(!c||b,"last subset");
    A(a===(j>=1&&Math.sign(m)===Math.sign(n)&&Math.abs(m)>Math.abs(n)&&n!==0),"max identity");
    if(b&&!a){counts.strictSubsetPrefixes++;if(Math.sign(m)!==Math.sign(n))counts.globalWrongSign++;if(!witness)witness=w.slice(0,j+1)}
    for(let [name,v]of Object.entries({max:a,any:b,last:c}))if(v&&!hit[name])hit[name]=j+1;
    checks++;
 }
 for(let name of ["max","any","last"]){counts[name]+=+(hit[name]>0);hist[name][hit[name]||8]++}
 if(hit.any&&!hit.max)counts.anyOnly++;if(hit.max&&!hit.any)counts.maxOnly++;
 let am=hit.any||8,mm=hit.max||8;counts.anyEarlier+=+(am<mm);counts.maxEarlier+=+(mm<am);
 A(am<=mm,"first closure subset");A((hit.any||8)<=(hit.last||8),"first last");
}
return {words:5**8,checks,counts,hist,witness}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
