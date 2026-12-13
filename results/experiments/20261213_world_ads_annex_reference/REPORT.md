# WORLD · 27 mises à jour ADS, pas 35 observations indépendantes

[Protocole](PROTOCOL.md) et [annexe A de Diebold, v3](https://arxiv.org/pdf/2006.15183v3#page=20), pages PDF 20–23. Décompte vérifié sur l’annexe : **35 lignes de composantes, 27 dates/heures ADS**, dont 7 dates à plusieurs composantes. Les 31 lignes de 08:30 correspondent à ADS 10:00 ; les 4 lignes de 09:15 à ADS 10:45. L’écart de 90 min décrit cette annexe, pas une latence de réception mesurée ni un horaire universel. Le 30 avril regroupe trois composantes, le 26 mars et le 28 mai deux chacune. Ne pas traiter une ligne de composant comme une nouvelle version ADS.

| Date d’édition en 2020 | ADS contemporain indiqué |
|---|---:|
| 19 mars | −0,2 |
| 26 mars | −14,5 |
| 15 mai | −26,9 |
| 28 mai | −19,7 |
| 5 juin | +2,6 |

Le creux estimé à environ −32 dans l’édition du 2 avril ne doit pas être remplacé par le creux d’environ −12 décrit dans celle du 7 mai dans une reconstitution avant cette dernière date. Ces deux creux **ne** constituent **pas** une paire de cellules à même date de référence certifiée. La version d’avril indique également un niveau de fin de chemin de −31,0, distinct de son minimum approximatif. De plus, le 2 juillet est dans la chronologie, sans niveau terminal chiffré dans l’annexe : conserver la version sans inventer sa valeur.

Reproduction du comptage : coefficients par date issue de l'annexe (`Object.values(m).reduce((a,v)=>a+v,0)` donne 35 et `Object.keys(m).length` donne 27) :
```js
const m = {"2020-03-17":1,"2020-03-19":1,"2020-03-26":2,"2020-03-27":2,"2020-04-02":1,"2020-04-03":1,"2020-04-09":1,"2020-04-15":1,"2020-04-16":1,"2020-04-23":1,"2020-04-29":1,"2020-04-30":3,"2020-05-07":1,"2020-05-08":1,"2020-05-14":1,"2020-05-15":1,"2020-05-21":1,"2020-05-28":2,"2020-05-29":2,"2020-06-04":1,"2020-06-05":1,"2020-06-11":1,"2020-06-16":1,"2020-06-18":1,"2020-06-25":2,"2020-06-26":2,"2020-07-02":1};
```

**Décision.** Utiliser les cinq valeurs comme tolérances de contrôle externe du [futur extracteur](../20261213_world_ads_causal_extraction_fixture/REPORT.md), d'abord au niveau journalier avec garde d'heure. Pour tester une heure BTC autour d'une publication, vérifier indépendamment le fuseau et la réception. Aucun rapprochement marché, aucun ajustement, aucune donnée de la réserve n'a été lue.
