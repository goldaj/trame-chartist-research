function run(){
 const mk=seq=>{
   const p=seq.map(z=>z.price);
   return [p[0],Math.max(...p),Math.min(...p),p.at(-1),seq.reduce((a,b)=>a+b.volume,0)];
 };
 const C={n:0,sign_matches:0,close_matches:0,extremes_match:0,volume_matches:0,all_match:0,
          certified_at_4:0,certified_mismatch:0,late:{n:0,range_changed:0,volume_changed:0}};
 for(const x of [-1,1])for(const p of [-2,0,2])for(const v of [1,2])for(const late of [false,true]){
   const rows=[{price:0,volume:1,arrival:1},{price:p,volume:v,arrival:late?5:2},{price:x,volume:1,arrival:3}];
   const early=mk(rows.filter(z=>z.arrival<=4)), complete=mk(rows);
   const fields=early.map((a,j)=>a===complete[j]);
   const same=fields.every(Boolean);
   C.n++; C.sign_matches+=+(Math.sign(early[3]-early[0])===Math.sign(complete[3]-complete[0]));
   C.close_matches+=+fields[3]; C.extremes_match+=+(fields[1]&&fields[2]);
   C.volume_matches+=+fields[4]; C.all_match+=+same;
   if(!late){C.certified_at_4++;C.certified_mismatch+=+(!same);}
   if(late){C.late.n++;C.late.range_changed+=+!(fields[1]&&fields[2]);C.late.volume_changed+=+!fields[4];}
 }
 if(C.n!==24||C.certified_mismatch||C.close_matches!==24)throw Error("fixture");
 return C;
}

console.log(JSON.stringify(run(),null,2));
