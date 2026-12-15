const uk=['01-01','04-02','04-05','05-03','05-31','08-30','12-27','12-28'];
const ny=['01-01','01-18','02-15','04-02','05-31','07-05','09-06','11-25','12-24'];
function diff(a,b){return a.filter(x=>!b.includes(x));}
const common=uk.filter(x=>ny.includes(x));
if(uk.length!==8||ny.length!==9||!common.includes('04-02')||ny.includes('12-27')||uk.includes('12-24')||diff(uk,ny).length!==5)throw Error('calendar fixture');
console.log(JSON.stringify({common,nav_without_fresh_fixing:diff(uk,ny),us_only_scheduled_closures:diff(ny,uk),silver_auction_announced_while_arca_closed:['12-24'],arca_early_close:['11-26']},null,2));
