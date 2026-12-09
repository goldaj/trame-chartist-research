export function audit(rows) {
  const err=(a)=>Math.round(10*a[0])-Math.round(10*a[1])-Math.round(10*a[2]);
  if(rows.length!==9 || new Set(rows.map(r=>r.month)).size!==9 ||
     rows.some((r,i)=>r.month!=="2016-0"+(i+1) || r.date>="2017-01-01" ||
          Math.abs(err(r.first))>1 || Math.abs(err(r.revised))>1 ||
          Math.abs(r.cancel-(1-Math.abs(r.first[0])/(Math.abs(r.first[1])+Math.abs(r.first[2]))))>1e-12))
      throw Error("cohorte, arrondi ou calcul invalide");
  const rev=rows.map(r=>Math.round(10*r.revised[0])-Math.round(10*r.first[0]));
  return {opposed:rows.filter(r=>r.first[1]*r.first[2]<0).length,
          changedNet:rev.filter(Boolean).length,
          maxAbsRevision:Math.max(...rev.map(Math.abs))/10,
          netSignChanged:rows.filter(r=>Math.sign(r.first[0])!==Math.sign(r.revised[0])).length};
}
