function run(){
function A(ok,m){if(!ok)throw Error(m)}
function C(n,k){if(k<0||k>n)return 0;let a=1;for(let i=1;i<=k;i++)a=a*(n-i+1)/i;return Math.round(a)}
let configs=0,comparisons=0,pairs=0,tables=[];
for(let n=2;n<=12;n++){
 let states=2*n,counts=Array.from({length:states},()=>Array(n).fill(0)),joint=Array.from({length:states},()=>Array.from({length:n},()=>Array(n).fill(0)));
 for(let z=0;z<2**n;z++){
   let u=Array.from({length:n},(_,i)=>(z>>i)&1),S=u.reduce((a,b)=>a+b,0);configs++;
   for(let a=0;a<2;a++)for(let k=0;k<n;k++){
      let i=a*n+k,mask=u.map(v=>v===a&&S-v===k),pop=mask.reduce((s,v)=>s+Number(v),0),pred=S===a+k?(a?S:n-S):0;
      A(pop===pred,"population");A((pop===n)===(S===a*n&&k===a*(n-1)),"all targets");comparisons++;
      for(let j=0;j<n;j++)if(mask[j]){counts[i][j]++;for(let h=j+1;h<n;h++)if(mask[h])joint[i][j][h]++}
   }
 }
 let out=[];
 for(let a=0;a<2;a++)for(let k=0;k<n;k++){let i=a*n+k,expected=C(n-1,k),jexpected=C(n-2,k-a);
    A(counts[i].every(v=>v===expected),"single count");
    for(let j=0;j<n;j++)for(let h=j+1;h<n;h++){A(joint[i][j][h]===jexpected,"pair count");pairs++}
    let ic=(1-a)*n+(n-1-k);A(counts[i][0]===counts[ic][0]&&joint[i][0][1]===joint[ic][0][1],"complement");
    out.push({a,k,state_total:a+k,single:expected,intersection:jexpected,union:2*expected-jexpected,jaccard:jexpected/(2*expected-jexpected)})
 }
 if(n===3||n===4)tables.push({n,states:out})
}
return {configs,comparisons,pairs,tables}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
