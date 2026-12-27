# Cohérence marginale des facteurs de mémoire

[Protocole](PROTOCOL.md) gelé au commit 884abd9fc4b676f5b4ac7a20a9fcc2ff300b8cb6. 1600 scénarios synthétiques, 64 000 comparaisons d'état (ni backtest ni nouvelle grammaire de marché). Toutes les assertions passent. Pour une chaîne P(AB)P(BC)/P(B), sommer A et C donne exactement Σ_b m_AB(b)m_BC(b)/P(b). Si les trois marginales viennent de la même distribution jointe, chaque m=P(b), somme=1. Les pseudo-comptes indépendants par table n'assurent pas cette propriété : on doit projeter le prior d'une table jointe ou documenter une autre construction.

| Effet vrai synthétique | n/classe | Désaccord cohérent/indépendant /8000 | Après renormalisation | Masse indépendante max |
|---|---:|---:|---:|---:|
| nul | 5 | 910 | 1257 | 1.2020202 |
| nul | 20 | 379 | 385 | 1.0538916 |
| nul | 100 | 62 | 62 | 1.0002771 |
| nul | 1000 | 8 | 8 | 1.0000003 |
| A | 5 | 987 | 1241 | 1.2020202 |
| A | 20 | 421 | 441 | 1.0538916 |
| A | 100 | 87 | 87 | 1.0002821 |
| A | 1000 | 3 | 3 | 1.0000003 |

Total 2857 discordances avant renormalisation et 3484 après. La renormalisation corrige la masse, mais pas les différences de prior (ici masse20 jointe, vs masses individuelles différentes) ; ne pas présenter la différence comme effet de cohérence seul. Plus de support réduit l'écart ici. Dans l'exemple à n=5 la masse monte jusqu'à 1,20202, ce qui contredit l'interprétation directe en probabilité. Ce n'est pas une calibration ni une preuve de performance du BTC. Le lot monde applique déjà marges projetées cohérentes et ne reproduit pas de gain des arbres. Ne pas retuner les lots J1/H1. [Code et agrégats](metrics.json), exécution `node run.js`.
