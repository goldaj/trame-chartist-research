# J+1 : délai entre les deux extrêmes opposés

**Résultat négatif.** La distance temporelle signée entre le rendement quotidien positif maximal et négatif minimal n'apporte pas de gain robuste. Elle utilise exclusivement les clôtures disponibles à l'origine, sans hypothèse sur l'ordre intrabougie.

[Protocole préalable](PROTOCOL.md) · [Code](run.js) · [Agrégats](results.json) · [Parent](../20261230_d1_online_factor_feedback/REPORT.md). Préenregistrement `d1e5208c13e7f97d2ac49e365e49df2f4c8b9102`. 12/12 BA LAST/COUNT8 identiques au parent sur six fenêtres ; 6 561 fixtures, 116 préfixes ; deux exécutions V8, 8024 et 7962 ms, résultat identique FNV64 `230c184d3eafddff`. 72 évaluations/rejeux, dont 60 nouveaux objets (témoins inclus).

| Bras (2020–21) | BA % | Borne gain LAST (pt) | Borne gain COUNT (pt) | Soutien TRAIN /731 | Plafond double soutien % |
|---|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — |
| COUNT8 | 52,992 | — | — | — | — |
| ORIENT | 50,774 | -10,575 | -5,753 | 731 | 57,362 |
| DIST | 51,356 | -10,743 | -5,360 | 731 | 57,362 |
| LAGPAIR | 50,211 | -11,800 | -5,929 | 731 | 57,362 |
| AGE | 49,165 | -13,469 | -8,037 | 731 | 57,362 |
| LAGPAIR-OLD | 50,211 | -11,800 | -5,929 | 731 | 57,362 |
| LAGPAIR-ROT | 55,140 | -5,607 | -0,993 | 731 | 57,362 |
| LAGPAIR-LAG7 | 54,589 | -5,537 | -1,822 | 727 | 57,362 |
| LAGPAIR-REV | 50,211 | -11,800 | -5,929 | 731 | 57,362 |
| LAGPAIR16 | 51,944 | -9,201 | -4,582 | 731 | 57,871 |
| MAGRATIO | 55,137 | -4,653 | -1,255 | 731 | 57,362 |

- LAGPAIR : 50,211 %, 153 réparations contre 215 dégradations (classe0 91/65, classe1 62/150). Le témoin sans ordre DIST et ordre seul ORIENT font mieux, et la rotation à données observées constantes fait 55,140 %. Le délai n'est pas la source du petit avantage de certains témoins.
- 4/731 mots sans les deux signes ; 185 différences de code sous rotation, 627 sous retard7. LAGPAIR-OLD modifie 4 574/6 561 mots synthétiques mais aucun des 2 557 cas TEST de marché, et REV présente une bijection de codes (727 différences récentes) sans différence des décisions sur les six fenêtres. Ces contrôles ne sont pas des stratégies indépendantes.
- 6/60 bornes positives LAST (dont trois alias du même résultat en 2016), aucune simultanément COUNT, aucune BA >=60 %. Meilleure BA des nouveaux bras : DIST 55,229 % en 2017, non robuste vs LAST ; meilleur plafond double soutien 58,505 % en 2018 (alias LAGPAIR/REV/OLD), inférieur à 60 %. Le LAGPAIR16 récent a un plafond 57,871 % à soutien intégral mais BA 51,944 %. Le délai ne suffit donc pas même avec tête rétrospective sur les cellules supportées.
- Aucun model fit sur 2022–26, aucune promotion, pas de réajustement des seuils. Les écarts ne constituent pas une estimation de rendement.
