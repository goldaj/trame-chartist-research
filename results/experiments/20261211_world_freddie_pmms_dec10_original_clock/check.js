const archive=[271,226,279,70,60,30],release=[271,226,279,70,60,30];
if(JSON.stringify(archive)!==JSON.stringify(release))throw Error('archive mismatch');
const firstSyndicated=new Date('2020-12-10T10:00:00-05:00');
const oneHourLater=new Date(+firstSyndicated+3600000);
const previous=new Date('2020-12-11T06:00:00.000Z');
const lead=(previous-oneHourLater)/3600000;
if(firstSyndicated.toISOString()!=='2020-12-10T15:00:00.000Z'||lead!==14)throw Error('clock');
console.log(JSON.stringify({firstSyndicated,oneHourLater,oldGate:previous,lead,fit:false}));