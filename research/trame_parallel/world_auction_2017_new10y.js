const atoms=[
["2017-02-08","912828V98",52597070000,23000007000,2655592300,14941600000,22965537000,2.29],
["2017-05-10","912828X88",53633173800,23000133800,7598659100,13949600000,22972960000,2.33],
["2017-08-09","9128282R0",51375027500,23000036500,6920403200,13307525500,22972220000,2.23],
["2017-11-08","9128283F5",56937694600,23000011600,2796772400,15618663000,22968866000,2.48]];
function audit(){
  const rows=atoms.map(([date,cusip,t,a,s,i,comp,p])=>{
    const official=t/a,wrong=(t+s)/(a+s);
    if(Math.round(100*official)!==Math.round(100*p)||wrong>=official)throw Error("coverage mismatch");
    return {date,cusip,official,wrong,indirect_share:i/comp,soma_ratio:s/a};
  });
  const steps=rows.slice(1).map((b,j)=>{const a=rows[j];const off=Math.sign(b.official-a.official),wrong=Math.sign(b.wrong-a.wrong),indirect=Math.sign(b.indirect_share-a.indirect_share);return {from:a.date,to:b.date,off,wrong,indirect};});
  return {rows,steps};
}
if(typeof process!=="undefined")console.log(JSON.stringify(audit(),null,2));
