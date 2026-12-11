function last(bars,origin,delay){
 return bars.filter(x=>x.close<=origin-delay&&x.receive<=origin)
  .sort((a,b)=>a.close-b.close).at(-1)?.name??null;
}
function audit(){
 const origin=3600*10, targetEnd=origin+3600;
 const bars=[{name:"old",close:origin-7200,receive:origin-7200},
             {name:"lagged",close:origin-3600,receive:origin-3530},
             {name:"close_now",close:origin,receive:origin+21},
             {name:"future_target",close:targetEnd,receive:targetEnd+21}];
 const minute=Array.from({length:180},(_,i)=>({name:i-179,close:origin+(i-179)*60,receive:origin+(i-179)*60+21}));
 const right=[0,120,3600,7200].map(d=>last(bars,origin,d));
 const fine=[0,120,3600,7200].map(d=>last(minute,origin,d));
 const shortcut=bars.filter(x=>x.close-3600<=origin).map(x=>x.name).at(-1);
 const instant=last(bars.map(x=>({...x,receive:x.close})),origin,0);
 if(right[0]!=="lagged"||right[2]!=="lagged"||fine[1]!==-2||shortcut!=="future_target"||instant!=="close_now")throw Error("clock");
 if(last([...bars,{name:"asynchronous_older",close:origin-29,receive:origin+120}],origin,0)!=="lagged")throw Error("availability");
 return {origin,targetEnd,right,fine,shortcut,instant};
}
console.log(JSON.stringify(audit(),null,2));