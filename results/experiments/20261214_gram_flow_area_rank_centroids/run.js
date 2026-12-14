const A=[-2,-1,0,1,2],N=7;
function calc(w,time){
 let b=0,s=0,mb=0,ms=0,rb=0,rs=0,area=0;
 w.forEach((v,i)=>{
   let r=2*(b+s)+Math.abs(v);
   if(v>0){rb+=r*v;mb+=time(i)*v;area-=s*v;b+=v;}
   else if(v<0){rs+=r*(-v);ms+=time(i)*(-v);area+=b*(-v);s-=v;}
 });return {b,s,mb,ms,rb,rs,area};
}
const check=(x,s)=>{if(!x)throw Error(s)};
let count={words:5**N,eligible:0,strictemporal_disagree:0,mean_tie_area_nonzero:0},G=new Map(),fixture=null;
for(let i=0;i<5**N;i++){
 let n=i,w=Array.from({length:N},()=>{let x=A[n%5];n=Math.floor(n/5);return x});
 let v=calc(w,x=>x);if(!(v.b&&v.s))continue;
 count.eligible++;
 check(v.rs*v.b-v.rb*v.s===(v.b+v.s)*v.area,"weighted midranks");
 check(calc(w,x=>x*x+x).area===v.area,"monotone transformation");
 let z=v.ms*v.b-v.mb*v.s;
 count.strictemporal_disagree+=+(z*v.area<0);
 count.mean_tie_area_nonzero+=+(z===0&&v.area!==0);
 let key=[v.b,v.s,v.mb,v.ms].join(),e=G.get(key)||{};
 if(!fixture&&v.area>0&&e.negative)fixture={first:e.negative,second:{w,v}};
 if(!fixture&&v.area<0&&e.positive)fixture={first:e.positive,second:{w,v}};
 if(v.area>0)e.positive={w,v};
 if(v.area<0)e.negative={w,v};
 G.set(key,e);
}
count.same_moments_sets=G.size;
count.opposing_same_moments=[...G.values()].filter(x=>x.positive&&x.negative).length;
check(!!fixture,"opposite signs at the same moments");
console.log(JSON.stringify({count,fixture},null,2));
