const d=x=>Date.parse(x+"T00:00:00Z");
const end="2019-08-28",release="2019-09-26",shock=["2019-09-16","2019-09-17"];
const since=(a,b)=>(d(b)-d(a))/86400000;
const out={surveyCloseToReleaseDays:since(end,release),beforeShock:shock.map(x=>since(end,x)),shockToRelease:shock.map(x=>since(x,release)),netUse:-100/22,grossChange:100/22,roomNet:300/22};
console.log(JSON.stringify(out,null,2));