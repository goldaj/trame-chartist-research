import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const DAY=86400,GUARD=60,HOUR=3600;
const audit=(stamps,origins)=>{
 function pick(t,close,guard,stale){
  return stamps.findLast(x=>x+close+guard<=t&&t-(x+close)<=stale);
 }
 let counts={n:0,naive:0,permissive:0,prudent:0,prudent_stale48:0,prudent_earlier_on_common:0,all_present:0,naive_bar_after_prudent_cutoff:0};
 for(const t of origins){
  const n=pick(t,0,0,Infinity),p=pick(t,0,GUARD,Infinity);
  const c=pick(t,DAY,GUARD,Infinity),f=pick(t,DAY,GUARD,2*DAY);
  if(c!==undefined)assert.ok(c+DAY+GUARD<=t);
  if(f!==undefined)assert.ok(t-f-DAY<=2*DAY);
  counts.n++;counts.naive+=n!==undefined;counts.permissive+=p!==undefined;counts.prudent+=c!==undefined;counts.prudent_stale48+=f!==undefined;
  counts.naive_bar_after_prudent_cutoff+=n!==undefined&&n+DAY+GUARD>t;
  if(n!==undefined&&p!==undefined&&c!==undefined){counts.all_present++;counts.prudent_earlier_on_common+=c<p;}
 }
 return counts;
};
export function run(post){
 const start=post.min_timestamp/1000,n=post.n;
 const arr=Array.from({length:n},(_,i)=>start+i*DAY);
 assert.equal(post.grid_missing,0);
 assert.equal(arr.at(-1),post.max_timestamp/1000);
 const hours=Array.from({length:n*24},(_,i)=>start+i*HOUR);
 const fixture=audit([0,DAY,2*DAY,5*DAY],[3*DAY,4*DAY,5*DAY+HOUR]);
 assert.equal(fixture.prudent_stale48,2);
 const own={daily:audit(arr,arr),hourly:audit(arr,hours)};
 assert.equal(own.daily.prudent,n-2);
 assert.equal(own.hourly.prudent,n*24-25);
 return own;
}
if(process.argv[2]) console.log(JSON.stringify(run(JSON.parse(readFileSync(process.argv[2],"utf8")).post),null,2));
