function experiment(){
const words=(n)=>n===0?[[]]:words(n-1).flatMap(w=>[-1,0,1].map(x=>[...w,x]));
const out={calendars:0,calendarOverlap:0,calendarsWithChange:0,pairs:0,changed:0,opposite:0,nonzeroToZero:0,zeroToNonzero:0,naiveExposureGtOne:0,differentFromUnoriented:0,example:null};
const sum=(a)=>a.reduce((x,y)=>x+y,0);
for(const E of words(4)){
    if(E.every(x=>x===0))continue;
    out.calendars++;
    const c=Array.from({length:5},(_,k)=>E.filter((x,t)=>x!==0&&(k+1===t+1||k+1===t+2)));
    if(c.some(v=>v.length>1))out.calendarOverlap++;
    const n=c.map(v=>2*sum(v)),s=c.map(v=>v.length?2*sum(v)/v.length:0),u=c.map(v=>v.length?2:0);
    if(s.some(x=>Math.abs(x)>2||!Number.isInteger(x)))throw Error("assignment larger than one");
    if(n.some(x=>Math.abs(x)>2))out.naiveExposureGtOne++;
    const dot=(a,b)=>sum(a.map((x,j)=>x*b[j]));
    let chang=false;
    for(const z of words(5)){
        const A=dot(n,z),B=dot(s,z),C=dot(u,z);
        out.pairs++;
        if(A!==B){out.changed++;chang=true;}
        if(A*B<0){out.opposite++;if(!out.example)out.example={events:E,responses:z,naive:A/2,shared:B/2,unoriented:C/2};}
        if(A&&B===0)out.nonzeroToZero++;
        if(!A&&B)out.zeroToNonzero++;
        if(B!==C)out.differentFromUnoriented++;
    }
    out.calendarsWithChange+=Number(chang);
}
return out;
}
console.log(JSON.stringify(experiment(), null, 2));
