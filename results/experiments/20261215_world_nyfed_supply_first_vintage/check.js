// Run with Node.js. Data: question 2, October 2021 NY Fed Supplement.
const net=(better,worse)=>Math.round(10*(better-worse))/10;
const groups={services:[net(2.6,47.7),net(6.7,34.4)],industry:[net(0,63.2),net(4.7,47.2)]};
const reference=Date.parse('2021-10-01T00:00:00Z');
const known=Date.parse('2021-10-19T04:00:00Z'); // next midnight in New York
const report=Date.parse('2021-10-18T00:00:00Z');
const intro=Date.parse('2024-05-20T00:00:00Z');
const result={groups,leadHours:(known-reference)/3600000,publicFormatDays:(intro-report)/86400000};
if(result.leadHours!==436||groups.industry[0]!==-63.2||groups.services[0]!==-45.1)throw Error('fixture');
console.log(JSON.stringify(result,null,2));
