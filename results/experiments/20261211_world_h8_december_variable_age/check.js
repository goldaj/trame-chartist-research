const old=[10380.1,16103.0],revised=[10384.0,16107.8],fresh=[10375.1,16080.9];
const f=x=>100*x[0]/x[1];
const windows=[['2020-12-16','2020-12-28'],['2020-12-23','2020-12-31']];
const ages=windows.map(([ref,rel])=>(Date.parse(rel)-Date.parse(ref))/86400000);
const v={ages,deltaRatio:f(fresh)-f(revised),revision:f(revised)-f(old),deltaLoans:fresh[0]-revised[0],deltaDeposits:fresh[1]-revised[1],fit:false};
if(ages.join()!=='12,8'||v.deltaRatio<=0||v.deltaLoans>=0)throw Error('age / direction');
console.log(JSON.stringify(v));