function run(){
 const ny=new Set("01-01 01-18 02-15 04-02 05-31 07-05 09-06 11-25 12-24".split(" "));
 const uk=new Set("01-01 04-02 04-05 05-03 05-31 08-30 12-27 12-28".split(" "));
 const nopm=new Set([...uk,"12-24","12-31"]);
 const g={weekdays:0,gld:0,am:0,pm:0,gld_am:0,gld_pm:0,only_gld_no_am:[],only_gld_no_pm:[],only_am_no_gld:[],only_pm_no_gld:[]};
 for(let t=Date.UTC(2021,0,1);t<Date.UTC(2022,0,1);t+=86400000){
   const d=new Date(t); if([0,6].includes(d.getUTCDay()))continue;
   const k=d.toISOString().slice(5,10), f=!ny.has(k), a=!uk.has(k), p=!nopm.has(k);
   g.weekdays++;g.gld+=+f;g.am+=+a;g.pm+=+p;g.gld_am+=+(f&&a);g.gld_pm+=+(f&&p);
   if(f&&!a)g.only_gld_no_am.push(k);if(f&&!p)g.only_gld_no_pm.push(k);
   if(a&&!f)g.only_am_no_gld.push(k);if(p&&!f)g.only_pm_no_gld.push(k);
 }
 if(g.gld-g.gld_am!==g.only_gld_no_am.length||g.pm-g.gld_pm!==g.only_pm_no_gld.length)throw Error("counts");
 return g;
}

console.log(JSON.stringify(run(),null,2));
