const t=x=>Date.parse('2021-02-15T'+x+':00-06:00');
const hour=x=>new Date(Math.ceil((t(x)+60000)/3600000)*3600000).toISOString();
console.log(JSON.stringify({gapMinutes:(t('04:37')-t('01:25'))/60000,incorrectEventBasedH1:hour('01:25'),confirmedReleaseH1:hour('04:37'),headlineCurtailedMw:10500},null,2));