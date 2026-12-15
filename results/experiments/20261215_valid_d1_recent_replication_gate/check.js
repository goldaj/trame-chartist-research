const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const root=process.argv[2];if(!root)throw Error("pass results/experiments");
const reg=[
  [
    "marge d’une heure Binance",
    "d1_eth_summary_1h_buffer",
    "buffer",
    "3260dc27d318a3242c22366cd74499528d9b8ad1",
    [
      "2020H2",
      "2021"
    ]
  ],
  [
    "mèches synchronisées",
    "d1_wick_body_coupling",
    "paired",
    "71faf4a5fb643e8abbcd12f863a1dd1b97977703",
    [
      "2020",
      "2021"
    ]
  ],
  [
    "perte de variation multirésolution",
    "d1_variation_resolution_loss",
    "fixed",
    "92885e3b531439e9e3f3f280c72b4b4ecccb87b1",
    [
      "2020",
      "2021"
    ]
  ],
  [
    "poids favorable aux grands mouvements",
    "d1_amplitude_train_weights",
    "large",
    "2a9a15438c73f7fa12bee99c3d5a3f81fe2c2c04",
    [
      "2020",
      "2021"
    ]
  ],
  [
    "surprise de volume à la même heure",
    "d1_same_hour_volume_surprise",
    "same",
    "6e3b91b7f882b7d1df74c4aef61e5df226b51f10",
    [
      "2020",
      "2021"
    ]
  ],
  [
    "rendements Nasdaq retardés",
    "d1_nasdaq_recent_context",
    "market",
    "53211040e0867b4d4686120e3bd09eaad4e24657",
    [
      "2020",
      "2021"
    ]
  ],
  [
    "interaction avec âge ouvré",
    "d1_weekday_age_isolation",
    "fixed",
    "c7e48013923953a9f698e751f98fef7b2bcd1408",
    [
      "2020",
      "2021"
    ]
  ]
];
const rows=reg.map(([name,slug,arm,sha,periods])=>{
 const raw=fs.readFileSync(path.join(root,"20261215_"+slug,"metrics.json"));
 const framed=Buffer.concat([Buffer.from("blob "+raw.length+"\0"),raw]);
 if(crypto.createHash("sha1").update(framed).digest("hex")!==sha)throw Error("Git blob mismatch: "+slug);
 const obj=JSON.parse(raw).results;
 const folds=periods.map(k=>{
  const z=obj[k],x=z.scores[arm],q=z.scores.TWIN;
  return {k,n:z.n,ba:x.ba,twin:q.ba,delta:100*(x.ba-q.ba),lower:x.ci_twin[0],upper:x.ci_twin[1],brier:x.brier,twin_brier:q.brier};
 });
 return {name,slug,arm,sha,folds};
});
const folds=rows.flatMap(v=>v.folds);
const summary={candidates:rows.length,positivePointsBoth:rows.filter(v=>v.folds.every(f=>f.delta>0)).length,
 lowerPositiveBoth:rows.filter(v=>v.folds.every(f=>f.lower>0)).length,brierBetterBoth:rows.filter(v=>v.folds.every(f=>f.brier<f.twin_brier)).length,
 positiveFoldPoints:folds.filter(f=>f.delta>0).length,folds60:folds.filter(f=>f.ba>=.6).length};
console.log(JSON.stringify({rows,summary},null,2));
