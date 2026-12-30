# J+1 — semi-variation signée sur huit bougies closes

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Révisions de préenregistrement `5d5a02f26c76d2c3e446826e3d2ef729bfde002d` puis `0c995d165008aeea7c4843311cd5ec1b754468fb` (marges des témoins, avant marché). Aucun usage de 2022–2026. **12/12 BA LAST/COUNT8 parent reproduites**, 60 nouveaux scores (72 au total). 1 875 vérifications exhaustives (625 suites, trois puissances), 116 contrôles de préfixe, deux exécutions identiques (6,282 et 6,173 s, FNV64 des métriques compactes `c049c9d7dda21041`). Données gelées FNV `8bc16902c74ab2e0`. Pas de prix ni prévisions par date exportés.

## Résultats

| MONITOR | LAST | COUNT8 | Q (carrés) | L (abs.) | B (signes) | Q-COUNT | Q-LQ | Q-HALF | Q-ROT | Q-REV | Q-LAG7 | Q-OLDER |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 · 365 j | 44,059 % | 55,274 % | 55,259 % | 51,201 % | 52,146 % | 55,572 % | 54,311 % | 49,426 % | 53,450 % | 54,144 % | 53,746 % | 48,594 % |
| 2016 · 366 j | 46,932 % | 54,954 % | 47,225 % | 48,388 % | 53,608 % | 56,035 % | 48,150 % | 45,696 % | 52,427 % | 49,222 % | 47,802 % | 44,963 % |
| 2017 · 365 j | 53,403 % | 49,180 % | 53,679 % | 52,788 % | 48,716 % | 48,393 % | 51,990 % | 54,708 % | 52,342 % | 52,236 % | 52,022 % | 52,837 % |
| 2018 · 365 j | 55,632 % | 51,347 % | 54,103 % | 51,927 % | 47,965 % | 51,943 % | 53,307 % | 48,106 % | 52,254 % | 49,503 % | 53,344 % | 49,197 % |
| 2019 · 365 j | 48,995 % | 50,239 % | 52,849 % | 53,462 % | 52,778 % | 52,233 % | 52,636 % | 55,307 % | 50,023 % | 48,909 % | 54,580 % | 53,979 % |
| 2020–21 · 731 j | 57,362 % | 52,992 % | 55,890 % | 51,368 % | 50,122 % | 54,102 % | 54,880 % | 51,135 % | 49,515 % | 52,416 % | 52,195 % | 52,977 % |

Sur 2020–21, **Q 55,890 %** contre LAST 57,362 %, 109 réparations et 101 dommages (toutes les 210 bascules 0→1 ; la BA pondère davantage la classe minoritaire). Borne de l'écart −4,349 points vs LAST ; +0,209 vs COUNT8, +1,159 vs L, +2,909 vs B, +2,533 vs Q-ROT, +0,147 vs Q-LAG7, mais −0,576 vs Q-REV et −1,343 vs Q-OLDER. La couverture 731/731 et six cellules ne suffisent pas : même un oracle par cellule avec réponses connues est limité à 57,362 %, exactement LAST. Le signal est différent des témoins mais ne démontre aucun gain face à la meilleure référence.

Q-HALF est le seul des 60 bras avec bornes positives contre LAST **et** COUNT8 : en 2019, 55,307 % (100 réparations et 79 dommages vs LAST, bornes +0,320/+0,204 points), mais aucune borne positive vs Q, L, B ou les témoins d'appariement/retard ; en 2020–21 sa BA chute à 51,135 % (111 R/151 D, borne −9,529 contre LAST). 332/365 cellules-origines doublement soutenues en 2019, 560/731 sur le lot récent. Ne pas retenir cette grammaire sur la seule fenêtre favorable.

Max réel 56,035 % (Q-COUNT, 2016). 13/60 bornes positives LAST, 1/60 positives également COUNT8, **0/60 à 60 %**. Plafond libre maximum 59,780 % (Q-COUNT 2016) et plafond à double support maximum 59,219 % (Q-LQ 2020–21) ; le plafond contraint à une décision fixe par cellule ne s'étend pas à d'autres décodeurs. Le calcul met en évidence une limite de ce code, non une impossibilité de prédiction en général. Les 10 nouvelles lectures sont distinctes du graphe d'intervalles antérieur ; aucune promotion ni retouche.
