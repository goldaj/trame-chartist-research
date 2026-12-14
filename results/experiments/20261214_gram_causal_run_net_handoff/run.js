const A=[-1,0,1],N=10,L=6;
function parse(w,mode){
 let cut=0,last=0,rule=mode==="run"?"run":"net",net=0,run=0,prev=0,E=[];
 w.forEach((s,i)=>{
  net+=s;run=s===0?0:s===prev?run+1:1;prev=s;
  let v=rule==="net"?(Math.abs(net)===3?Math.sign(net):0):run===3?s:0;
  let t=i+1;if(!v&&t-cut<L)return;
  E.push([t,v,rule]);
  if(v){
   if(mode==="dynamic")rule=last!==0&&last!==v?"run":"net";
   if(mode==="alternate")rule=rule==="net"?"run":"net";
   last=v;
  }
  cut=t;net=run=prev=0;
 });return E;
}
const finger=out=>out.map(x=>x[0]).join(),eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
let counts={words:0,both_used:0,both_true:0,vs_net:0,vs_run:0,vs_alternation:0,neutral_emissions:0,true_emissions:0,projected_same_clock:0};
let groups=new Map(),fixture=null;
for(let i=0;i<3**N;i++){
 let n=i,w=Array.from({length:N},()=>{let x=A[n%3];n=Math.floor(n/3);return x});
 let d=parse(w,"dynamic"),a=parse(w,"net"),b=parse(w,"run"),c=parse(w,"alternate");
 for(let j=1;j<=N;j++)if(!eq(d.filter(x=>x[0]<=j),parse(w.slice(0,j),"dynamic")))throw Error("prefix");
 counts.words++;counts.both_used+=+(new Set(d.map(x=>x[2])).size===2);counts.both_true+=+(new Set(d.filter(x=>x[1]).map(x=>x[2])).size===2);
 counts.vs_net+=+(finger(d)!==finger(a));counts.vs_run+=+(finger(d)!==finger(b));counts.vs_alternation+=+(finger(d)!==finger(c));
 counts.neutral_emissions+=d.filter(x=>!x[1]).length;counts.true_emissions+=d.filter(x=>x[1]).length;
 counts.projected_same_clock+=+(finger(d.map(([t,v])=>[t,v]))===finger(d));
 let key=[A.map(x=>w.filter(y=>x===y).length).join(),finger(a),finger(b)].join("|");
 let q=groups.get(key);
 if(!q)groups.set(key,{w,a,b,d});
 else if(!fixture&&finger(q.d)!==finger(d))fixture={key,first:q,second:{w,a,b,d}};
}
console.log(JSON.stringify({counts,fixture},null,2));
