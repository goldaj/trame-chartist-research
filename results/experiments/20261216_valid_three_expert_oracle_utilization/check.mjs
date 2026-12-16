export function audit(src) {
  return Object.fromEntries(Object.entries(src).map(([year,x])=>{
    const b=x.scores.twin.ba, f=x.scores.fresh, l=x.scores.late, o=x.oracle, h=o-b;
    if (!(h>0 && [f,l].every(z=>z.ba<=o))) throw Error("not a common menu");
    return [year, {n:x.n, twin:b, fresh:f.ba, delayed:l.ba, oracle:o, headroom_points:h,
      headroom_fresh_pct:100*(f.ba-b)/h, headroom_delayed_pct:100*(l.ba-b)/h,
      headroom_recovered_from_delay_pct:100*(f.ba-l.ba)/h, headroom_needed_for_60_pct:100*(60-b)/h,
      fresh_repairs:f.repair, fresh_harms:f.harm, fresh_winning_flips_pct:100*f.repair/(f.repair+f.harm)}];
  }));
}
import {readFileSync} from "node:fs";
import {pathToFileURL} from "node:url";
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) console.log(JSON.stringify(audit(JSON.parse(readFileSync(process.argv[2],"utf8"))),null,2));
