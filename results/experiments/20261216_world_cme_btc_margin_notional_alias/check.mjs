// node check.mjs ; deux diagnostics conditionnels, pas de prix
for(const [date,prev,next,m0,m1] of [
 ["2021-05-07",.38,.35,106742,101080],
 ["2021-12-10",.35,.32,83432,77584],
])console.log(JSON.stringify({date,relative_rate:(next/prev-1)*100,relative_margin:(m1/m0-1)*100,illustrative_implied_notional:(m1/next/(m0/prev)-1)*100}));
