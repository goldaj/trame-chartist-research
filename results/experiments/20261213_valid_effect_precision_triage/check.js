const rows=[
 ["H+1 âge vote",-.0209,-.0587,.0173],
 ["H+1 fragilité",-.013,-.094,.067],
 ["H+1 FORMCUBE",-.195,-.332,-.058],
 ["J+1 séries d'erreurs",-.946,-2.868,1.043],
 ["J+1 horloge de variation",-1.309,-2.719,.138],
 ["J+1 fragilité",.427,-.662,1.480],
 ["J+1 FORMCUBE",-4.639,-7.593,-1.744],
];
const eps=.001;
function classify([label,point,low,high]){
 if(!(low<=point&&point<=high)) throw Error(label);
 const code=m=>({excludesGain: high<m-eps, insideBand: low>-m+eps&&high<m-eps});
 return [label,code(.25),code(.50),high<-eps ? "negative":low>eps ? "positive":"includes zero"];
}
console.log(rows.map(classify));
