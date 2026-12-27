# Alias du signe Theil-Sen et Kendall sous égalités

Protocole avant calcul 35e5bacb6c30bc7948f779403567240f9056d2da. Sur dix observations, 45 pentes. Soient p positives, n négatives, z nulles ; p+n+z=45. La médiane est positive si p≥23, négative si n≥23, nulle sinon. Kendall prend signe(p−n). Si médiane non nulle, son signe est nécessairement celui de Kendall ; ils diffèrent exactement si p≠n et max(p,n)≤22, ce qui requiert au moins une égalité. Sans égalité, les deux signes sont exactement identiques. La pente médiane en amplitude demeure un objet distinct, mais son signe ne l'est pas nécessairement.

1081 compositions, 506 discordances théoriques, 19683 chemins ternaires et 6306 discordances. Toutes les assertions ont passé, deux replays identiques. Ces proportions ne sont pas estimations de marché.

## Diagnostic des origines déjà analysées

| Année du label | Origines | Au moins égalité | Signes discordants |
|---|---:|---:|---:|
| 2012 | 356 | 218 | 7 |
| 2013 | 365 | 43 | 2 |
| 2014 | 365 | 18 | 0 |
| 2015 | 365 | 17 | 0 |
| 2016 | 366 | 0 | 0 |
| 2017 | 365 | 1 | 0 |
| 2018 | 365 | 0 | 0 |
| 2019 | 365 | 0 | 0 |
| 2020 | 366 | 0 | 0 |
| 2021 | 365 | 0 | 0 |

**Seulement neuf fenêtres discordantes sur tout l'historique autorisé**, sept en 2012 et deux en 2013, quatre baisses et cinq hausses suivantes. Aucun désaccord à partir de 2014, y compris les fenêtres TEST. Cela identifie le seul écart des alphabets sur la cohorte du pilote ; ces9 cas très anciens peuvent néanmoins faire diverger une tête classe-conditionnelle. Ils expliquent la différence des tables apprises, pas un effet économique, et ne justifient pas de retirer les observations après lecture. La règle robuste future : comptabiliser l'identité des deux alphabets sur TRAIN et TEST avant de compter une nouvelle famille, mais les conserver distincts si les égalités rendent leur comportement différent. Aucun nouveau fit, score de marché recalculé ou réserve. [Protocole](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).
