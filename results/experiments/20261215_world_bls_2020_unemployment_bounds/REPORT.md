# WORLD : le chômage de mai à juin 2020 baisse même sous le scénario de classement

[Protocole](PROTOCOL.md) · [rejeu](check.js) · [comptes](metrics.json).

| Mois de référence | U-3 désaisonnalisé | U-3 brut | Scénario supérieur BLS brut | Heure annoncée |
|---|---:|---:|---:|---|
| Mai 2020 | 13,3 % | 13,0 % | 16,1 % | 5 juin, 12 h 30 UTC |
| Juin 2020 | 11,1 % | 11,2 % | 12,4 % | 2 juillet, 12 h 30 UTC |

Sources BLS : [communiqué mai](https://www.bls.gov/news.release/archives/empsit_06052020.htm) et [FAQ de mai](https://www.bls.gov/cps/employment-situation-covid19-faq-may-2020.pdf), [communiqué juin](https://www.bls.gov/news.release/archives/empsit_07022020.htm) et [FAQ de juin](https://www.bls.gov/cps/employment-situation-covid19-faq-june-2020.pdf). Le scénario affecte le classement de certains répondants absents de leur emploi. Ce n’est ni une correction publiée de l’U-3 ni un intervalle de confiance ; ne pas ajouter le surplus brut à l’indice désaisonnalisé.

En comparant seulement des chiffres bruts, la baisse observée est **−1,8 point**. Sous les deux scénarios de classement, l’enveloppe arithmétique conservatrice est **[−4,9 ; −0,6] points** : le signe « baisse » reste identique. Pour WORLD, séparer `taux_officiel`, `type_ajustement`, `scenario_superieur`, et `signe_robuste_dans_ce_scenario`. Le résultat de juin était annoncé le **jeudi 2 juillet**, et non par une règle « premier vendredi » ; une grille H+1 peut l’utiliser à partir de **13 h UTC** seulement si la réception réelle est compatible. Aucun score de marché ; réserve fermée.
