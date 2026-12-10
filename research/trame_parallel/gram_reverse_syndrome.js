// Two low-memory positional check sums can agree before a true palindrome.
function closes(w){
 let a=0,b=0,c1=0,c2=0,v1=1,v2=1;let f5=0,f7=0,f35=0,pal=0;
 for(let i=0;i<w.length;i++){
  const z=w[i];a=(a*3+z)%5;b=(b*3+z)%7;
  c1=(c1+z*v1)%5;c2=(c2+z*v2)%7;
  v1=(3*v1)%5;v2=(3*v2)%7;
  if(i<2)continue;
  const n=i+1;
  let p=true;for(let j=0;j<n/2;j++)if(w[j]!==w[n-j-1]){p=false;break;}
  if(p){if(!pal)pal=n;continue;}
  if(a===c1&&!f5)f5=n;
  if(b===c2&&!f7)f7=n;
  if(a===c1&&b===c2&&!f35)f35=n;
 }
 return [f5,f7,f35,pal];
}
function audit(){
 let n=0,all=[];
 for(let len=3;len<=10;len++){
  let h=Array(4).fill(0),not5or7=false,example=null;
  for(let i=0;i<3**len;i++){
   const w=i.toString(3).padStart(len,'0').split('').map(Number),z=closes(w);n++;
   for(let j=0;j<4;j++)h[j]+=!!z[j];
   if(len<=6)for(let k=1;k<=len;k++)if(closes(w.slice(0,k)).some((v,j)=>v!==(z[j]<=k?z[j]:0)))throw Error('repaint');
   if(z[2]&&z[2]>Math.max(z[0],z[1]))not5or7=true;
   if(z[2]&&!example)example={w,z};
  }
  all.push({len,h,not5or7,example});
 }
 if(!all.some(x=>x.not5or7))throw Error('no independent waiting time');
 return {n,all};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
