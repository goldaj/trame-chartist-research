console.log(JSON.stringify((()=>{
const seen=new Map(),groups=new Map();
function read(word){
 const q=[[],[]],all=[];let crossed=false;
 for(let j=0;j<word.length;j++){
  const g=word[j]>>1;
  if(word[j]%2===0){q[g].push(j);all.push(j)}
  else{
   if(!q[g].length)return ['INVALID',j+1];
   const i=q[g].pop();
   if(all.at(-1)!==i)crossed=true;
   all.splice(all.indexOf(i),1);
   if(!all.length)return [crossed?'CROSS':'NONCROSS',j+1];
  }
 }
 return ['OPEN',word.length];
}
function reversePairs(w){
 let waiting=[[],[]],out=[];
 for(let j=w.length-1;j>=0;j--){
  let g=w[j]>>1;
  if(w[j]%2)waiting[g].push(j);
  else {let k=waiting[g].pop();if(k===undefined)throw Error('unpaired');out.push([j,k,g]);}
 }
 return out.some(([a,b,g])=>out.some(([c,d,h])=>g!==h&&a<c&&c<b&&b<d));
}
let prefixesTested=0;
for(let w=0;w<65536;w++){
 let arr=Array.from({length:8},(_,i)=>(w>>(2*i))&3);
 let [state,n]=read(arr);
 if(state!=='CROSS'&&state!=='NONCROSS')continue;
 let x=arr.slice(0,n);
 const tag=x.join('');
 if((state==='CROSS')!==reversePairs(x))throw Error('pairing');
 if(read(arr.slice(0,n-1))[0]!=='OPEN')throw Error('premature');
 if(seen.has(tag)&&seen.get(tag)!==state)throw Error('suffix changes token');
 seen.set(tag,state);prefixesTested++;
}
let cross=0;
for(let [x,v] of seen){
 let k=x.length+':'+x.split('').filter(a=>a==='0').length;
 let S=groups.get(k)??{n:0,cross:0};S.n++;S.cross+=v==='CROSS';cross+=v==='CROSS';groups.set(k,S);
}
let collisions=[...groups].filter(([k,v])=>v.cross&&v.cross<v.n);
const fixture=[[0,2,1,3],[0,2,3,1]].map(w=>read(w));
if(fixture[0][0]!=='CROSS'||fixture[1][0]!=='NONCROSS')throw Error('fixture');
return {words:65536,replayedClosedWords:prefixesTested,closedPrefixes:seen.size,cross,strictAccepted:seen.size-cross,ambiguousGroups:collisions.length,groups:Object.fromEntries(groups),fixture};
})(),null,2));
