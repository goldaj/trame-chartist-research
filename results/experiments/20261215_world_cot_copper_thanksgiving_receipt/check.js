// Run with Node.js. Transcription of the CFTC Copper Grade #1 (085692)
// Futures Only table, field All, and of its Changes row. No price data.
const prev=[208066,25366,95592,50959,11538,3531,62719,38592,18962,18880,22670,6180,21469,11001];
const next=[190681,24029,84989,49797,9778,3766,56321,37175,16988,15378,20802,6308,18094,10875];
const changes=[-17385,-1337,-10603,-1162,-1760,235,-6398,-1417,-1974,-3502,-1868,128,-3375,-126];
function run(){
  if(!changes.every((v,i)=>next[i]-prev[i]===v))throw Error('weekly reconciliation');
  const categories={'producer':[1,2],swap:[3,4],managed:[6,7],other:[9,10],nonreportable:[12,13]};
  const rows=Object.fromEntries(Object.entries(categories).map(([k,[i,j]])=>{
    const a=prev[i]-prev[j],b=next[i]-next[j],A=100*a/prev[0],B=100*b/next[0];
    return [k,{prev_net:a,net:b,change:b-a,prev_share:A,share:B,change_pp:B-A,
       signs_disagree:Math.sign(b-a)!==Math.sign(B-A)}];
  }));
  for(const s of ['prev_net','net']) if(Object.values(rows).reduce((a,r)=>a+r[s],0)!==0) throw Error('net not zero');
  const guard=(Date.parse('2021-11-30T05:00:00Z')-Date.parse('2021-11-26T20:30:00Z'))/3600000;
  const same_clock=(Date.parse('2021-11-29T20:30:00Z')-Date.parse('2021-11-26T20:30:00Z'))/3600000;
  return {matched_changes:changes.length, open_interest_change:changes[0], open_interest_change_pct:100*changes[0]/prev[0],
     rows, hypothetical_same_hour_gap:same_clock, Conservative_midnight_gap:guard};
}
console.log(JSON.stringify(run(),null,2));
