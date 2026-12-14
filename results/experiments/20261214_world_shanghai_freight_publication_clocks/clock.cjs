'use strict';
const assert=require('node:assert/strict');
const day=86400000,H=3600000;
const A=Date.UTC(2021,0,1),B=Date.UTC(2022,0,1);
function runs(start,minute,mods){
 const slots=[];
 for(let d=A+start*day;d<B;d+=7*day)slots.push(d+minute*60000);
 const live=slots.map(d=>{
    const k=new Date(d).toISOString().slice(0,10);
    return mods[k] ? Date.parse(mods[k]+'T00:00:00Z')+minute*60000 : d;
 });
 assert.ok(live.every((v,i)=>!i||v>live[i-1]));
 const differs=step=>{
    let e=0,j=0,k=0,p=0;
    for(let d=A;d<B;d+=step){
       while(j<slots.length&&slots[j]<=d)j++;
       while(k<live.length&&live[k]<=d)k++;
       if(j!==k)e++;
       if(j>k)p++;
    }
    return {different:e,uses_scheduled_too_early:p};
 };
 return {nominal:slots.length,in_2021:live.filter(t=>A<=t&&t<B).length,
    date_exceptions:slots.flatMap((z,i)=>z===live[i]?[]:[[new Date(z).toISOString(),new Date(live[i]).toISOString(),(live[i]-z)/H]]),
    hourly:differs(H),midnight:differs(day)};
}
console.log(JSON.stringify({scfi:runs(0,420,{'2021-01-01':'2020-12-31','2021-02-12':'2021-02-10','2021-10-01':'2021-09-30'}),
 scfis:runs(3,425,{'2021-02-15':'2021-02-18'})},null,2));
