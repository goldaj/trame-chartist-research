const A=x=>{if(!x)throw Error("fixture");};
const P=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function sign(z,j){return z.indexOf(j)<z.indexOf((j+1)%3)?1:-1;}
const r={paths:6**5,full_checks:0,loss_prefixes:0,distinct_prefixes:0,alias_false_positive:0,alias_false_negative:0,first_different:0,no_graph_but_run:0,no_run_but_graph:0};
function test(x,o,mask,complete){
 const state=[0,0,0],queue=[];let F=[0,0];
 for(let i=0;i<5;i++){
  const j=o[i%3];
  if((mask>>i)&1){state[j]=sign(x[i],j);queue.push([j,state[j]]);if(queue.length>3)queue.shift();}
  const graph=state[0]&&state.every(v=>v===state[0])?state[0]:0;
  const run=queue.length===3&&queue.every(v=>v[1]===queue[0][1])?queue[0][1]:0;
  const distinct=queue.length===3&&new Set(queue.map(v=>v[0])).size===3;
  if(distinct||complete)A(graph===run);
  if(complete)r.full_checks++;
  else {
    r.loss_prefixes++; if(distinct)r.distinct_prefixes++;
    if(run&&!graph)r.alias_false_positive++;
    if(graph&&!run)r.alias_false_negative++;
  }
  if(graph&&!F[0])F[0]=i+1;
  if(run&&!F[1])F[1]=i+1;
 }
 if(!complete){
  if(F[0]!==F[1])r.first_different++;
  if(!F[0]&&F[1])r.no_graph_but_run++;
  if(F[0]&&!F[1])r.no_run_but_graph++;
 }
}
for(let w=0;w<r.paths;w++){
 let k=w;const x=Array.from({length:5},()=>{const j=k%6;k=Math.floor(k/6);return P[j];});
 for(const o of [[0,1,2],[0,2,1]])test(x,o,31,true);
 for(let m=0;m<31;m++)test(x,[0,1,2],m,false);
}
console.log(JSON.stringify(r,null,2));