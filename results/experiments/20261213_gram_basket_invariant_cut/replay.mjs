const W=[[25,25,25,25],[40,25,25,10],[40,30,30,0]];
function* v(n,path=[]){if(n===0){yield path;return;}for(let k=-2;k<=2;k++)yield* v(n-1,[...path,k]);}
const scores=x=>W.map(w=>w.reduce((s,z,i)=>s+z*x[i],0));
const band=x=>{const z=scores(x);return Math.min(...z)>0?1:Math.max(...z)<0?-1:null};
const result={tails:0,unanimous_pos:0,unanimous_neg:0,ambiguous:0,all_zero:0,old_new_strict_flip:0,old_new_agree_but_reject_all:0};
let witness=null;
for(const a of v(4)) {
 result.tails++;
 const [x,y,z]=scores(a),r=band(a);
 if(r===1)result.unanimous_pos++;
 else if(r===-1)result.unanimous_neg++;
 else result.ambiguous++;
 if(x===0&&y===0&&z===0)result.all_zero++;
 if(x*z<0)result.old_new_strict_flip++;
 if(x*z>0&&r===null){result.old_new_agree_but_reject_all++;witness??=a;}
}
const cut=xs=>xs.findIndex(x=>band(x)!==null)+1;
if(cut([witness,[1,1,1,1]])!==2||cut([witness,[1,1,1,1],[-1,-1,-1,-1]])!==2)throw Error("prefix");
result.witness=witness;result.witness_vertex_scores=scores(witness);
console.log(JSON.stringify(result,null,2));
