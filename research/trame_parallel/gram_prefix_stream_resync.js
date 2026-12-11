function run(){
const states=[[0,""],[0,"1"],[1,""],[1,"0"]];
const words=[["0","10","11"],["1","00","01"]];
const step=states.map(([p,o])=>[0,1].map(b=>{
 const w=o+b,j=words[p].indexOf(w),np=j>=0?+(j===2):p,no=j>=0?"":w;
 return states.findIndex(([P,O])=>P===np&&O===no);
}));
if(step.flat().some(i=>i<0))throw Error("bad state");
function t(w){
 let S=[0,1,2,3];
 for(let i=0;i<w.length;i++){
    S=[...new Set(S.map(s=>step[s][w[i]]))].sort();
    if(S.length===1)return [i+1,S[0]];
 }
 return [0,null];
}
const C={cases:0,synced:0,first_shortest:null,counts_by_length:{},first_00_is_marker:0,without_00_synced:0,first_without_00:null};
for(let n=1;n<=12;n++){
 let syn=0;
 for(let j=0;j<2**n;j++){
   const w=j.toString(2).padStart(n,"0"),[date,state]=t(w);
   C.cases++;C.synced+=+(date>0);syn+=+(date>0);
   if(date&&C.first_shortest===null)C.first_shortest=w;
   if(date){
     if(t(w.slice(0,date)+"10")[0]!==date)throw Error("changed past");
     if(w.indexOf("00")<0){C.without_00_synced++;if(C.first_without_00===null)C.first_without_00=w;}
     if(date===w.indexOf("00")+2&&w.indexOf("00")>=0)C.first_00_is_marker++;
   }
 }
 C.counts_by_length[n]=syn;
}
return {automaton:step,...C};
}
console.log(JSON.stringify(run(), null, 2));
