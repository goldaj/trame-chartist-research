function calibrate(records,K=8){
 const risk=Array(K+1).fill(0),win=Array(K+1).fill(0);
 for(const [age,closed] of records){
    if(age<1||age>K)throw Error('age');
    for(let k=1;k<=age;k++)risk[k]++;
    if(closed)win[age]++;
 }
 return {risk,win,h:risk.map((v,k)=>v?win[k]/v:0)};
}
function unit(seed,t){
 let x=(seed+Math.imul(t+1,0x9e3779b9))|0;
 x=Math.imul(x^(x>>>16),0x21f0aaad);
 x=Math.imul(x^(x>>>15),0x735a2d97);
 return ((x^(x>>>15))>>>0)/4294967296;
}
function clock(rows,h,seed){
 let age=0,out=[],censor=[];
 rows.forEach((value,t)=>{
    if(value===null){if(age)censor.push([t,age]);age=0;return;}
    age++;
    const close=unit(seed,t)<h[age];
    if(close||age===h.length-1){out.push([t,age,close]);age=0;}
 });
 return {out,censor,tail:age};
}
function equal(x,y){if(JSON.stringify(x)!==JSON.stringify(y))throw Error(JSON.stringify([x,y]));}
const rec=[[2,true],[2,true],[2,true],[2,true],[3,true],[3,true],[4,true],[4,false]];
const {h,risk,win}=calibrate(rec);
equal(h.slice(1,6),[0,.5,.5,.5,0]);
equal(risk.slice(1,6),[8,8,4,2,0]);
equal(win.slice(1,6),[0,4,2,1,0]);
equal(clock(Array(9).fill(0),Array(9).fill(0),1),{out:[[7,8,false]],censor:[],tail:1});
let prefixes=0,switches=0;
for(let n=0;n<2**8;n++){
 const a=Array.from({length:8},(_,i)=>(n&(1<<i))?i:null);
 const x=clock(a,h,20261212), y=clock(a,h,20261213);
 equal(clock(a.map(v=>v===null?null:7*v+4),h,20261212),x);
 switches+=Number(JSON.stringify(x.out)!==JSON.stringify(y.out));
 for(let k=0;k<=a.length;k++){
  const p=clock(a.slice(0,k),h,20261212);
  equal(p.out,x.out.filter(v=>v[0]<k));
  equal(p.censor,x.censor.filter(v=>v[0]<k));
  prefixes++;
 }
}
console.log(JSON.stringify({risk,win,h,prefixes,switches}));
