// D1-726, protocol 8dfd28c05fc0be5b2f36736860e21a3d9d692076.
const raw = [["2021-05-25","2021-05-28","2021-06-10","2021-06-18",26,7,"210618_june_2021_results"],["2021-07-05","2021-07-09","2021-07-22","2021-07-30",25,7,"210730_july_2021_results"],["2021-08-23","2021-08-27","2021-09-09","2021-09-17",26,9,"210917_september_2021_results"],["2021-10-11","2021-10-14","2021-10-28","2021-11-05",24,7,"211105_october_2021_results"],["2021-11-29","2021-12-02","2021-12-16","2021-12-22",27,7,"211222_december"]];
const diff=(a,b)=>(Date.parse(b)-Date.parse(a))/86400000;
const editions=raw.map(([start,end,meeting,dateInFile,respondents,page,slug])=>{
 const survey_to_nominal=diff(end,dateInFile);
 const meeting_to_nominal=diff(meeting,dateInFile);
 if(diff(start,end)<0||diff(end,meeting)<=0||meeting_to_nominal<=0)throw Error("clock");
 return {start,end,meeting,date_in_archive_filename:dateInFile,respondents,dfr_pdf_page:page,
   source:"https://www.ecb.europa.eu/stats/ecb_surveys/sma/shared/pdf/ecb.smar"+slug+".en.pdf#page="+page,
   pdf_version:"2022-06-13",survey_to_nominal,meeting_to_nominal,dfr_end_2022_iqr_points:0};
});
console.log(JSON.stringify({protocol:"8dfd28c05fc0be5b2f36736860e21a3d9d692076",editions,distinct_end_2022_dfr_medians:1,
   compiled_copies_extracted_in_search:true,local_downloads_successful:0,btc_score:null},null,2));
