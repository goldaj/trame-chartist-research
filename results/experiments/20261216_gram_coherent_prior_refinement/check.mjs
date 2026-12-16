function run(){
let checks=0,flip=0,weak=0,max=0,fixture=null,most=null;
for(let kp=1;kp<=6;kp++)for(let km=1;km<=6;km++)
for(let p=0;p<=25;p++)for(let m=0;m<=25;m++){
 const a=(p+1)/(p+m+2), b=(p+kp)/(p+m+kp+km);
 let q=[p+1/kp,...Array(kp-1).fill(1/kp)], r=[m+1/km,...Array(km-1).fill(1/km)];
 const mp=q.reduce((x,y)=>x+y,0)/(q.concat(r).reduce((x,y)=>x+y,0));
 if(Math.abs(mp-a)>1e-12)throw Error("project");
 q[kp-1]+=1; const after=q.reduce((x,y)=>x+y,0)/(q.concat(r).reduce((x,y)=>x+y,0));
 if(Math.abs(after-(p+2)/(p+m+3))>1e-12)throw Error("update");
 checks++;if((p>m)!==(p+kp>m+km))weak++;
 if((p-m)*(p+kp-m-km)<0){flip++;if(!fixture)fixture={p,m,kp,km,coherent:a,naive:b};}
 if(p+m>0&&Math.abs(a-b)>max){max=Math.abs(a-b);most={p,m,kp,km,coherent:a,naive:b};}
}
return {checks,strict_flips:flip,decision_changes_ties_as_down:weak,max_nonempty:max,fixture,most};
}
console.log(JSON.stringify(run(),null,2));
