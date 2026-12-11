function run(){
function minimal(w,n){
 for(let q=0;q<=n;q++){
  alpha:for(let pars=0;pars<(1<<q);pars++){
   for(let i=q;i<n;i++){
    let pred=0;
    for(let d=0;d<q;d++)if(pars>>d&1)pred^=(w>>(i-1-d))&1;
    if(pred!==((w>>i)&1))continue alpha;
   }
   return q;
  }
 }
 throw Error('unreachable');
}
const order=Array.from({length:256},(_,w)=>Array.from({length:9},(_,i)=>minimal(w,i)));
let first=0,unguarded=0,controls=0,hist={},dir={},witness=null;
for(let z=0;z<4**8;z++){
 const word=Array.from({length:8},(_,j)=>(z>>(2*j))&3);
 let a=0,b=0;
 for(let j=0;j<8;j++){
  a|=(word[j]>=2?1:0)<<j;
  b|=((word[j]===0||word[j]===3)?1:0)<<j;
 }
 let k=0,ku=0,q=0;
 for(let n=4;n<=8;n++){
  const p=order[a][n-1],r=order[b][n-1],x=order[a][n],y=order[b][n];
  if(!q&&((x-p)>=2||(y-r)>=2))q=n;
  if((x-p>=2&&y===r)||(y-r>=2&&x===p)){
   if(!ku)ku=n;
   if(!k&&p===r&&p>0){
    k=n;const which=x-p>=2?'sign':'strength';dir[which]=(dir[which]??0)+1;
    if(witness===null)witness={w:word.slice(0,n),orders:[[p,r],[x,y]]};
   }
  }
 }
 if(k){first++;hist[k]=(hist[k]??0)+1;}
 if(ku)unguarded++;if(q)controls++;
}
return {words:4**8,first,unguarded,controls,hist,dir,witness};
}
console.log(JSON.stringify(run()));
