console.log(JSON.stringify((()=>{
const seen=new Map(), types={}, equalTypes={};
function token(d,a,n=8){
 let x=0,y=0;
 for(let j=0;j<n;j++){
  x+=d[j];y+=a[j];
  let p=Math.abs(x)>=3,v=y>=7;
  if(p||v)return [j+1,p&&v?'tie':p?'move':'activity',Math.sign(x)];
 }
 return [n,'open',Math.sign(x)];
}
const sum=x=>x.reduce((a,b)=>a+b,0);
const as=(w,a,b)=>Array.from({length:8},(_,j)=>(w>>j)&1?b:a);
let cases=0, matched=0, paired_types=0, boundaryChanges=0, equalSign=0, equalFixed=0, checkCount=0, example=null;
for(let w=0;w<256;w++)for(let v=0;v<256;v++){
 const d=as(w,-1,1),a=as(v,1,2),A=a.slice().reverse();
 const x=token(d,a),y=token(d,A),[j,k]=x;
 cases++;types[k]=(types[k]||0)+1;
 const make=(a)=>[sum(d),sum(a),sum(d.slice(0,4)),sum(a.slice(0,4))];
 const sameFixed=JSON.stringify(make(a))===JSON.stringify(make(A));
 equalFixed+=sameFixed;
 if(j!==y[0])boundaryChanges++;
 else {
   matched++;const label=k+'/'+y[1];equalTypes[label]=(equalTypes[label]||0)+1;
   if(k!==y[1]){
    paired_types++;equalSign+=x[2]===y[2];
    if(sameFixed&&!example)example={direction:d,activity:a,reversed:A,width:j,first:x,second:y,fixedAndTotal:make(a)};
   }
 }
 for(let n=0;n<=8;n++){
  const z=token(d.slice(0,n),a.slice(0,n),n),z2=token(d,a,n);checkCount++;
  if(JSON.stringify(z)!==JSON.stringify(z2)|| (n<j&&z[1]!=='open') ||(n>=j&&JSON.stringify(z)!==JSON.stringify(x)))throw Error('lookahead');
 }
}
if(!example||cases!==65536)throw Error('fixture');
return {cases,types,matched,paired_types,boundaryChanges,equalSign,equalFixed,checkCount,equalTypes,example};
})(),null,2));
