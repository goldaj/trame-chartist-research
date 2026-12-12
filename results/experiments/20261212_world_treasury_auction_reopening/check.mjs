function compare(rows){
  const converted=rows.map(({release,issue,dealer,direct,indirect,competitive,total})=>{
    if(dealer+direct+indirect!==competitive||total<competitive)throw Error('categories');
    return {release,days_to_issue:(Date.parse(issue)-Date.parse(release))/86400000,
      indirect_competitive_ratio:indirect/competitive,indirect_all_ratio:indirect/total};
  });
  const sign=(r,k)=>Math.sign(converted[r][k]-converted[r-1][k]);
  return {editions:converted,opposite:[1,2].filter(r=>sign(r,'indirect_competitive_ratio')*
    sign(r,'indirect_all_ratio')<0).length};
}
console.log(JSON.stringify(compare(JSON.parse(process.argv[2]))));
