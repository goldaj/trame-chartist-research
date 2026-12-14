# H+1 · Décrire deux demi-heures améliore peu le binaire et ne bat pas CUT

Protocole préalable 2db3829825dfc744178830c34538b1346a53a89e. **Zéro discordance** sur la reconstruction de la direction à une heure. 17 516 heures TRAIN 2017–18, 26 279 heures MONITOR 2019–21 appariées, aucune réserve. 14 090/26 279 heures ont deux retours de demi-heure de signes différents. Cette information future ne sert que de label d'entraînement ; en prévision elle est marginalisée. Les entrées s’arrêtent une heure avant l’origine.

| Décodeur | BA | Brier | Réparations / dégradations |
|---|---:|---:|---:|
| CUT gelé | 55,964 % | 0,245204 | — |
| Binaire direct, mêmes champs | 55,562 % | 0,245537 | 929 / 1 003 |
| Trajectoire marginalisée | 55,624 % | 0,245539 | 923 / 982 |

Seulement **73 décisions** diffèrent entre les deux décodeurs. Delta de la trajectoire contre binaire +0,062 pp, percentiles mensuels appariés [ +0,012 ; +0,107 ] pp ; face à CUT, [−0,641 ; −0,032] pp. Le gain vis-à-vis du binaire reflète moins de nouvelles erreurs que le binaire, avec aussi moins de réparations. Le Brier des deux reste sous la qualité de CUT. Une architecture un peu meilleure face à son ablation n’est pas une amélioration du benchmark. Aucun score unitaire ni réglage après test.
