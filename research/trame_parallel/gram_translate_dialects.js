const all=['012','021','102','120','201','210'];
const A=new Map();
for(let x=0;x<3;x++)for(let y=0;y<3;y++)A.set(x*3+y,all.reduce((m,p,j)=>Number(p[x])===y?m|(1<<j):m,0));
function cuts(w){
 let u=63,v=63,all=63,k1=0,k2=0,k3=0,fun=[0,0,0];
 for(let i=0;i<w.length;i++){
 const a=w[i],x=a/3|0,y=a%3;
 fun[x]|=1<<y;
 if(i%2)v&=A.get(a);else u&=A.get(a);
 all&=A.get(a);
 if(i>=3&&!all){
   if(!k2)k2=i+1;
   if(u&&v&&!k1){k1=i+1;k3=fun.every(m=>(m&(m-1))===0)?1:2;}
 }
 }
 return [k1,k2,k3];
}
function audit(){
 const ans={n:0,translated:0,global_failed:0,many_to_one:0,one_to_many:0};let witness;
 for(let n=0;n<9**5;n++){
   let x=n;const w=Array.from({length:5},()=>{const j=x%9;x=Math.floor(x/9);return j;});
   const c=cuts(w);
   const p=w.map(z=>3*((((z/3)|0)+1)%3)+((z%3+2)%3));
   if(c.some((a,i)=>a!==cuts(p)[i]))throw Error("renaming");
   for(let j=4;j<=5;j++){const v=cuts(w.slice(0,j));if(v[0]!==((c[0]<=j)?c[0]:0)||v[1]!==((c[1]<=j)?c[1]:0))throw Error("prefix");}
   ans.n++;ans.translated+=c[0]>0;ans.global_failed+=c[1]>0;ans.many_to_one+=c[2]===1;ans.one_to_many+=c[2]===2;
   if(c[2]===1&&!witness)witness={pairs:w.map(z=>[z/3|0,z%3]),cut:c};
 }
 if(ans.many_to_one+ans.one_to_many!==ans.translated)throw Error('partition');
 return {...ans,witness};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
