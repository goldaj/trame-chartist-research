function fixture(){
 // Period and phase can vary by prefix. Initial tick is an observation, not a phase anchor.
 // Units: 1/120 candle. All extremal periods for at most 6 gaps fall on this grid.
 function algebra(t){
   let lo=120,hi=480;
   for(let j=1;j<t.length;j++)for(let i=0;i<j;i++){
     lo=Math.max(lo,((t[j]-t[i])*120-60)/(j-i));
     hi=Math.min(hi,((t[j]-t[i])*120+60)/(j-i));
   }
   return [lo<=hi,Math.ceil(lo/120)<=Math.floor(hi/120),lo,hi];
 }
 function brute(t,step){
   for(let p=120;p<=480;p+=step){
     const y=t.map((v,i)=>v*120-i*p);
     if(Math.max(...y)-Math.min(...y)<=60)return true;
   }
   return false;
 }
 let tested=0,closes=0,firstRealFail=0,firstNonInteger=0,witness=null;
 const hist={};
 for(let i=0;i<4**6;i++){
   const t=[0];for(let j=0;j<6;j++)t.push(t.at(-1)+1+((i>>(j*2))&3));
   let k=0,kill=0,intkill=0,had=true;
   for(let n=2;n<=t.length;n++){
     const ts=t.slice(0,n),[real,integer,lo,hi]=algebra(ts);tested++;
     if(real!==brute(ts,1)||integer!==brute(ts,120))throw Error(JSON.stringify(ts));
     if(!integer&&!intkill)intkill=n;
     if(!real&&!kill)kill=n;
     if(!k&&had&&real&&!integer){
       k=n;if(witness===null)witness={t:ts,lo:lo/120,hi:hi/120};
     }
     had=integer;
   }
   if(k){closes++;hist[k]=(hist[k]??0)+1;}
   if(kill)firstRealFail++;
   if(intkill)firstNonInteger++;
 }
 return {tested,words:4096,closes,hist,firstRealFail,firstNonInteger,witness};
}
console.log(JSON.stringify(fixture()));
