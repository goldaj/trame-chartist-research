/* node research/trame_parallel/valid_two_chain_gap.js : fixtures only */
const W=8;
function push(rows,v){for(let i=0;;i++){
 if(!rows[i])rows[i]=[];
 const j=rows[i].findIndex(x=>x>v);
 if(j<0){rows[i].push(v);return}
 [rows[i][j],v]=[v,rows[i][j]];
}}
function audit(){
 let checks=0,closures=0,seenPairs={},gapH={};
 for(let k=0;k<4**W;k++){
  const w=Array.from({length:W},(_,i)=>(k>>2*i)&3),rows=[];let prior=false,hit=false,oldL=0,oldC=0,g0=0;
  for(let n=1;n<=W;n++){
   push(rows,w[n-1]);const L=rows[0].length,L2=rows[1]?.length||0,C=L+L2,g=Math.min(n,2*L)-C;checks++;
   if(L<oldL||C<oldC||C>oldC+1||(L>oldL&&C!==oldC+1)||g>g0+1)throw Error("increments");
   oldL=L;oldC=C;g0=g;
   if(!hit&&prior&&g>=2){
    if(g!==2||L2!==Math.min(n,2*L)-L-2)throw Error("first");
    hit=true;closures++;const p=[n,L,L2].join(",");seenPairs[p]=(seenPairs[p]||0)+1;
   }
   if(n>=3&&g===0&&C>L)prior=true;
  }
 }
 if(closures!==10329)throw Error("fixture count");
 return {checks,closures,seenPairs};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(audit(),null,2));
