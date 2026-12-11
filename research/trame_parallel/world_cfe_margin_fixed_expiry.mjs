const rows=[
 ["2020-03-04",8800,5720,3630],
 ["2020-03-12",10945,7590,3630],
 ["2020-03-16",10945,7590,3630],
 ["2020-03-18",10945,10945,7590]
];
const names=["first_listed","same_april","same_june"];
const out=rows.slice(1).map((a,i)=>({from:rows[i][0],to:a[0],change_pct:Object.fromEntries(names.map((k,j)=>[k,100*(a[j+1]/rows[i][j+1]-1)]))}));
if(out[2].change_pct.first_listed!==0||out[2].change_pct.same_april<=0||out[2].change_pct.same_june<=100)throw Error("expiry alias");
console.log(JSON.stringify({no_verified_release_times:true,changes:out},null,2));