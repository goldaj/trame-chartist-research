function read(rows, t, stampType) {
  const offset = stampType === "settlement" ? 240 : 0;
  let found = null;
  for (const [stamp, sign] of rows) {
    const start = stamp - offset;
    if (t >= start + 5 && t < start + 240) {
      if (found !== null) throw Error("overlap");
      found = sign;
    }
  }
  return found;
}
function compare(missing) {
  const start = Array.from({length:14}, (_, j) => [
    (j-2)*240, j%2 === 0 ? 1 : -1
  ]).filter(([u]) => !missing || u !== 240);
  const end = start.map(([u, s]) => [u+240, s]);
  let admitted=0, both=0, mistakenSign=0, mistakenMask=0;
  for (let t=0; t<2880; t+=60) {
    const a=read(start,t,"application");
    const b=read(end,t,"settlement");
    const c=read(end,t,"application");
    if (a !== b) throw Error("timestamp normalization changed admission");
    if (a !== null) admitted++;
    if ((a === null) !== (c === null)) mistakenMask++;
    if (a !== null && c !== null) {
      both++; if (a !== c) mistakenSign++;
    }
  }
  return {origins:48,admitted,both,mistakenSign,mistakenMask};
}
console.log(JSON.stringify({normal:compare(false),gap:compare(true)},null,2));
