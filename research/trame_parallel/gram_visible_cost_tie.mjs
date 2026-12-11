function path(w,tweak){
 const d=Array(w.length).fill(Infinity),m=Array(w.length).fill(0),p=Array(w.length).fill(0);
 d[0]=0;m[0]=1;p[0]=1;
 for(let j=1;j<w.length;j++)for(let i=0;i<j;i++){
  const gap=j-i;
  if(gap>1&&Math.max(...w.slice(i+1,j))>=Math.min(w[i],w[j]))continue;
  const dist=d[i]+100*(1+Math.max(0,gap-2)**2)+(gap>2?tweak:0),set=m[i]|1<<j;
  if(dist<d[j]){d[j]=dist;m[j]=set;p[j]=p[i];}else if(dist===d[j]){m[j]&=set;p[j]+=p[i];}
 }
 const mandatory=m.at(-1)&~(1|(1<<(w.length-1)));
 return [d.at(-1),mandatory,p.at(-1)];
}
function audit(){
const rows={},examples={};
for(let n=4;n<=8;n++){
 const a=rows[n]={n:3**n,tied:0,negative_dissolves:0,positive_dissolves:0,negative_mandatory:0,positive_mandatory:0};
 for(let i=0;i<3**n;i++){
  let raw=i.toString(3).padStart(n,'0'),w=[...raw].map(Number), base=path(w,0),neg=path(w,-1),pos=path(w,1);
  if(base[2]>1){
   a.tied++;a.negative_dissolves+=+(neg[2]===1);a.positive_dissolves+=+(pos[2]===1);
   if(base[1]!==neg[1]||base[1]!==pos[1])examples.change??={raw,base,neg,pos};
  }
  a.negative_mandatory+=+(Boolean(base[1])!==Boolean(neg[1]));a.positive_mandatory+=+(Boolean(base[1])!==Boolean(pos[1]));
 }
}
if(JSON.stringify(path([2,0,1,2],0))!==JSON.stringify([200,0,2]))throw Error('fixture');
return {rows,examples};
}

console.log(JSON.stringify(audit(),null,2));
