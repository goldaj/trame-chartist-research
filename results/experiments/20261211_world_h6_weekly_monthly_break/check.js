const old={publish:"2021-02-11T21:30:00Z",apr:[47991,170338],may:[50362,178832],freq:"weekly SA"},fresh={publish:"2021-02-23T18:00:00Z",may:[162681,178832],freq:"monthly SA"};
function audit(){return {old,fresh,sameMonthDeltaBillion:fresh.may.map((x,i)=>(x-old.may[i])/10),sameMonthDeltaPct:fresh.may.map((x,i)=>100*(x-old.may[i])/old.may[i]),timing_hours:(Date.parse(fresh.publish)-Date.parse(old.publish))/3600000,weekly_SA_last_observation:"2021-02-01",new_dictionary_gate:fresh.publish};}
console.log(JSON.stringify(audit(),null,2));
