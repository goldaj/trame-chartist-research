const A=[[-2,-2],[-2,0],[-1,1],[0,0],[0,2],[2,2]];
function word(lo,hi){return lo>=3?1:hi<=-3?-1:0}
function parse(s,mid=false){let l=0,h=0,start=0,out=[];for(let i=0;i<s.length;i++){
 l+=s[i][0];h+=s[i][1];const c=mid?word((l+h)/2,(l+h)/2):word(l,h);
 if(c){out.push({start,i,c,l,h});l=h=0;start=i+1}
}return out}
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);let checks=0,amb=0,verified=0,n1=0,n2=0,fixture=null;
for(let z=0;z<46656;z++){
 const s=Array.from({length:6},(_,i)=>A[Math.floor(z/6**i)%6]),R=parse(s),M=parse(s,true);
 n1+=+(R.length>0);n2+=+(M.length>0);
 for(let i=0;i<7;i++){if(!eq(parse(s.slice(0,i)),R.filter(x=>x.i<i)))throw Error('prefix');checks++;}
 for(const g of R){const z=s.slice(g.start,g.i+1);let sums=[0];for(const k of z)sums=[...new Set(sums.flatMap(x=>Array.from({length:k[1]-k[0]+1},(_,i)=>x+k[0]+i)))];if(sums.some(v=>g.c*v<3))throw Error('false cert');verified++;}
 for(const g of M)if(word(g.l,g.h)===0){amb++;if(!fixture)fixture={input:s,mid:M,robust:R};}
}
for(let l=-6;l<=6;l++)for(let h=l;h<=6;h++)for(let b=0;b<=4;b++){
 const x=word(l-b,h+b);
 if(x&&x!==word(l,h))throw Error('widening manufactured sign');
}
console.log(JSON.stringify({checks,amb,verified,n1,n2,fixture}));
