# WORLD · Le gain de grammaire sur Brent change de signe selon la période

Cible propre : hausse entre deux évaluations successives du [Brent spot Europe publié par l’EIA via FRED](https://fred.stlouisfed.org/series/DCOILBRENTEU). Ce n'est ni le Brent future/CFD ni le BTC. Sur 1 780 valeurs entre 2015 et 2021, l’ajout de la forme de la courbe au modèle prix n’aide pas de façon stable. Les bras d'un même retard comparent exactement les mêmes dates, y compris le témoin qui décale l'ordre du motif.

| Retard imposé aux données d’entrée | 2019, 256 dates : grammaire / prix / témoin | 2020–21, 504 : grammaire / prix / témoin |
|---|---:|---:|
| 1 jour (sensibilité, disponibilité non attestée) | 54,83 / 48,23 / 52,35 % | 47,98 / 54,50 / 51,31 % |
| 7 jours | 51,07 / 51,62 / 51,63 % | 51,27 / 50,43 / 50,64 % |
| 14 jours | 51,76 / 54,29 / 55,14 % | 50,55 / 47,52 / 48,29 % |

Le retard de 14 jours donne +3,03 pp en 2020–21 (32 réparations, 17 dommages, IC mensuel exploratoire [+0,54 ; +5,67]), mais −2,54 pp en 2019. Le gain tardif vient en partie d'un témoin prix sous 50 % sur ce lot. À 7 jours, le Brier de la grammaire est légèrement meilleur que le prix seul en 2019, puis pire sur 2020–21. Une comparaison isolée ou le choix rétrospectif du retard raconterait l'inverse de l'autre période. Aucune variante retenue. La date de disponibilité originale n'est pas attestée : le décalage testé est une sensibilité, pas une preuve de performance en temps réel.

[Protocole](PROTOCOL.md) fixé au commit `74b72fede601a3f8cf52e57b89ca6b1539cc410d`, 998 cas TRAIN. Fixture de mutation des valeurs datées trop récemment passée. Rejouer : `python check.py <archive-FRED-DCOILBRENTEU-2015-2021>` (SHA dans le script). [Comptes](metrics.json), [code](check.py). Réserve fermée.