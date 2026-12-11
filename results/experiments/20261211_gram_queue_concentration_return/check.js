const H=[];for(let a=0;a<=4;a++)for(let b=0;b<=4-a;b++)for(let c=0;c<=4-a-b;c++)H.push([a,b,c,4-a-b-c]);
const Q=H.map(h=>h.reduce((a,b)=>a+b*b,0)),U=H.map(h=>h[2]+h[3]),M=H.map(h=>h.reduce((a,b,i)=>a+b*i,0));
function trial(i,j,k){
 const diff=Q[j]-Q[i],d=U[k]-U[i],m=M[k]-M[i];
 const armed=Math.abs(diff)>=2,back=Q[k]===Q[i];
 return [armed&&back&&d!==0,armed&&back,armed&&d!==0,armed&&back&&m!==0,armed&&back&&d!==0&&m===0,d];
}
function audit(){
 let n=0,v=[0,0,0,0,0],up=0,down=0,witness=null;
 for(let i=0;i<H.length;i++)for(let j=0;j<H.length;j++)for(let k=0;k<H.length;k++){
  const r=trial(i,j,k);n++;for(let v0=0;v0<v.length;v0++)v[v0]+=+r[v0];
  if(r[0]){up+=r[5]>0;down+=r[5]<0;}
  if(r[4]&&!witness)witness=[H[i],H[j],H[k]];
 }
 if(!witness||up!==down)throw Error('control');
 return {histograms:H.length,triples:n,closures:v[0],concentrationOnly:v[1],upperOnly:v[2],replaceUpperWithMean:v[3],stableMean:v[4],witness,up,down};
}
console.log(JSON.stringify(audit(),null,2));
