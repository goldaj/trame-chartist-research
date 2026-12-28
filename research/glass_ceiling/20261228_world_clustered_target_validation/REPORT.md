# Validation monde : dépendance des cibles simultanées

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/619d137883b8d190f4bf9c926d703cd99053f34a/research/glass_ceiling/20261228_world_clustered_target_validation/PROTOCOL.md). 20 scénarios synthétiques, 17 604 contrôles numériques. Mélange Bernoulli commun/IID : chaque cible a probabilité p de succès et chaque paire corrélation rho. Pour N=mD valeurs, variance du total N p(1-p)[1+(m-1)rho]. Effectif équivalent de variance N/[1+(m-1)rho]. Ce n'est pas une estimateur effectif pour TRAME.

Exemple préspécifié 731 jours ×4 cibles, exactitude vraie 58 % :

| rho | Effectif équivalent | P(score≥60 %) | P(borne naïve≥60 %) | P(borne cluster≥60 %) |
|---:|---:|---:|---:|---:|
| 0 | 2924.0 | 1,3938 % | 0,00013542 % | 2,9572e-11 % |
| 0.25 | 1670.9 | 4,8169 % | 0,018919 % | 0,0000022947 % |
| 0.5 | 1169.6 | 8,2247 % | 0,14858 % | 0,00024819 % |
| 0.75 | 899.7 | 11,154 % | 0,46282 % | 0,0031950 % |
| 1 | 731.0 | 13,819 % | 0,88317 % | 0,016543 % |

Le hasard de dépasser 60 % descriptifs augmente de 1,394 % à 13,819 % lorsqu'on passe d'actifs indépendants à parfaitement corrélés. La borne indépendante appliquée à 2 924 succès est alors trompeuse ; au rho=1 son taux de franchissement malgré p=58 % vaut 0,883 %, contre 0,0165 % avec le jour comme unité indépendante. La différence ne signifie pas que les assets réels ont rho=1, ni que nos seuils de confirmation réels sont ces seuils Hoeffding. 

La loi journalière vient du mélange δ0/δm et binomiale ; la convolution conserve masse/moyenne/variance, et reproduit exactement les deux cas extrêmes à tolérance numérique 1e-12. En pratique les blocs de dates doivent garder ensemble toutes les cibles et tous les bras d'un menu, et l'évaluation par actif doit rester distincte. Les jours eux-mêmes ne sont pas indépendants sur les marchés. Illustration sur exactitude brute, pas BA par classe ; aucun backtest, prix, prévisions ni ouverture de réserve.

[Code](run.js) · [Métriques](metrics.json), `node run.js`.
