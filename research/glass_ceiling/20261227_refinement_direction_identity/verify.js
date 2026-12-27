function run(){
let checked=0,zeros=0,positive=0,half=0;
function score(cnt,k,n0,n1,decision){let v=0;for(let i=0;i<cnt.length;i++)v+= (decision>>k[i]&1)?cnt[i][1]*n0:cnt[i][0]*n1;return v}
for(let z=0;z<3**8;z++){
 let q=z,c=[];for(let i=0;i<4;i++){let a=q%3;q=Math.floor(q/3);let b=q%3;q=Math.floor(q/3);c.push([a,b])}
 let n0=c.reduce((a,b)=>a+b[0],0),n1=c.reduce((a,b)=>a+b[1],0);if(!n0||!n1)continue;let delta=c.map(([a,b])=>b*n0-a*n1);
 let fine=Math.max(...Array.from({length:16},(_,i)=>score(c,[0,1,2,3],n0,n1,i)));
 for(let j=0;j<16;j++){
  let k=[0,1,2,3].map(i=>j>>i&1),coarse=Math.max(...Array.from({length:4},(_,i)=>score(c,k,n0,n1,i)));
  let pos=[0,0],neg=[0,0];for(let i=0;i<4;i++){pos[k[i]]+=Math.max(0,delta[i]);neg[k[i]]+=Math.max(0,-delta[i])}
  let formula=pos.reduce((a,b,i)=>a+Math.min(b,neg[i]),0);
  if(fine-coarse!==formula||formula<0)throw Error("identity");
  checked++;if(formula>0)positive++;else zeros++;
  if(formula===n0*n1)half++;
 }
}
 // On identical support a refinement cannot reduce optimal BA; on different
 // supports comparison is undefined. Example: two perfectly separated cases
 // (BA=1) vs four additional ambiguous cases in each class (BA=0.6).
let changedSupport={before:{counts:[[1,0],[0,1]],ba:1},after:{counts:[[1,0],[0,1],[4,4]],ba:.6}};
return{fixtures:"PASS",checked,zeros,positive,half,changedSupport}
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2))
