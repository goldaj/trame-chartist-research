function run(){
const A=(x,m)=>{if(!x)throw Error(m)};
let result=[];
for(let [alphabet,L] of [[[-2,-1,0,1,2],8],[[-4,-2,-1,0,1,2,4],6]]){
let per=Array.from({length:L},()=>({words:0,signDiff:0,medOnly:0,unitOnly:0,medOnlyTieNoZero:0,unitOnlyWithZero:0,both:0})),first={equal:0,medEarlier:0,unitEarlier:0,medTriggerOnly:0,unitTriggerOnly:0,neither:0},support=new Set(),supportUnit=new Set(),example={};
function rec(w,p,q,z,mp,mn,total,mFirst,uFirst){
if(w.length){let n=w.length,sg=Math.sign(total),vote=Math.sign(p-q),s=w.slice().sort((x,y)=>x-y),mid=Math.sign(n%2?s[(n-1)/2]:s[n/2-1]+s[n/2]),quot=p>n/2?1:q>n/2?-1:n%2===0&&p===n/2&&q===n/2?Math.sign(mp-mn):n%2===0&&p===n/2&&z>0?1:n%2===0&&q===n/2&&z>0?-1:0;A(mid===quot,"quotient");A(mid*vote>=0,"never opposite");A(!(mid!==0&&vote===0)||n%2===0&&z===0&&p===q,"med only sign");A(!(mid===0&&vote!==0)||z>0,"unit only sign");let med=n>=3&&sg*mid<0,unit=n>=3&&sg*vote<0,idx=per[n-1];idx.words++;idx.signDiff+=+(mid!==vote);idx.medOnly+=+(med&&!unit);idx.unitOnly+=+(unit&&!med);idx.both+=+(med&&unit);
if(med&&!unit){A(n%2===0&&z===0&&p===q,"med trigger only");idx.medOnlyTieNoZero++;if(!example.medOnly)example.medOnly=[...w]}
if(unit&&!med){A(z>0,"unit trigger only");idx.unitOnlyWithZero++;if(!example.unitOnly)example.unitOnly=[...w]}
if(!mFirst&&(med||n===8)){mFirst={n,trigger:med};support.add([n,sg,mid,med].join(","))}
if(!uFirst&&(unit||n===8)){uFirst={n,trigger:unit};supportUnit.add([n,sg,mid,unit].join(","))}
if(n===L){let m=mFirst?.n??L+1,u=uFirst?.n??L+1;first.equal+=+(m===u);first.medEarlier+=+(m<u);first.unitEarlier+=+(u<m);first.medTriggerOnly+=+((mFirst?.trigger??false)&&!(uFirst?.trigger??false));first.unitTriggerOnly+=+((uFirst?.trigger??false)&&!(mFirst?.trigger??false));first.neither+=+(!mFirst?.trigger&&!uFirst?.trigger);return}}
for(let x of alphabet)rec([...w,x],p+ +(x>0),q+ +(x<0),z+ +(x===0),x>0?Math.min(mp,x):mp,x<0?Math.min(mn,-x):mn,total+x,mFirst,uFirst)}
rec([],0,0,0,Infinity,Infinity,0,null,null);result.push({alphabet,L,per,first,support:[...support].sort(),supportUnit:[...supportUnit].sort(),example})
}
return result}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run(),null,2));
