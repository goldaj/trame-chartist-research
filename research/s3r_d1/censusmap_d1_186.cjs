function census(markdown) {
  const pattern=/\[(\d{1,3}) ([^\]\n]+)\]\((experiments\/\d{8}_s3r_(exotic|d1)_[^)\n]+\/REPORT\.md)\)/g;
  const rows=[...markdown.matchAll(pattern)].map(([,id,title,path,series])=>({
    id:Number(id),name:title.trim().normalize("NFC"),path,track:series==="exotic"?"H1":"D1"
  }));
  function overlaps(list,key) {
    const groups=new Map();
    for(const row of list) {
      const k=key(row);
      groups.set(k,[...(groups.get(k)??[]),row.id]);
    }
    return Object.fromEntries([...groups.entries()].filter(([,n])=>n.length>1).sort(([a],[b])=>String(a).localeCompare(String(b),"en")));
  }
  const tracks={};
  for(const track of ["H1","D1"]) {
    const arm=rows.filter(x=>x.track===track);
    const ids=new Set(arm.map(x=>x.id)), paths=new Set(arm.map(x=>x.path));
    if(!arm.length) throw new Error("Missing experiment section");
    tracks[track]={links:arm.length,numbered_cycles:ids.size,paths:paths.size,highest:Math.max(...ids),
      gaps:Array.from({length:Math.max(...ids)},(_,i)=>i+1).filter(i=>!ids.has(i)),
      duplicate_numbers:overlaps(arm,x=>x.id),duplicate_paths:overlaps(arm,x=>x.path),
      name_collisions:overlaps(arm,x=>x.name.toUpperCase())};
  }
  return {total_numbered_cycles:tracks.H1.numbered_cycles+tracks.D1.numbered_cycles,tracks,
          claims_unique_grammars:false};
}
function fixture() {
  const s=["[1 SAME](experiments/20261201_s3r_exotic_a/REPORT.md), [03 SAME](experiments/20261201_s3r_exotic_b/REPORT.md)",
   "[1 OTHER](experiments/20261201_s3r_d1_a/REPORT.md)","[99 IGNORE](experiments/20261201_s3r_xv_x/REPORT.md)"].join("\n");
  const x=census(s);
  if(x.total_numbered_cycles!==3 || x.tracks.H1.gaps.join(",")!=="2" ||
     x.tracks.H1.name_collisions.SAME.join(",")!=="1,3") throw new Error("Fixture failed");
}
if(typeof module!=="undefined"&&require.main===module){
  fixture();
  const data=require("node:fs").readFileSync(process.argv[2],"utf8");
  console.log(JSON.stringify(census(data),null,2));
}
