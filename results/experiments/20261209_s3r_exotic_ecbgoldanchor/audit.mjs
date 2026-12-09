// H1-804; frozen protocol aaca6ab27b41eb95a42637a4731157477f50c6a3.
const rows=[["2018-03-31","2018-03-30","2018-04-05","180405"],["2018-06-30","2018-06-29","2018-07-04","180704"],["2018-09-30","2018-09-28","2018-10-03","bde"],["2018-12-31","2019-01-04","2019-01-09","190109"],["2019-03-31","2019-03-29","2019-04-03","190403"],["2019-06-30","2019-06-28","2019-07-03","190703"],["2019-09-30","2019-10-04","2019-10-09","191009"],["2019-12-31","2020-01-03","2020-01-08","200108"]];
const day=86400000, h=3600000, date=n=>new Date(n).toISOString().slice(0,10);
const start=Date.parse("2018-01-01"), end=Date.parse("2020-01-01");
const entries=rows.map(([quarter,statement,publication,k])=>({quarter,statement,publication,availability:new Date(Date.parse(publication)+day).toISOString(),delayCivilDays:(Date.parse(publication)-Date.parse(quarter))/day,source:k==="bde"?"https://www.bde.es/f/webbde/GAP/Secciones/SalaPrensa/ComunicadosBCE/NotasInformativasBCE/18/fs180928en.pdf":"https://www.ecb.europa.eu/press/annual-reports-financial-statements/wfs/20"+k.slice(0,2)+"/html/ecb.fs"+k+".en.html"}));
const scenario=(maxAge,extra)=>{let count=0,touched=new Set();
for(let t=start;t<end;t+=h) {const i=entries.findIndex(e=>{const p=Date.parse(e.publication);return t>=p+(1+extra)*day&&t<p+maxAge*day;}); if(i>=0){count++;touched.add(i);}}
return {maxAgeDays:maxAge,extraDays:extra,hours:count,possible:(end-start)/h,share:count/((end-start)/h),distinctEditions:touched.size};};
const synthetic={ratioReturn:1.04/1.02-1,constantDenominatorReturn:(104/2)/(100/2)-1,lookaheadIfPeriodUsed:entries.every(e=>Date.parse(e.quarter)<Date.parse(e.availability))};
if(Math.abs(synthetic.ratioReturn-.0196078431372549)>1e-12||Math.abs(synthetic.constantDenominatorReturn-.04)>1e-12||!synthetic.lookaheadIfPeriodUsed)throw Error("fixture");
console.log(JSON.stringify({entries,scenarios:[scenario(31,0),scenario(31,1),scenario(14,0),scenario(14,1)],synthetic},null,2));
