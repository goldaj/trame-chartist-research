function run(){
const A=(q,m)=>{if(!q)throw Error(m)};
let compositions=0,stationary=0,negative=0,alias=0,strict=0,weighted=0,witnessAlias=null,witnessGain=null,summary=[];
for(let N=4;N<=16;N+=2){
 let st=0,nn=0,aa=0,gg=0;
 function visit(x,left){if(x.length<7){for(let k=0;k<=left;k++)visit([...x,k],left-k);return}
 let t=[...x,left];compositions++;
 // word index 4*a+2*b+c ; stationarity of 2-letter marginals
 for(let ab=0;ab<4;ab++)if(t[2*ab]+t[2*ab+1]!==t[ab]+t[ab+4])return;
 let n0=t[0]+t[2]+t[4]+t[6],n1=N-n0;if(!n0||!n1)return;
 stationary++;st++;
 let s1=t[3]+t[7],s2=t[5]+t[7],c1=N*s1-n1*n1,c2=N*s2-n1*n1;
 let last=[+(n0*(t[1]+t[5])>n1*(t[0]+t[4])),+(n0*(t[3]+t[7])>n1*(t[2]+t[6]))];
 let joint=Array.from({length:4},(_,i)=>+(n0*t[2*i+1]>n1*t[2*i]));
 function val(dec){let v=0;for(let i=0;i<4;i++){let d=dec[i];v+=d?n0*t[2*i+1]:n1*t[2*i]}return v}
 let old=val([last[0],last[1],last[0],last[1]]),now=val(joint);A(now>=old,"refinement monotonicity");
 if(c1<0&&c2<0){negative++;nn++;let equal=old===now;
 if(equal){alias++;aa++;if(witnessAlias===null&&t.every(v=>v>0)&&joint.every((v,i)=>v===last[i%2]))witnessAlias={N,t,last,joint,old,now,c1,c2}}
 else {strict++;gg++;if(witnessGain===null&&t.every(v=>v>0))witnessGain={N,t,last,joint,old,now,c1,c2}}
 if(joint.every((v,i)=>!(t[2*i]+t[2*i+1])||v===last[i%2])){weighted++;A(equal,"same decisions imply same optimum")}
 }
 }
 visit([],N);summary.push({N,stationary:st,negative_both:nn,balanced_alias:aa,strict_gain:gg})
}
return {compositions,stationary,negative,alias,strict,exact_decision_alias_on_support:weighted,witnessAlias,witnessGain,summary};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
