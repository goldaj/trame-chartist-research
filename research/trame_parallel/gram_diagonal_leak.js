function flood(a,diag){
  const n=a.length,s=new Set(),queue=[];
  const id=(r,j)=>r*n+j;
  const add=(r,j)=>{if(r<0||r>=3||j<0||j>=n||a[j][r]||s.has(id(r,j)))return;s.add(id(r,j));queue.push([r,j]);};
  for(let j=0;j<n;j++){add(0,j);add(2,j);}
  add(1,0);add(1,n-1);
  for(let i=0;i<queue.length;i++){
    const [r,j]=queue[i];
    for(let dr=-1;dr<=1;dr++)for(let dj=-1;dj<=1;dj++)if(diag||Math.abs(dr)+Math.abs(dj)===1)add(r+dr,j+dj);
  }
  return s;
}
function direct(a){
  const n=a.length,p=flood(a,false),q=flood(a,true);let any=false;
  for(let j=0;j<n;j++)if(!a[j][1]&&!p.has(n+j)&&q.has(n+j))any=true;
  return any;
}
function run(a){
  for(let j=0;j<a.length;){
    if(a[j][1]){j++;continue;}
    const start=j;
    while(j<a.length&&!a[j][1])j++;
    if(start===0||j===a.length)continue;
    let cap=true;for(let i=start;i<j;i++)cap&&=a[i][0]&&a[i][2];
    if(cap&&(!a[start-1][0]||!a[start-1][2]||!a[j][0]||!a[j][2]))return true;
  }
  return false;
}
function first(a){for(let j=1;j<=a.length;j++)if(run(a.slice(0,j)))return j;return 0;}
function audit(){
  const A=[[1,1,1],[0,1,1],[1,0,1],[1,1,1]],B=[[0,1,1],[1,1,1],[1,0,1],[1,1,1]];
  if(first(A)!==4||first(B)!==0||first([...A,[0,0,0]])!==4)throw Error("fixture");
  let o={total:0,defects:0,closed_both:0,mismatches:0};
  for(let i=0;i<8**5;i++){
    const a=Array.from({length:5},(_,k)=>[0,1,2].map(r=>(i>>(3*k+r))&1));
    const b=flood(a,false),c=flood(a,true);
    const five=direct(a),fast=run(a);
    o.total++;o.defects+=Number(five);
    o.closed_both+=Number(a.some((x,j)=>!x[1]&&!c.has(5+j)));
    if(five!==fast)o.mismatches++;
  }
  if(o.mismatches)throw Error("geometry");
  return {fixtures:{A:first(A),B:first(B)},audit:o};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
