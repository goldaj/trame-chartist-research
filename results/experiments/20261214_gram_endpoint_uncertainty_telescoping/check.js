const L=[[-2,0],[0,0],[2,0],[-2,1],[0,1],[2,1]];
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);const sgn=([l,h])=>l>=3?1:h<=-3?-1:0;
function interval(v,i,j,naive){const d=v[j][0]-v[i][0];let r=v[i][1]+v[j][1];if(naive)for(let k=i+1;k<j;k++)r+=2*v[k][1];return [d-r,d+r]}
function words(v,naive){const out=[];let i=0;for(let j=1;j<v.length;j++){let I=interval(v,i,j,naive),c=sgn(I);if(c){out.push({i,j,c});i=j}}return out}
let prefixes=0,exact=0,inflated=0,newcert=0,witness=null;
for(let z=0;z<7776;z++){
 const v=Array.from({length:5},(_,i)=>L[Math.floor(z/6**i)%6]),full=words(v,false);
 for(let k=1;k<=5;k++){if(!eq(words(v.slice(0,k),false),full.filter(x=>x.j<k)))throw Error('prefix');prefixes++}
 for(let i=0;i<4;i++)for(let j=i+1;j<5;j++){
  const a=interval(v,i,j,false),b=interval(v,i,j,true);if(!(b[0]<=a[0]&&a[1]<=b[1]))throw Error('not contained');
  if(!eq(a,b))inflated++;
  if(sgn(a)&&!sgn(b))newcert++;
  const [x,m]=v[i],[y,n]=v[j],values=[];
  for(let f=x-m;f<=x+m;f++)for(let g=y-n;g<=y+n;g++)values.push(g-f);
  if(!eq(a,[Math.min(...values),Math.max(...values)]))throw Error('ends');exact++;
 }
 if(!witness&&full.length&&!words(v,true).length)witness={v,robust:full};
}
console.log(JSON.stringify({prefixes,exact,inflated,newcert,witness}));

