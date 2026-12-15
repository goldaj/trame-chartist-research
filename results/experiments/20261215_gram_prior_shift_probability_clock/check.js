function experiment(){
const o={pairs:0,wrongPriors:0,thresholdTies:0,disagreementsStrict:0,maxWrongPriorBrierPenalty:0,maxRawBalancedBrierPenalty:0,example:null};
const eps=1e-12;
for(let i=1;i<20;i++)for(let j=1;j<20;j++){
 const p=i/20,e=j/20;
 const a=j*(20-i),b=(20-j)*i,h=a/(a+b);
 if(Math.sign(a-b)!==Math.sign(j-i))throw Error("threshold");
 const back=(z)=>h*z/(h*z+(1-h)*(1-z));
 const loss=q=>e*(1-q)**2+(1-e)*q*q;
 if(Math.abs(back(p)-e)>eps||Math.abs(loss(h)-loss(e)-(h-e)**2)>eps)throw Error("prior");
 o.pairs++;o.thresholdTies+=+(i===j);
 if((a-b)*(2*j-20)<0){o.disagreementsStrict++;if(!o.example)o.example={trainingPrior:p,probability:e,balancedScore:h,brierRaw:loss(h),brierCorrectPrior:loss(e)};}
 o.maxRawBalancedBrierPenalty=Math.max(o.maxRawBalancedBrierPenalty,loss(h)-loss(e));
 for(let k=1;k<20;k++){
   const q=back(k/20),d=loss(q)-loss(e);
   if(Math.abs(d-(q-e)**2)>eps||d< -eps)throw Error("Brier");
   if(k!==i){if(d<=0)throw Error("wrong prior");o.wrongPriors++;o.maxWrongPriorBrierPenalty=Math.max(o.maxWrongPriorBrierPenalty,d);}
 }
}
return o;
}
console.log(JSON.stringify(experiment(), null, 2));
